"""One Level's workshop: plan, numbers, Guide, Challenge, Attract.
Part 04, 4.15; the checks a script can run now.
"""

from __future__ import annotations

import importlib.util
import json
import pathlib
import re
import shutil
import subprocess
import sys

from . import vault

AM = pathlib.Path(__file__).resolve().parents[3]
LEVELS = AM / "levels"
BIG = pathlib.Path.home() / "attract-mode-files"

BRA = re.compile(r"\{([a-z0-9-]+)\}")
DIGIT = re.compile(r"\d")
PAGE = re.compile(r"^PAGE\s+(\d+)\s+--\s+(.+)$")
SENT = re.compile(r"(?<=[.!?\u2026])\s+")
EMOJI = re.compile(
    "["
    "\U0001F000-\U0001FAFF"
    "\U00002600-\U000027BF"
    "\U00002190-\U000021FF"
    "\U00002B00-\U00002BFF"
    "\U0000FE0F\U0000200D\U0000203C\U00002049"
    "\U00002122\U000000A9\U000000AE"
    "]+"
)


def load_numbers(folder: pathlib.Path) -> dict:
    path = folder / "numbers.py"
    spec = importlib.util.spec_from_file_location(f"am_numbers_{folder.name}", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"{path}: cannot load")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def parse_pages(text: str) -> list[dict]:
    pages: list[dict] = []
    current = None
    in_picture = False
    for raw in text.splitlines():
        match = PAGE.match(raw.strip())
        if match:
            if current:
                pages.append(current)
            current = {"number": int(match.group(1)), "kind": match.group(2),
                       "body": [], "picture": [], "in_picture": False}
            in_picture = False
            continue
        if current is None:
            continue
        if raw.strip() == "PICTURE":
            in_picture = True
            current["in_picture"] = True
            continue
        if in_picture:
            current["picture"].append(raw)
        else:
            current["body"].append(raw)
    if current:
        pages.append(current)
    return pages


def check(name: str) -> list[str]:
    folder = LEVELS / name
    fails: list[str] = []
    if not folder.is_dir():
        return [f"levels/{name}: there is no workshop folder."]
    for need in ("plan.md", "numbers.py", "guide.md", "challenge.md", "attract.md"):
        if not (folder / need).is_file():
            fails.append(f"levels/{name}/{need}: the file is missing.")
    if fails:
        return fails

    plan = (folder / "plan.md").read_text(encoding="utf-8")
    for heading in ("## Bridge", "## Checkpoint 1", "## Checkpoint 2",
                    "## Checkpoint 3", "## Checkpoint 4", "## Boss", "## Toy"):
        if heading not in plan:
            fails.append(f"levels/{name}/plan.md: it has no '{heading}'.")
    for key in ("idea:", "told-by:", "picture:", "numbers:", "do:", "slip:",
                "new-words:"):
        if key not in plan:
            fails.append(f"levels/{name}/plan.md: it has no '{key}' line.")

    try:
        numbers = load_numbers(folder)
    except Exception as exc:
        fails.append(f"levels/{name}/numbers.py: it does not run: {exc}")
        return fails
    known = set(getattr(numbers, "NUMBERS", {}))
    points = set()
    for scene in getattr(numbers, "POINTS", {}).values():
        points.update(scene)
    names = known | points

    guide = (folder / "guide.md").read_text(encoding="utf-8")
    pages = parse_pages(guide)
    if not pages:
        fails.append(f"levels/{name}/guide.md: it has no pages.")
    for page in pages:
        kind = page["kind"].split("(")[0].strip()
        text = "\n".join(page["body"])
        for braced in BRA.findall(text):
            if braced not in names:
                fails.append(
                    f"levels/{name}/guide.md page {page['number']}: "
                    f"the name {{{braced}}} is not in numbers.py."
                )
        if kind not in ("NAME", "CREDITS") and DIGIT.search(text):
            fails.append(
                f"levels/{name}/guide.md page {page['number']}: a digit is typed."
            )
        if kind not in ("NAME", "CREDITS"):
            if not page["picture"]:
                fails.append(
                    f"levels/{name}/guide.md page {page['number']}: no PICTURE block."
                )
            elif not any(line.strip().startswith("says:") for line in page["picture"]):
                fails.append(
                    f"levels/{name}/guide.md page {page['number']}: the picture has no says line."
                )

    challenge = (folder / "challenge.md").read_text(encoding="utf-8")
    questions = re.findall(r"^QUESTION\s+(\d+)\s+--\s+PICK", challenge, re.M)
    if len(questions) != 10:
        fails.append(
            f"levels/{name}/challenge.md: it has {len(questions)} questions, not 10."
        )
    for answer in re.findall(r"^answers:\s*(\S+)", challenge, re.M):
        if answer not in getattr(numbers, "ANSWERS", {}):
            fails.append(
                f"levels/{name}/challenge.md: 'answers: {answer}' is not in numbers.py."
            )

    cards = vault.load()
    level = cards.get(f"level-{name}")
    if level is None:
        fails.append(f"vault/levels/level-{name}.md: no Level card.")
    else:
        for key in ("hook", "boss"):
            for link in vault.link_ids(level.get(key, [])):
                if link not in cards:
                    fails.append(
                        f"vault/levels/level-{name}.md: [[{link}]] points at no card."
                    )
    return fails


