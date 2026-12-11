"""The Walkthrough film line: the Guide, its pictures and one voice become
one film. Part 06, sections 6.7 to 6.12.

The golden film (kits/film/film.py) plays any Level; this file writes its
DATA -- which page, which shape, at which second -- from:

  * the Guide's film pages (Part 06, 6.7),
  * the drawn pictures in pictures/page-NN.json (Part 05, 5.7),
  * one voice manifest, voice/<engine>/<edition>/voice.json (Part 06, 6.6).

Nothing is invented here: every place comes from the pictures, every
second from the golden timeline (kits/film/timeline.py).

The four versions of D143 are four runs of this file: the same pages and
pictures, four sound tracks.
"""

from __future__ import annotations

import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys

from . import level, vault

AM = pathlib.Path(__file__).resolve().parents[3]
LEVELS = AM / "levels"
FILM_KIT = AM / "kits" / "film"
BIG = pathlib.Path.home() / "attract-mode-files"

sys.path.insert(0, str(FILM_KIT))
import timeline  # noqa: E402  (the golden timeline)

STAGE_W, STAGE_H = 400, 300
DOT_R = 6          # on the stage, like the golden film's examples
LABEL_SIZE = 16    # on the stage; the film multiplies by WORDS_SCALE
END_SECONDS = 4.0

WHEN = re.compile(r'^when:\s*(.+)$')
KIND = re.compile(r'^kind:\s*(\w+)$')
SAYS = re.compile(r'^says:\s*(.+)$')
LIKE = re.compile(r'^like:\s*page\s+(\d+)$')
DOT = re.compile(r'^dot:\s*([a-z0-9-]+)(?:\s+"([^"]*)")?$')
TEXT = re.compile(r'^text:\s*([a-z0-9-]+)\s+"([^"]*)"$')
LINE = re.compile(r'^(line|dashed-line|arrow):\s*([a-z0-9-]+)\s+to\s+([a-z0-9-]+)$')
SHAPE = re.compile(r'^shape:\s*(.+)$')
CIRCLE = re.compile(r'^circle:\s*([a-z0-9-]+)\s+through\s+([a-z0-9-]+)$')

TAGS_EN = {
    "QUESTION": "The question",
    "JOB": "The job",
    "MACHINE": "The machine",
    "BOSS: PROBLEM": "The Boss",
}
TAGS_HE = {
    "QUESTION": "השאלה",
    "JOB": "התפקיד",
    "MACHINE": "המכונה",
    "BOSS: PROBLEM": "הבוס",
}


# ---------------------------------------------------------------------------
# The Guide's picture blocks, with their order and their "when:" lines
# ---------------------------------------------------------------------------

def parse_picture(lines: list[str]) -> dict:
    """The picture block of one page, in the order the text mentions it."""
    kind, like, says = "drawn", None, ""
    shapes: list[dict] = []
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        m = WHEN.match(line)
        if m and shapes:
            shapes[-1]["when"] = m.group(1)
            continue
        m = KIND.match(line)
        if m:
            kind = m.group(1)
            continue
        m = SAYS.match(line)
        if m:
            says = m.group(1)
            continue
        m = LIKE.match(line)
        if m:
            like = int(m.group(1))
            continue
        m = DOT.match(line)
        if m:
            shapes.append({"kind": "dot", "at": m.group(1),
                           "label": m.group(2) or ""})
            continue
        m = TEXT.match(line)
        if m:
            shapes.append({"kind": "text", "at": m.group(1), "text": m.group(2)})
            continue
        m = LINE.match(line)
        if m:
            shapes.append({"kind": m.group(1), "from": m.group(2),
                           "to": m.group(3)})
            continue
        m = CIRCLE.match(line)
        if m:
            shapes.append({"kind": "circle", "centre": m.group(1),
                           "rim": m.group(2)})
            continue
        m = SHAPE.match(line)
        if m:
            names = [n.strip() for n in m.group(1).split(",") if n.strip()]
            shapes.append({"kind": "shape", "points": names})
            continue
    return {"kind": kind, "like": like, "says": says, "shapes": shapes}


def picture_lines(pages: dict[int, dict], number: int,
                  cache: dict[int, dict]) -> dict:
    """The whole picture of a page: the 'like:' chain first, then its own
    lines. Each line keeps whether it is old (already on the screen)."""
    if number in cache:
        return cache[number]
    page = pages.get(number)
    if page is None:
        raise ValueError(f"the Guide has no page {number}.")
    parsed = parse_picture(page["picture"])
    base = (picture_lines(pages, parsed["like"], cache)["lines"]
            if parsed["like"] is not None else [])
    lines = [dict(line, old=True) for line in base]
    lines += [dict(line, old=False) for line in parsed["shapes"]]
    out = {"says": parsed["says"], "lines": lines,
           "base": len(base)}
    cache[number] = out
    return out


def line_key(line: dict) -> str:
    kind = line["kind"]
    if kind in ("dot", "text"):
        return f"{kind}:{line['at']}"
    if kind in ("line", "dashed-line", "arrow"):
        return f"{kind}:{line['from']}>{line['to']}"
    if kind == "circle":
        return f"circle:{line['centre']}"
    return "shape:" + ",".join(line["points"])


