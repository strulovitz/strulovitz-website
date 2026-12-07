#!/usr/bin/env python3
"""
THE MISSING-PICTURE QUEUE (Bible part-06.md 6.9.6, DECISIONS.md decision 28)
===========================================================================

WHAT THIS IS, IN ONE SENTENCE
When a reporter forgets the painter's prompt for the article or for an
encyclopedia entry, we do NOT invent one, do NOT use a placeholder, and do NOT
leave a blank: the missing item waits in a queue, is offered back to the SAME
model after a pause (in case the provider had a temporary fault), for at most
three tries, and then is reported clearly to Nir so he can fill it himself.

NIR'S RULE, WORD FOR WORD (2026-12-07)
"if an AI model did not give you a prompt ... i do NOT want to remain with
nothing there" ... "maximum 3 times" ... "do not try immediately one try and
then fail and then immediately another try ... put him later in that line" ...
"report it back to me ... short and clear".

HOW TO RUN IT
    cd pipeline
    uv run stages/gaps.py --scan      # find missing prompts, add them to the queue
    uv run stages/gaps.py --work      # retry anything whose wait is over
    uv run stages/gaps.py --report    # the short, clear list of what still needs Nir

The queue lives in content/pending-prompts.json. Nothing here ever edits a
model's words; it only fills a missing illustration instruction with that same
model's own answer.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lib.db import (  # noqa: E402
    connect,
    upsert_concept_image_prompt,
    upsert_edition,
    upsert_story,
)
from lib.llm import ask_now, model_by_slug  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
STORIES = REPO_ROOT / "content" / "stories"
QUEUE = REPO_ROOT / "content" / "pending-prompts.json"

# Decision 28: never hammer a provider. Wait an hour, then try again.
WAIT_BETWEEN_TRIES_S = 60 * 60
MAX_ATTEMPTS = 3

ARTICLE_INSTRUCTION = (
    "You wrote the article below for AI PANORAMA, an independent magazine about "
    "artificial intelligence. Everything about it is your own work. The only "
    "thing missing is the instruction for its illustration. Return ONLY one "
    "paragraph describing a single illustration for this article, with no "
    "preamble and no headings: it must capture as many of the article's own main "
    "ideas as clearly and completely as possible, so a reader who only looked at "
    "the picture would understand what the story is about."
)
CONCEPT_INSTRUCTION = (
    "You wrote this encyclopedia entry for AI PANORAMA. Everything about it is "
    "your own work. The only thing missing is the instruction for its "
    "illustration. Return ONLY one paragraph describing a single illustration "
    "for the idea, with no preamble and no headings, so a reader who only looked "
    "at the picture would understand the idea."
)


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _iso(when: datetime) -> str:
    return when.isoformat(timespec="seconds")


def _load() -> list[dict]:
    if not QUEUE.exists():
        return []
    try:
        return json.loads(QUEUE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []


def _save(entries: list[dict]) -> None:
    QUEUE.parent.mkdir(parents=True, exist_ok=True)
    QUEUE.write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding="utf-8")


def _key(story: str, model_slug: str, kind: str, concept_slug: str = "") -> str:
    return f"{story}|{model_slug}|{kind}|{concept_slug}"


def _iter_renderings():
    for story_dir in sorted(STORIES.iterdir()):
        if not story_dir.is_dir():
            continue
        editions = story_dir / "editions"
        if not editions.is_dir():
            continue
        for edition_dir in sorted(editions.iterdir()):
            path = edition_dir / "rendering.json"
            if not path.exists():
                continue
            try:
                rendering = json.loads(path.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                continue
            yield story_dir.name, edition_dir.name, path, rendering


def _db_concept_prompts() -> set[tuple[str, str, str]]:
    """
    Concepts whose illustration prompt ALREADY lives in the database. Some old
    editions had their concept prompts filled by the pre-rule one-off pass, so
    they are present in the database but not inside rendering.json. Checking the
    database stops those old, already-handled entries from being mistaken for
    new gaps (and from being re-bought at full price).
    """
    found: set[tuple[str, str, str]] = set()
    with connect() as db:
        with db.session() as session:
            rows = session.run(
                "MATCH (e:Edition)-[:WROTE_CONCEPT]->(c:Concept) "
                "WHERE c.image_prompt IS NOT NULL AND c.image_prompt <> '' "
                "RETURN e.story_slug AS story, e.model_slug AS model, c.slug AS slug"
            ).data()
    for row in rows:
        found.add((row["story"], row["model"], row["slug"]))
    return found


def scan() -> list[dict]:
    """Find every missing painter prompt and merge it into the queue."""
    existing = {entry["key"]: entry for entry in _load()}
    found: dict[str, dict] = {}
    now = _now()
    db_prompts = _db_concept_prompts()
    for story, model_slug, _path, rendering in _iter_renderings():
        produced = rendering.get("produced")
        if not produced:
            continue  # a format failure is a separate fact, not a prompt gap
        model_id = rendering.get("model_id", "")
        short = rendering.get("short_name", model_slug)
        if not str(produced.get("image_prompt", "")).strip():
            key = _key(story, model_slug, "article")
            found[key] = {
                "key": key, "story": story, "model_slug": model_slug,
                "model_id": model_id, "short_name": short, "kind": "article",
                "concept_slug": "", "concept_term": "",
            }
        for concept in produced.get("concepts") or []:
            slug = str(concept.get("slug") or "").strip().lower()
            if not slug:
                continue
            if (story, model_slug, slug) in db_prompts:
                continue  # already has a picture instruction in the database
            if not str(concept.get("image_prompt", "")).strip():
                key = _key(story, model_slug, "concept", slug)
                found[key] = {
                    "key": key, "story": story, "model_slug": model_slug,
                    "model_id": model_id, "short_name": short, "kind": "concept",
                    "concept_slug": slug, "concept_term": concept.get("term", slug),
                }
    merged: list[dict] = []
    for key, item in found.items():
        previous = existing.get(key)
        if previous:
            item["attempts"] = previous.get("attempts", 0)
            item["first_seen_utc"] = previous.get("first_seen_utc", _iso(now))
            item["next_try_utc"] = previous.get("next_try_utc", _iso(now))
            item["last_error"] = previous.get("last_error", "")
        else:
            item["attempts"] = 0
            item["first_seen_utc"] = _iso(now)
            item["next_try_utc"] = _iso(now)
            item["last_error"] = ""
        merged.append(item)
    _save(merged)
    print(f"Scanned editions. {len(merged)} missing painter prompt(s) now in the queue.")
    return merged


def _story_title(story: str) -> str:
    try:
        return json.loads((STORIES / story / "story.json").read_text(encoding="utf-8")).get(
            "title", story)
    except (json.JSONDecodeError, OSError):
        return story


def _apply(story: str, model_slug: str, kind: str, concept_slug: str, text: str) -> bool:
    path = STORIES / story / "editions" / model_slug / "rendering.json"
    rendering = json.loads(path.read_text(encoding="utf-8"))
    produced = rendering.get("produced") or {}
    if kind == "article":
        produced["image_prompt"] = text
    else:
        changed = False
        for concept in produced.get("concepts") or []:
            if str(concept.get("slug") or "").strip().lower() == concept_slug:
                concept["image_prompt"] = text
                changed = True
        if not changed:
            return False
    rendering["produced"] = produced
    path.write_text(json.dumps(rendering, ensure_ascii=False, indent=1), encoding="utf-8")
    story_obj = {"slug": story, "title": _story_title(story)}
    with connect() as db:
        upsert_story(db, story_obj)
        upsert_edition(db, story_obj, rendering)
        if kind == "concept":
            upsert_concept_image_prompt(db, story, model_slug, concept_slug, text,
                                        cost_usd=0.0, asked_at_utc=_iso(_now()))
    return True


def work() -> int:
    entries = _load()
    if not entries:
        print("The queue is empty - nothing is missing.")
        return 0
    now = _now()
    filled = 0
    for entry in entries:
        if entry.get("attempts", 0) >= MAX_ATTEMPTS:
            continue
        try:
            due = datetime.fromisoformat(entry.get("next_try_utc", _iso(now))) <= now
        except ValueError:
            due = True
        if not due:
            continue
        try:
            path = STORIES / entry["story"] / "editions" / entry["model_slug"] / "rendering.json"
            rendered = json.loads(path.read_text(encoding="utf-8"))
            produced = rendered.get("produced") or {}
            if entry["kind"] == "article":
                user = (ARTICLE_INSTRUCTION
                        + "\n\nHEADLINE: " + str(produced.get("headline", ""))
                        + "\n\nTLDR: " + str(produced.get("tldr", ""))
                        + "\n\nARTICLE:\n" + str(produced.get("article", ""))[:6000])
                purpose = f"a missing illustration prompt for '{entry['story']}'"
            else:
                explanation = ""
                for concept in produced.get("concepts") or []:
                    if str(concept.get("slug") or "").strip().lower() == entry["concept_slug"]:
                        explanation = concept.get("explanation", "")
                        break
                user = (CONCEPT_INSTRUCTION + "\n\nTERM: " + entry.get("concept_term", "")
                        + "\n\nENTRY:\n" + str(explanation)[:6000])
                purpose = (f"a missing illustration prompt for '{entry['concept_slug']}' "
                           f"in '{entry['story']}'")
            model = model_by_slug(entry["model_slug"])
            answer = ask_now(
                model.id,
                system="You are the editor of one edition of an AI magazine. "
                       "Return only the requested paragraph.",
                user=user, name=entry["key"], purpose=purpose, actor="gaps",
            )
            text = (answer.text or "").strip()
            if text and _apply(entry["story"], entry["model_slug"], entry["kind"],
                               entry["concept_slug"], text):
                entry["attempts"] = MAX_ATTEMPTS
                entry["resolved"] = True
                filled += 1
                print(f"  FILLED  {entry['short_name']} / {entry['story']} / "
                      f"{entry['kind']} {entry['concept_slug'] or ''}")
                continue
            raise RuntimeError("the model returned nothing usable")
        except Exception as problem:  # noqa: BLE001
            entry["attempts"] = int(entry.get("attempts", 0)) + 1
            entry["last_error"] = f"{type(problem).__name__}: {problem}"
            entry["next_try_utc"] = _iso(now + timedelta(seconds=WAIT_BETWEEN_TRIES_S))
            print(f"  RETRY LATER  {entry['short_name']} / {entry['story']} / "
                  f"{entry['kind']} {entry['concept_slug'] or ''}  "
                  f"(attempt {entry['attempts']} of {MAX_ATTEMPTS})")
    entries = [entry for entry in entries if not entry.get("resolved")]
    _save(entries)
    return filled


def report() -> int:
    entries = [entry for entry in _load()
               if entry.get("attempts", 0) >= MAX_ATTEMPTS]
    if not entries:
        print("No unresolved picture prompts. Nothing is missing.")
        return 0
    print(f"STILL MISSING {len(entries)} painter prompt(s) after {MAX_ATTEMPTS} tries:")
    for entry in entries:
        what = ("the article's picture" if entry["kind"] == "article"
                else f"the picture for the idea '{entry.get('concept_term')}' "
                     f"({entry['concept_slug']})")
        print(f"  - story '{entry['story']}', model {entry['short_name']}: {what}")
    print("\nTo fix by hand: give this model the missing prompt in OpenRouter (or paste it")
    print("to me) and I will put it into that edition.")
    return 1


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="The missing-picture queue (Bible 6.9.6).")
    parser.add_argument("--scan", action="store_true", help="find missing prompts and enqueue")
    parser.add_argument("--work", action="store_true", help="retry items whose wait is over")
    parser.add_argument("--report", action="store_true", help="short list of what still needs Nir")
    args = parser.parse_args(argv)
    if not (args.scan or args.work or args.report):
        args.scan = True
        args.report = True
    if args.scan:
        scan()
    if args.work:
        work()
    if args.report:
        return report()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