def status(name: str) -> int:
    folder = LEVELS / name
    print(f"LEVEL {name}")
    for label, filename in (
        ("the plan", "plan.md"),
        ("the numbers", "numbers.py"),
        ("the Guide", "guide.md"),
        ("the Challenge", "challenge.md"),
        ("the Attract", "attract.md"),
    ):
        path = folder / filename
        print(f"  {label:16s} {'here' if path.is_file() else 'missing'}")
    fails = check(name)
    if fails:
        print("WHAT IS MISSING")
        for line in fails:
            print("  " + line)
        return 1
    print("Every check that exists now passes.")
    return 0


def edition_folder(name: str, edition: str = "en") -> pathlib.Path:
    base = LEVELS / name
    return base if edition == "en" else base / "editions" / edition


def _fill(text: str, numbers) -> str:
    def one(match):
        value = numbers.NUMBERS.get(match.group(1))
        if value is None:
            return match.group(0)
        return f"{value:g}" if isinstance(value, float) else str(value)

    return BRA.sub(one, text)


HE_M = ["אפס", "אחד", "שניים", "שלושה", "ארבעה", "חמישה", "שישה", "שבעה", "שמונה", "תשעה"]
HE_F = ["אפס", "אחת", "שתיים", "שלוש", "ארבע", "חמש", "שש", "שבע", "שמונה", "תשע"]
HE_TEEN_M = {10: "עשרה", 11: "אחד עשר", 12: "שנים עשר", 13: "שלושה עשר",
             14: "ארבעה עשר", 15: "חמישה עשר", 16: "שישה עשר", 17: "שבעה עשר",
             18: "שמונה עשר", 19: "תשעה עשר"}
HE_TEEN_F = {10: "עשר", 11: "אחת עשרה", 12: "שתים עשרה", 13: "שלוש עשרה",
             14: "ארבע עשרה", 15: "חמש עשרה", 16: "שש עשרה", 17: "שבע עשרה",
             18: "שמונה עשרה", 19: "תשע עשרה"}
HE_TENS = {2: "עשרים", 3: "שלושים", 4: "ארבעים", 5: "חמישים",
           6: "שישים", 7: "שבעים", 8: "שמונים", 9: "תשעים"}
HE_HUNDREDS = {1: "מאה", 2: "מאתיים", 3: "שלוש מאות", 4: "ארבע מאות",
               5: "חמש מאות", 6: "שש מאות", 7: "שבע מאות",
               8: "שמונה מאות", 9: "תשע מאות"}