def line_words(line: dict) -> list[str]:
    kind = line["kind"]
    if kind in ("dot", "text"):
        return timeline.words_of(line.get("label") or line.get("text") or "",
                                 [line["at"]])
    if kind in ("line", "dashed-line", "arrow"):
        return timeline.words_of("", [line["from"], line["to"]])
    if kind == "circle":
        return timeline.words_of("", [line["centre"], line["rim"]])
    return timeline.words_of("", list(line["points"]))


# ---------------------------------------------------------------------------
# The tags (Part 06, 6.7), including which checkpoint a Boss step met
# ---------------------------------------------------------------------------

def checkpoint_of_boss_steps(name: str) -> dict[int, int]:
    """For each Boss step number, the first checkpoint whose idea it uses."""
    cards = vault.load()
    level_card = cards.get(f"level-{name}")
    if level_card is None:
        return {}
    boss_ids = vault.link_ids(level_card.get("boss", ""))
    problem = cards.get(boss_ids[0]) if boss_ids else None
    if problem is None:
        return {}
    order: list[str] = []
    for block in re.split(r"^## Checkpoint \d+\s*$", _card_body(level_card), flags=re.M)[1:]:
        m = re.search(r"idea:\s*\[\[([^\]]+)\]\]", block)
        if m:
            order.append(m.group(1))
    key_ids = vault.link_ids(problem.get("key", ""))
    key = key_ids[0] if key_ids else None
    steps: dict[int, int] = {}
    for m in re.finditer(r"^(\d+)\.\s+(.+)$", _card_body(problem), flags=re.M):
        uses = re.findall(r"\[\[([^\]]+)\]\]", m.group(2).split("USES:")[-1])
        picks = ([key] if key in uses else []) + list(order)
        for idea in picks:
            if idea in uses:
                steps[int(m.group(1))] = order.index(idea) + 1
                break
    return steps


def _card_body(card: dict) -> str:
    text = pathlib.Path(card["_path"]).read_text(encoding="utf-8")
    parts = text.split("---", 2)
    return parts[2] if len(parts) == 3 else text


def tag_for(page: dict, checkpoints: int, boss_steps: dict[int, int],
            edition: str) -> str:
    kind = page["kind"].split("(")[0].strip()
    words = TAGS_HE if edition == "he" else TAGS_EN
    m = re.search(r"checkpoint\s+(\d+)", page["kind"])
    if m:
        n = int(m.group(1))
        return (f"נקודת ביקורת {n} מתוך {checkpoints}" if edition == "he"
                else f"Checkpoint {n} of {checkpoints}")
    if kind.startswith("BOSS: STEP"):
        n = int(re.search(r"STEP\s+(\d+)", page["kind"]).group(1))
        k = boss_steps.get(n)
        if k:
            return (f"הבוס -- נפגש בנקודת ביקורת {k}" if edition == "he"
                    else f"The Boss -- met at checkpoint {k}")
        return words["BOSS: PROBLEM"]
    return words.get(kind, "")


# ---------------------------------------------------------------------------
# Building the film's data
# ---------------------------------------------------------------------------

