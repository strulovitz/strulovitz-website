"""One Level's workshop: plan, numbers, Guide, Challenge, Attract.
Part 04, 4.15; the checks a script can run now.
"""

from __future__ import annotations

import importlib.util
import pathlib
import re

from . import vault

AM = pathlib.Path(__file__).resolve().parents[3]
LEVELS = AM / "levels"

BRA = re.compile(r"\{([a-z0-9-]+)\}")
DIGIT = re.compile(r"\d")
PAGE = re.compile(r"^PAGE\s+(\d+)\s+--\s+(.+)$")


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


def command(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print("am level check NAME | status NAME | pictures NAME | pack NAME [en|he] | open NAME [en|he]")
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