def _he_int(n: int, feminine: bool = False) -> str:
    if n < 10:
        return (HE_F if feminine else HE_M)[n]
    if n < 20:
        return (HE_TEEN_F if feminine else HE_TEEN_M)[n]
    if n < 100:
        tens, rem = divmod(n, 10)
        out = HE_TENS[tens]
        if rem:
            out += " ו" + _he_int(rem, feminine)
        return out
    if n < 1000:
        hundreds, rem = divmod(n, 100)
        out = HE_HUNDREDS[hundreds]
        if rem:
            out += " ו" + _he_int(rem, feminine)
        return out
    return str(n)


def _he_digits(digits: str) -> str:
    return " ".join(HE_F[int(d)] for d in digits)


def _hebrew_numbers(text: str) -> str:
    def one(match):
        token = match.group(0)
        if "." in token:
            whole, fraction = token.split(".", 1)
            return _he_int(int(whole), True) + " נקודה " + _he_digits(fraction)
        return _he_int(int(token), False)

    return re.sub(r"\d+(?:\.\d+)?", one, text)


def _spoken(text: str, numbers, language: str = "en") -> str:
    text = _fill(text, numbers)
    text = EMOJI.sub("", text)
    if language == "he":
        text = _hebrew_numbers(text)
    return " ".join(text.split())


def _records(folder: pathlib.Path, numbers, language: str = "en",
             engine: str = "voxcpm2") -> list[dict]:
    """The film's pages: the Guide without TRY, ANSWER and CREDITS (Part 06, 6.7)."""
    records: list[dict] = []
    for page in parse_pages((folder / "guide.md").read_text(encoding="utf-8")):
        kind = page["kind"].split("(")[0].strip()
        if kind.startswith(("TRY", "ANSWER", "CREDITS")):
            continue
        lines = [line.strip() for line in page["body"] if line.strip()]
        if not lines:
            continue
        if kind.startswith("NAME") and len(lines) >= 2:
            title = lines[0]
            if engine == "voxcpm2":
                # VoxCPM2 turns an ALL-CAPS name into nonsense ("MIRROR
                # TWIN" -> "Bye!"). It speaks ordinary case perfectly; the
                # Guide and the film still DISPLAY the name as written.
                bare = EMOJI.sub("", title).strip()
                if bare.isascii() and bare.isupper():
                    title = bare.capitalize()
            parts = [title, " ".join(lines[1:])]
        else:
            parts = [part for part in SENT.split(" ".join(lines)) if part.strip()]
        for index, raw in enumerate(parts, 1):
            text = _spoken(raw, numbers, language)
            if not re.search(r"[A-Za-z\u0590-\u05ff]", text):
                continue
            records.append(
                {"page": page["number"], "kind": kind, "sentence": index, "text": text}
            )
    return records