def film_pages(name: str, edition: str, engine: str,
               heard: dict | None = None) -> tuple[list[dict], list[float]]:
    base = LEVELS / name
    numbers = level.load_numbers(base)
    folder = level.edition_folder(name, edition)
    pages_list = level.parse_pages((folder / "guide.md").read_text(encoding="utf-8"))
    pages = {p["number"]: p for p in pages_list}

    manifest_path = base / "voice" / engine / edition / "voice.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(
            f"{manifest_path}: there is no voice manifest for {engine}/{edition}. "
            f"Run: am level voice {name} {edition} {engine}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    by_page: dict[int, list[dict]] = {}
    for row in manifest["sentences"]:
        by_page.setdefault(int(row["page"]), []).append(row)
    for rows in by_page.values():
        rows.sort(key=lambda r: int(r["sentence"]))

    checkpoints = sum(1 for p in pages_list
                      if p["kind"].split("(")[0].strip() == "NAME")
    boss_steps = checkpoint_of_boss_steps(name)
    cache: dict[int, dict] = {}
    out: list[dict] = []
    starts: list[float] = []
    clock = 0.0

    for page in pages_list:
        kind = page["kind"].split("(")[0].strip()
        if kind.startswith(("TRY", "ANSWER", "CREDITS")):
            continue
        rows = by_page.get(page["number"], [])
        if not rows:
            continue
        sentences = [row["text"] for row in rows]
        lengths = [float(row.get("seconds") or 0.0) for row in rows]
        heard_page = None
        if heard and heard.get(str(page["number"])):
            rows_h = sorted(heard[str(page["number"])], key=lambda r: int(r["sentence"]))
            heard_page = [[(w, t) for w, t in r["heard"]] for r in rows_h]
        tag = tag_for(page, checkpoints, boss_steps, edition)
        starts.append(clock)

        if kind == "NAME":
            body = [l.strip() for l in page["body"] if l.strip()]
            title = level.EMOJI.sub("", body[0]).strip() if body else ""
            says = level.EMOJI.sub("", " ".join(body[1:])).strip() if len(body) > 1 else ""
            sent_starts, end = timeline.sentence_starts(lengths)
            out.append({
                "number": page["number"],
                "look": "name", "tag": tag,
                "length": round(_pictures(end), 6),
                "title": title, "title_at": sent_starts[0],
                "says": says, "says_at": sent_starts[1] if len(sent_starts) > 1 else 1.5,
            })
            clock += round(_pictures(end), 6)
            continue

        picture = picture_lines(pages, page["number"], cache)
        geometry_path = base / "pictures" / f"page-{page['number']:02d}.json"
        if not geometry_path.is_file():
            raise FileNotFoundError(f"{geometry_path}: run: am level pictures {name}")
        geometry_data = json.loads(geometry_path.read_text(encoding="utf-8"))
        geometry = geometry_data["shapes"]
        if len(geometry) != len(picture["lines"]):
            raise ValueError(
                f"page {page['number']}: the picture has {len(picture['lines'])} "
                f"line(s) but its JSON has {len(geometry)} shape(s). "
                f"Run: am level pictures {name}")

        lines = []
        for line in picture["lines"]:
            lines.append({
                "key": line_key(line),
                "words": line_words(line),
                "when": line.get("when"),
                "old": bool(line.get("old")),
            })
        plan = timeline.plan_page(sentences, lengths, lines, heard_page)
        timing = {row["key"]: row for row in plan["lines"]}

        svg_texts = _svg_labels(base / "pictures" / f"page-{page['number']:02d}.svg")
        shapes: list[dict] = []
        seen_words: set[tuple[str, int, int]] = set()
        for line, shape in zip(picture["lines"], geometry):
            at, takes = (0.0, 0.0) if line.get("old") else (
                timing[line_key(line)]["at"], timing[line_key(line)]["takes"])
            for item in _film_shapes(line, shape, at, takes, svg_texts):
                if item["shape"] == "words":
                    key = (item["text"], round(item["where"][0]), round(item["where"][1]))
                    if key in seen_words:
                        continue
                    seen_words.add(key)
                shapes.append(item)
        frame = geometry_data.get("frame")
        if frame:
            frame = dict(frame, scene=geometry_data.get("scene"))
        shapes.extend(_labels_for_page(page, numbers, edition, plan["starts"],
                                       len(rows), frame, geometry, svg_texts))
        travels = _travels_for_page(picture["lines"], geometry, plan["length"], kind)
        out.append({"number": page["number"], "look": "drawn", "tag": tag,
                    "length": plan["length"], "shapes": shapes,
                    "notes": [], "travels": travels})
        clock += plan["length"]

    if out:
        out.append({
            "number": None,
            "look": "name", "tag": "", "length": END_SECONDS,
            "title": "ATTRACT MODE", "title_at": 0.3,
            "says": ("www.strulovitz.org · הקריינות היא קולו של ניר סטרולוביץ, "
                     "שנוצר במודל קול." if edition == "he" else
                     "www.strulovitz.org · Narration: Nir Strulovitz's own voice, "
                     "made with a voice model."),
            "says_at": 1.2,
        })
        starts.append(clock)
        clock += END_SECONDS
    return out, starts


def film_slug(name: str) -> str:
    """A unique file name for a film: the Level (which is the game) and the
    Boss (competition, year, number), never a bare "walkthrough"."""
    cards = vault.load()
    card = cards.get(f"level-{name}")
    if card:
        boss_ids = vault.link_ids(card.get("boss", ""))
        if boss_ids:
            boss = boss_ids[0]
            if re.match(r"^[a-z]-", boss):
                boss = boss[2:]
            return f"{name}-{boss}"
    return name


def _film_title(name: str, edition: str, engine: str, question: str) -> str:
    cards = vault.load()
    card = cards.get(f"level-{name}")
    game_title, game_year = "", ""
    competition, year, number = "", "", ""
    if card:
        hook_ids = vault.link_ids(card.get("hook", ""))
        if hook_ids:
            hook = cards.get(hook_ids[0])
            if hook:
                game_ids = vault.link_ids(hook.get("game", ""))
                if game_ids:
                    game = cards.get(game_ids[0])
                    if game:
                        game_title = str(game.get("title", ""))
                        game_year = str(game.get("year", ""))
        boss_ids = vault.link_ids(card.get("boss", ""))
        if boss_ids:
            problem = cards.get(boss_ids[0])
            if problem:
                competition = str(problem.get("competition", "")).upper()
                year = str(problem.get("year", ""))
                number = str(problem.get("number", ""))
    label = {"drama3": "Drama 3", "voxcpm2": "VoxCPM2"}[engine]
    code = "HE" if edition == "he" else "EN"
    problem = f"{competition} {year}/{number}".strip()
    title = f"{game_title} — {problem}: {question} [{label}, {code}]"
    if len(title) > 100:
        title = f"{game_title} — {problem} [{label}, {code}]"
    return title


def _sentence_parts(page: dict, numbers, edition: str) -> list[str]:
    """The page's sentences as written, with their {names} still in place."""
    lines = [line.strip() for line in page["body"] if line.strip()]
    kind = page["kind"].split("(")[0].strip()
    if kind == "NAME":
        raw = [lines[0], " ".join(lines[1:])] if len(lines) >= 2 else lines
    else:
        raw = [part for part in level.SENT.split(" ".join(lines)) if part.strip()]
    out = []
    for part in raw:
        text = level._spoken(part, numbers, edition)
        if re.search(r"[A-Za-z\u0590-\u05ff]", text):
            out.append(part)
    return out


def _travels_for_page(lines: list[dict], geometry: list[dict],
                      length: float, kind: str) -> list[dict]:
    """A light dot travels along a chain of two rays (lamp -> street -> eye)
    after the picture is drawn. Only on the JOB page."""
    if kind != "JOB":
        return []
    chain = [line for line in lines if not line.get("old")]
    if len(chain) < 2:
        return []
    start = next((line for line in chain
                  if line["kind"] == "line" and line["from"] == "lamp"), None)
    if start is None:
        return []
    second = next((line for line in chain
                   if line["kind"] == "line" and line["from"] == start["to"]), None)
    if second is None:
        return []
    pieces = [geometry[lines.index(start)], geometry[lines.index(second)]]
    path = [tuple(pieces[0]["from"]), tuple(pieces[0]["to"]), tuple(pieces[1]["to"])]
    when = max(0.0, length - 5.5)
    return [{"at": round(when, 3), "seconds": 4.0, "path": path}]


def _stage_place(x: float, y: float, frame: dict) -> tuple[float, float]:
    scale, minx, miny = frame["scale"], frame["minx"], frame["miny"]
    return 24 + (x - minx) * scale, 300 - 24 - (y - miny) * scale


def _anchor_place(spec: tuple, points: dict, frame: dict) -> tuple[float, float]:
    kind = spec[0]
    if kind == "scene":
        _, x, y, dx, dy = spec
        sx, sy = _stage_place(x, y, frame)
        return sx + dx, sy + dy
    if kind == "point":
        _, name, dx, dy = spec
        sx, sy = _stage_place(*points[name], frame)
        return sx + dx, sy + dy
    if kind == "seg":
        _, p1, p2, t, side = spec
        a = _stage_place(*points[p1], frame)
        b = _stage_place(*points[p2], frame)
        mx, my = a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
        vx, vy = b[0] - a[0], b[1] - a[1]
        length = (vx * vx + vy * vy) ** 0.5 or 1.0
        nx, ny = -vy / length, vx / length
        return mx + side * 14 * nx, my + side * 14 * ny
    if kind == "circle":
        _, centre, rim, angle, dx, dy = spec
        cx, cy = _stage_place(*points[centre], frame)
        rx, ry = _stage_place(*points[rim], frame)
        r = ((rx - cx) ** 2 + (ry - cy) ** 2) ** 0.5
        a = math.radians(angle)
        return cx + r * math.cos(a) + dx, cy - r * math.sin(a) + dy
    raise ValueError(f"unknown anchor {spec!r}")


def _short(value: float) -> str:
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))
    return f"{value:.2f}".rstrip("0").rstrip(".")


def _box(x: float, y: float, text: str) -> tuple[float, float, float, float]:
    half_w = max(8, len(text) * 5.5)
    return x - half_w, y - 12, x + half_w, y + 12


def _hits(a, b) -> bool:
    return not (a[2] + 2 < b[0] or b[2] + 2 < a[0] or a[3] + 2 < b[1] or b[3] + 2 < a[1])


OFFSETS = [(0, 0), (0, -18), (0, 18), (20, 0), (-20, 0), (16, -16), (-16, -16),
           (16, 16), (-16, 16), (30, 0), (-30, 0), (0, -32), (0, 32),
           (26, -22), (-26, -22), (26, 22), (-26, 22), (0, -46), (0, 46)]


def _labels_for_page(page: dict, numbers, edition: str, starts: list[float],
                     count: int, frame: dict | None, geometry: list[dict],
                     svg_texts: list[tuple[str, float, float]]) -> list[dict]:
    """Every number the voice says, written BESIDE the line or point it
    measures, at the moment its sentence begins. No subtitles."""
    if not frame:
        return []
    parts = _sentence_parts(page, numbers, edition)
    if len(parts) != count:
        return []
    anchors = getattr(numbers, "ANCHORS", {})
    scene = frame.get("scene")
    points = numbers.POINTS.get(scene, {})

    # Keep the numbers off the dots and off the point names already drawn.
    taken = []
    for shape in geometry:
        if shape.get("kind") == "dot":
            x, y = shape["at"]
            taken.append((x - 8, y - 8, x + 8, y + 8))
    for content, x, y in svg_texts:
        taken.append(_box(x + max(7, len(content) * 4.5), y - 6, content))

    labels, done = [], set()
    for index, start in enumerate(starts):
        for name in re.findall(r"\{([a-z0-9-]+)\}", parts[index]):
            if name in done or name not in anchors:
                continue
            spec = anchors[name]
            needed = [spec[1]] if spec[0] == "point" else []
            if spec[0] == "seg":
                needed = [spec[1], spec[2]]
            elif spec[0] == "circle":
                needed = [spec[1], spec[2]]
            if any(point not in points for point in needed):
                continue
            value = numbers.NUMBERS.get(name)
            if value is None:
                continue
            text = _short(value)
            x, y = _anchor_place(spec, points, frame)
            best = (x, y)
            for dx, dy in OFFSETS:
                candidate = _box(x + dx, y + dy, text)
                if not any(_hits(candidate, other) for other in taken):
                    best = (x + dx, y + dy)
                    break
            taken.append(_box(best[0], best[1], text))
            labels.append({"shape": "words", "where": [best[0], best[1]],
                           "text": text, "size": 16,
                           "at": round(start, 3), "takes": 0.45})
            done.add(name)
    # Only one sentence's numbers on the screen at a time: the next set
    # replaces this one (a textbook that changes its annotations as you read).
    times = sorted({label["at"] for label in labels})
    for label in labels:
        later = [t for t in times if t > label["at"]]
        label["gone"] = later[0] if later else None
    return labels