def voice(name: str, edition: str = "en", engine: str = "voxcpm2", list_only: bool = False,
          page: int | None = None) -> int:
    """Speak the Guide's film pages in Nir's cloned voice (Part 06, 6.6)."""
    base = LEVELS / name
    folder = edition_folder(name, edition)
    guide = folder / "guide.md"
    if not guide.is_file():
        print(f"levels/{name}/editions/{edition}/guide.md: there is no Guide for this edition.")
        return 2
    numbers = load_numbers(base)
    records = _records(folder, numbers, edition, engine)
    if page is not None:
        records = [r for r in records if r["page"] == page]
    if not records:
        print(f"level-{name}: the Guide has no film pages to speak.")
        return 2
    if list_only:
        print(f"level-{name} ({edition}): {len(records)} sentence(s) on the film pages.")
        for record in records:
            print(f"  page {record['page']:02d} s{record['sentence']:02d}  {record['text']}")
        return 0

    work = pathlib.Path("/tmp/opencode") / f"am-voice-{name}-{edition}"
    work.mkdir(parents=True, exist_ok=True)
    sentences = work / "sentences.txt"
    sentences.write_text("\n".join(r["text"] for r in records) + "\n", encoding="utf-8")
    out = work / "out"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    adapter = AM / "kits" / "voice" / "adapter.py"
    command = [
        sys.executable, str(adapter), "batch",
        "--engine", engine, "--language", edition,
        "--input", str(sentences), "--out-dir", str(out),
    ]
    print(
        f"level-{name} ({edition}, {engine}): speaking {len(records)} sentence(s). "
        "Each sentence is cached, so a re-run speaks only what changed.",
        flush=True,
    )
    result = subprocess.run(command)
    if result.returncode != 0:
        print(f"level-{name}: the voice step stopped; the adapter said why above.")
        return 1

    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    if len(manifest) != len(records):
        print(f"level-{name}: the adapter returned {len(manifest)} files for {len(records)} sentences.")
        return 1

    voice_dir = BIG / "masters" / f"level-{name}-{edition}-{engine}" / "voice"
    voice_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for record, item in zip(records, manifest):
        source = out / item["file"]
        destination = voice_dir / (
            f"page-{record['page']:02d}-s{record['sentence']:02d}.wav"
        )
        shutil.copyfile(source, destination)
        rows.append(
            {
                "page": record["page"],
                "kind": record["kind"],
                "sentence": record["sentence"],
                "text": record["text"],
                "file": destination.name,
                "seconds": item.get("seconds"),
                "cached": item.get("cached"),
                "engine": engine,
                "language": edition,
            }
        )
    try:
        audio_dir = str(voice_dir.relative_to(pathlib.Path.home()))
    except ValueError:
        audio_dir = str(voice_dir)
    data = {"level": name, "edition": edition, "engine": engine,
            "audio_dir": audio_dir, "sentences": rows}
    text = json.dumps(data, ensure_ascii=False, indent=2)
    (voice_dir / "voice.json").write_text(text, encoding="utf-8")
    workshop = base / "voice" / engine / edition
    workshop.mkdir(parents=True, exist_ok=True)
    (workshop / "voice.json").write_text(text, encoding="utf-8")

    total = sum(float(row["seconds"] or 0) for row in rows)
    print(
        f"level-{name} ({edition}): {len(rows)} sound file(s), {total:.1f} s, in {voice_dir}."
    )
    print("The ear check and the Walkthrough film are the next parts of the video line.")
    return 0


def command(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print("am level check NAME | status NAME | pictures NAME | pack NAME [en|he] | "
              "open NAME [en|he] | voice NAME [en|he] [voxcpm2|drama3] [--list] [--page N] | "
              "film NAME [en|he] [voxcpm2|drama3] [--draft] [--data-only] [--ear]")
        return 0 if argv else 2
    if argv[0] == "pictures" and len(argv) > 1:
        from . import drawer
        return drawer.command(["pictures", argv[1]])
    if argv[0] == "pack" and len(argv) > 1:
        from . import package
        return package.command(argv)
    if argv[0] == "open" and len(argv) > 1:
        from . import package
        return package.command(argv)
    if argv[0] == "voice" and len(argv) > 1:
        name = argv[1]
        edition, engine, list_only, page = "en", "voxcpm2", False, None
        args = list(argv[2:])
        while args:
            arg = args.pop(0)
            if arg in ("en", "he"):
                edition = arg
            elif arg in ("voxcpm2", "drama3"):
                engine = arg
            elif arg == "--list":
                list_only = True
            elif arg == "--page" and args:
                try:
                    page = int(args.pop(0))
                except ValueError:
                    print("am level voice: --page needs a number.")
                    return 2
            else:
                print(f"am level voice: unknown word '{arg}'.")
                return 2
        return voice(name, edition, engine, list_only, page)
    if argv[0] == "film" and len(argv) > 1:
        from . import film
        return film.command(argv)
    if argv[0] == "check" and len(argv) > 1:
        fails = check(argv[1])
        if fails:
            for line in fails:
                print(line)
            print(f"{len(fails)} failure(s).")
            return 1
        print(f"level-{argv[1]}: every check that exists now passes.")
        return 0
    if argv[0] == "status" and len(argv) > 1:
        return status(argv[1])
    print("am level: use check NAME or status NAME.")
    return 2