def _pictures(seconds: float) -> float:
    import math
    return math.ceil(seconds * timeline.FPS - 1e-9) / timeline.FPS


def _svg_labels(path: pathlib.Path) -> list[tuple[str, float, float]]:
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    out = []
    for m in re.finditer(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>([^<]*)</text>', text):
        out.append((m.group(3), float(m.group(1)), float(m.group(2))))
    return out


def _label_place(label: str, near: tuple[float, float],
                 texts: list[tuple[str, float, float]]) -> tuple[float, float]:
    """The drawer's own label place (SVG), as the middle of the words."""
    best = None
    for content, x, y in texts:
        if content == label:
            distance = ((x - near[0]) ** 2 + (y - near[1]) ** 2) ** 0.5
            if best is None or distance < best[0]:
                best = (distance, x, y)
    if best is None:
        x, y = near[0] + 8, near[1] + 4
    else:
        _, x, y = best
    # The drawer's own width estimate, plus the dot's radius and a gap, so
    # the words never sit on the dot. Hebrew glyphs are a little wider.
    hebrew = any("\u0590" <= ch <= "\u05FF" for ch in label)
    width = len(label) * (8 if hebrew else 7)
    return x + width / 2 + 8, y - 5


def _film_shapes(line: dict, shape: dict, at: float, takes: float,
                 texts: list[tuple[str, float, float]]) -> list[dict]:
    # The geometry (places) comes from the shared pictures; the WORD comes
    # from this edition's own Guide (D138), so the Hebrew film says Hebrew.
    kind = shape["kind"]
    out: list[dict] = []
    if kind == "dot":
        where = shape["at"]
        out.append({"shape": "dot", "where": where, "r": DOT_R,
                    "at": at, "takes": takes})
        label = line.get("label") or shape.get("label") or ""
        if label:
            x, y = _label_place(shape.get("label") or label, tuple(where), texts)
            out.append({"shape": "words", "where": [x, y],
                        "text": label, "size": LABEL_SIZE,
                        "at": at, "takes": takes})
        return out
    if kind == "text":
        label = line.get("text") or shape.get("text") or ""
        x, y = _label_place(shape.get("text") or label, tuple(shape["at"]), texts)
        out.append({"shape": "words", "where": [x, y], "text": label,
                    "size": LABEL_SIZE, "at": at, "takes": takes})
        return out
    if kind in ("line", "dashed-line", "arrow"):
        dashed = kind == "dashed-line"
        if dashed:
            look = "soft"                     # a helper line: the twin, the wall
        elif abs(shape["from"][1] - shape["to"][1]) < 1.0:
            look = "strong"                   # the mirror line, the bank, the base
        else:
            look = "thin"                     # a ray or a construction line
        out.append({"shape": "arrow" if kind == "arrow" else "line",
                    "from": shape["from"], "to": shape["to"],
                    "look": look, "dashed": dashed,
                    "at": at, "takes": takes})
        return out
    if kind == "circle":
        out.append({"shape": "circle", "where": shape["centre"],
                    "r": shape.get("r", 0), "look": "soft",
                    "at": at, "takes": takes})
        return out
    if kind == "shape":
        out.append({"shape": "outline", "points": shape["points"],
                    "look": "strong", "at": at, "takes": takes})
        return out
    raise ValueError(f'the film does not know the picture shape "{kind}".')


# ---------------------------------------------------------------------------
# The sound track: every sentence at its second, on one line
# ---------------------------------------------------------------------------

def audio_path(name: str, edition: str, engine: str, row: dict) -> pathlib.Path:
    manifest_path = LEVELS / name / "voice" / engine / edition / "voice.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    folder = pathlib.Path(manifest["audio_dir"])
    if not folder.is_absolute():
        folder = pathlib.Path.home() / folder
    path = folder / row["file"]
    if path.is_file():
        return path
    fallback = (LEVELS / name / "voice" / "audio" / engine / edition / row["file"])
    if fallback.is_file():
        return fallback
    raise FileNotFoundError(
        f"{path}: the sound is missing. Copy the repo audio into the masters "
        f"folder, or rebuild with: am level voice {name} {edition} {engine}")


def soundtrack(name: str, edition: str, engine: str, pages: list[dict],
               starts: list[float], total: float, out: pathlib.Path) -> None:
    manifest = json.loads(
        (LEVELS / name / "voice" / engine / edition / "voice.json").read_text(encoding="utf-8"))
    by_page: dict[int, list[dict]] = {}
    for row in manifest["sentences"]:
        by_page.setdefault(int(row["page"]), []).append(row)
    for rows in by_page.values():
        rows.sort(key=lambda r: int(r["sentence"]))

    inputs: list[pathlib.Path] = []
    delays: list[int] = []
    # The film's pages, in order; each page's sentence starts come from the
    # golden timeline, so sound and picture agree.
    clock = 0.0
    for page in pages:
        if page.get("number") is None:
            break
        rows = by_page.get(page["number"], [])
        sent_starts, _ = timeline.sentence_starts(
            [float(r.get("seconds") or 0.0) for r in rows])
        for row, start in zip(rows, sent_starts):
            inputs.append(audio_path(name, edition, engine, row))
            delays.append(int(round((clock + start) * 1000)))
        clock += page["length"]

    if not inputs:
        raise ValueError("there is no sound to place.")

    command = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    for path in inputs:
        command += ["-i", str(path)]
    filters = []
    for i, delay in enumerate(delays):
        filters.append(
            f"[{i}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=mono,"
            f"adelay={delay}|{delay}[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(inputs)))
    filters.append(
        f"{mix}amix=inputs={len(inputs)}:normalize=0:dropout_transition=0,"
        f"apad=whole_dur={total:.3f},atrim=0:{total:.3f}[out]")
    command += ["-filter_complex", ";".join(filters), "-map", "[out]",
                "-ar", "48000", "-ac", "1", str(out)]
    result = subprocess.run(command)
    if result.returncode != 0:
        raise RuntimeError("ffmpeg could not build the sound track.")


def captions(pages: list[dict], starts: list[float], edition: str,
             engine: str, name: str, path: pathlib.Path) -> None:
    manifest = json.loads(
        (LEVELS / name / "voice" / engine / edition / "voice.json").read_text(encoding="utf-8"))
    by_page: dict[int, list[dict]] = {}
    for row in manifest["sentences"]:
        by_page.setdefault(int(row["page"]), []).append(row)
    for rows in by_page.values():
        rows.sort(key=lambda r: int(r["sentence"]))

    lines, index, clock = [], 1, 0.0
    for page, page_start in zip(pages, starts):
        if page.get("number") is None:
            break
        rows = by_page.get(page["number"], [])
        sent_starts, end = timeline.sentence_starts(
            [float(r.get("seconds") or 0.0) for r in rows])
        for i, (row, start) in enumerate(zip(rows, sent_starts)):
            stop = (sent_starts[i + 1] - timeline.GAP) if i + 1 < len(rows) else end
            lines.append(f"{index}\n{_srt(clock + start)} --> {_srt(clock + stop)}\n"
                         f"{row['text']}\n")
            index += 1
        clock += page["length"]
    path.write_text("\n".join(lines), encoding="utf-8")


def _srt(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def chapters(pages: list[dict], starts: list[float]) -> list[tuple[float, str]]:
    out: list[tuple[float, str]] = []
    for page, start in zip(pages, starts):
        if page["look"] == "name" and page["title"] == "ATTRACT MODE":
            continue
        if page["tag"] and (not out or out[-1][1] != page["tag"].split(" -- ")[0]):
            label = page["tag"].split(" -- ")[0]
            if page["tag"].startswith("Checkpoint"):
                label = page["tag"]
            out.append((start, label))
    # YouTube: a chapter lasts at least ten seconds; join short ones.
    clean: list[tuple[float, str]] = []
    for start, label in out:
        if clean and start - clean[-1][0] < 10:
            continue
        clean.append((start, label))
    return clean


def _clock(seconds: float) -> str:
    seconds = int(seconds)
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


def upload_text(name: str, edition: str, engine: str, pages: list[dict],
                starts: list[float], chapters_list: list[tuple[float, str]],
                path: pathlib.Path) -> None:
    """The YouTube title and description for one of the four versions."""
    base = LEVELS / name
    folder = level.edition_folder(name, edition)
    guide_pages = level.parse_pages((folder / "guide.md").read_text(encoding="utf-8"))
    question = ""
    credits = []
    for page in guide_pages:
        kind = page["kind"].split("(")[0].strip()
        body = [line.strip() for line in page["body"] if line.strip()]
        if kind == "QUESTION" and body:
            parts = [part for part in level.SENT.split(" ".join(body)) if part.strip()]
            for part in reversed(parts):
                clean = level.EMOJI.sub("", part).strip()
                if re.search(r"[A-Za-z\u0590-\u05ff]", clean):
                    question = clean
                    break
        if kind == "CREDITS":
            credits = [level.EMOJI.sub("", line).strip() for line in body]

    label = {"drama3": "Drama 3", "voxcpm2": "VoxCPM2"}[engine]
    lang = "Hebrew" if edition == "he" else "English"
    title = _film_title(name, edition, engine, question)

    if edition == "he":
        lines = ["המדריך והאתגר של הרמה:", "https://www.strulovitz.org/", ""]
    else:
        lines = ["The Guide and the Challenge of this Level:",
                 "https://www.strulovitz.org/", ""]
    for start, chapter in chapters_list:
        lines.append(f"{_clock(start)} {chapter}")
    lines += ["", "One of four narrations of the same walkthrough "
                  "(Drama 3 / VoxCPM2, English / Hebrew).", ""]
    lines += credits
    lines += ["", ("קריינות: הקול של ניר סטרולוביץ, שנוצר עם מודל קול."
                   if edition == "he" else
                   "Narration: Nir Strulovitz's own voice, made with a voice model.")]
    path.write_text(title + "\n" + "\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Rendering, and the checks a script can make
# ---------------------------------------------------------------------------

def render(data_file: pathlib.Path, media: pathlib.Path, draft: bool) -> pathlib.Path:
    quality = "-ql" if draft else "-qh"
    fps = "15" if draft else "30"
    folder = "480p15" if draft else "1080p30"
    if media.exists():
        shutil.rmtree(media)
    env = dict(os.environ, AM_FILM_FILE=str(data_file))
    command = [sys.executable, "-m", "manim", quality, "--fps", fps,
               "--media_dir", str(media), "film.py", "Film"]
    print("Rendering the film (Manim). Progress follows:", flush=True)
    process = subprocess.Popen(command, cwd=str(FILM_KIT), env=env,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                               text=True, bufsize=1)
    tail: list[str] = []
    for line in process.stdout or []:
        line = line.rstrip()
        if line:
            tail.append(line)
            tail = tail[-3:]
            print("  " + line.split("\r")[-1], flush=True)
    if process.wait() != 0:
        raise RuntimeError("Manim stopped: " + " | ".join(tail))
    found = media / "videos" / "film" / folder / "Film.mp4"
    if not found.is_file():
        raise RuntimeError(f"Manim finished but {found} is not there.")
    return found


def mux(film: pathlib.Path, sound: pathlib.Path, out: pathlib.Path) -> None:
    command = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
               "-i", str(film), "-i", str(sound),
               "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
               "-movflags", "+faststart", "-shortest", str(out)]
    if subprocess.run(command).returncode != 0:
        raise RuntimeError("ffmpeg could not join picture and sound.")


def check_lengths(pages: list[dict]) -> list[str]:
    fails = []
    total = sum(float(p["length"]) for p in pages)
    if total > 12 * 60:
        fails.append(f"the film lasts {total / 60:.1f} min, over the 12 minute limit.")
    for i, page in enumerate(pages):
        if page["length"] < 1:
            fails.append(f"page {i + 1} lasts under a second.")
    return fails


# ---------------------------------------------------------------------------
# The ear (Part 06, 6.6): what the voice really said, and when
# ---------------------------------------------------------------------------

def ear(name: str, edition: str, engine: str, out_path: pathlib.Path) -> dict:
    """The ear runs on the system python3 (openai-whisper 20250625, large-v3)."""
    script = AM / "line" / "ear.py"
    command = [sys.executable, str(script), name, edition, engine, str(out_path)]
    # sys.executable is the line's python; the ear helper must use the system
    # one that has whisper and the cached model.
    command[0] = os.environ.get("AM_EAR_PYTHON", "/usr/bin/python3")
    result = subprocess.run(command)
    if result.returncode != 0:
        raise RuntimeError("the ear stopped; its output is above.")
    return json.loads(out_path.read_text(encoding="utf-8"))


NUMBER_WORDS = {
    "zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
    "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
    "sixteen", "seventeen", "eighteen", "nineteen", "twenty", "thirty",
    "forty", "fifty", "sixty", "seventy", "eighty", "ninety", "hundred",
    "thousand", "million", "point", "half", "and",
    "אפס", "אחד", "אחת", "שניים", "שתיים", "שלושה", "שלוש", "ארבעה", "ארבע",
    "חמישה", "חמש", "שישה", "שש", "שבעה", "שבע", "שמונה", "תשעה", "תשע",
    "עשרה", "עשר", "עשרים", "שלושים", "ארבעים", "חמישים", "שישים", "שבעים",
    "שמונים", "תשעים", "מאה", "מאתיים", "אלף", "נקודה",
}


def _canon(words: list[str]) -> list[str]:
    """Numbers (digits or number words) become one NUM token; the rest stays.
    Speech-to-text never spells numbers the same way the text does, so the
    ear must not count that as a wrong sentence."""
    out: list[str] = []
    for word in words:
        number = (word.isdigit() or word in NUMBER_WORDS
                  or (word.startswith("ו") and word[1:] in NUMBER_WORDS))
        token = "NUM" if number else word
        if token == "NUM" and out and out[-1] == "NUM":
            continue
        out.append(token)
    return out


SPELLINGS = {
    "centre": "center", "centres": "centers", "metre": "meter",
    "metres": "meters", "colour": "color", "colours": "colors",
    "favour": "favor", "behaviour": "behavior", "litre": "liter",
    "grey": "gray", "programme": "program",
}


def _near(a: str, b: str) -> bool:
    """Two words agree if they are equal, differ only by a known spelling,
    or are a near-miss of the same sound (bounds/bounce, lives/leaves).
    The ear is allowed its own small mishearing; a wrong sentence is not."""
    import difflib
    a, b = SPELLINGS.get(a, a), SPELLINGS.get(b, b)
    if a == b:
        return True
    if len(a) < 4 or len(b) < 4 or a[0] != b[0]:
        return False
    return difflib.SequenceMatcher(None, a, b).ratio() >= 0.65


def _lcs(want: list[str], got: list[str]) -> int:
    rows = [0] * (len(got) + 1)
    for a in want:
        previous = rows[:]
        for j, b in enumerate(got, 1):
            if _near(a, b):
                rows[j] = previous[j - 1] + 1
            else:
                rows[j] = max(rows[j - 1], previous[j])
    return rows[-1]


def _ear_limit(edition: str) -> float:
    values: dict[str, str] = {}
    path = AM / "config" / "voice"
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    key = "ear_share_he" if edition == "he" else "ear_share"
    try:
        return float(values.get(key, "0.84" if edition == "he" else "0.9"))
    except ValueError:
        return 0.84 if edition == "he" else 0.9


def compare_ear(records: dict, edition: str = "en") -> list[str]:
    import difflib
    limit = _ear_limit(edition)
    fails = []
    for page, rows in records.items():
        for row in rows:
            said = [w for w, _ in row["heard"]]
            want = _canon(timeline.plain_words(row["text"]))
            got = _canon(timeline.plain_words(" ".join(said)))
            # Single letters (N, L, A, B) and numbers are the two things an
            # ear always mangles; the sentence itself is judged on the rest.
            keep = lambda tokens: [t for t in tokens if t != "NUM" and len(t) > 1]
            want_m, got_m = keep(want), keep(got)
            if not want_m:
                want_m, got_m = want, got
            matched = _lcs(want_m, got_m)
            share = matched / max(1, len(want_m))
            # "Nine words in ten", counted in whole words: a sentence of
            # ten may miss one, a sentence of seventeen may miss two.
            allowed = max(1, round(len(want_m) * 0.1))
            ok = matched >= len(want_m) - allowed
            if edition == "he":
                # Unvocalised Hebrew: the ear merges and splits words. The
                # character measure is the same 9-in-10 (config/voice).
                chars = difflib.SequenceMatcher(
                    None, "".join(want_m), "".join(got_m)).ratio()
                ok = ok or chars >= limit
            else:
                ok = ok or share >= limit
            if not ok:
                fails.append(f"page {page} s{row['sentence']:02d}: the ear heard "
                             f"{share:.0%} of the words: {row['text']}")
    return fails


# ---------------------------------------------------------------------------
# The command
# ---------------------------------------------------------------------------

def build(name: str, edition: str, engine: str, draft: bool,
          data_only: bool, run_ear: bool) -> int:
    base = LEVELS / name
    workshop = base / "film" / engine / edition
    workshop.mkdir(parents=True, exist_ok=True)

    heard = None
    heard_path = workshop / "heard.json"
    if run_ear:
        print("The ear check is a real speech-to-text run; it takes a while.", flush=True)
        heard = ear(name, edition, engine, heard_path)
        fails = compare_ear(heard, edition)
        if fails:
            for line in fails:
                print("EAR: " + line)
            print("The ear check failed; the film was not built.")
            return 1
        print("The ear check passed: nine words in ten, or better.")
    elif heard_path.is_file():
        heard = json.loads(heard_path.read_text(encoding="utf-8"))

    pages, starts = film_pages(name, edition, engine, heard)
    fails = check_lengths(pages)
    if fails:
        for line in fails:
            print(line)
        return 1

    total = sum(float(p["length"]) for p in pages)
    data = {"pages": pages}
    data_file = workshop / "pages.json"
    data_file.write_text(json.dumps(data, ensure_ascii=False, indent=1),
                         encoding="utf-8")
    captions(pages, starts, edition, engine, name, workshop / "captions.srt")
    upload_text(name, edition, engine, pages, starts, chapters(pages, starts),
                workshop / "upload.txt")

    print(f"level-{name} ({edition}, {engine}): {len(pages)} page(s), "
          f"{total:.1f} s ({total / 60:.1f} min).")
    for page, start in zip(pages, starts):
        print(f"  {_clock(start)}  {page['look']:5s}  {page['tag']}")
    if data_only:
        print(f"Data written: {data_file}")
        return 0

    media = pathlib.Path("/tmp/opencode") / (
        f"am-film-{name}-{edition}-{engine}-" + ("draft" if draft else "final"))
    film = render(data_file, media, draft)
    sound = media / "soundtrack.wav"      # scratch only; never inside the repo
    soundtrack(name, edition, engine, pages, starts, total, sound)
    masters = BIG / "masters" / f"level-{name}-{edition}-{engine}" / "film"
    masters.mkdir(parents=True, exist_ok=True)
    suffix = "-draft" if draft else ""
    final = masters / f"{film_slug(name)}-{engine}-{edition}{suffix}.mp4"
    mux(film, sound, final)
    print(f"Film written: {final}")
    return 0


def command(argv: list[str]) -> int:
    if len(argv) < 2 or argv[0] != "film":
        print("am level film NAME [en|he] [voxcpm2|drama3] [--draft] "
              "[--data-only] [--ear]")
        return 2
    name = argv[1]
    edition, engine = "en", "drama3"
    draft = data_only = run_ear = False
    for arg in argv[2:]:
        if arg in ("en", "he"):
            edition = arg
        elif arg in ("voxcpm2", "drama3"):
            engine = arg
        elif arg == "--draft":
            draft = True
        elif arg == "--data-only":
            data_only = True
        elif arg == "--ear":
            run_ear = True
        else:
            print(f"am level film: unknown word '{arg}'.")
            return 2
    return build(name, edition, engine, draft, data_only, run_ear)
