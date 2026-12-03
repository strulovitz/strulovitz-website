"""The vault: reading, finding and checking the cards. Part 02, 2.19.

A card is one text file ending in .md with a properties block between two
lines of three hyphens. Part 02 owns the shapes; this file is the one door
the scripts use.
"""

from __future__ import annotations

import pathlib
import re

AM = pathlib.Path(__file__).resolve().parents[3]
VAULT = AM / "vault"

SPLIT = re.compile(r"\s{2,}")


def card_paths() -> list[pathlib.Path]:
    return sorted(p for p in VAULT.rglob("*.md") if ".obsidian" not in p.parts)


def parse_card(path: pathlib.Path) -> dict:
    """Return the properties of one card as plain values and lists."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {"id": path.stem, "kind": "", "state": "", "sources": []}
    end = text.find("\n---", 3)
    if end == -1:
        return {"id": path.stem, "kind": "", "state": "", "sources": []}
    block = text[3:end].strip("\n")
    out: dict = {}
    key = None
    for raw in block.splitlines():
        if not raw.strip():
            continue
        if raw.startswith("  - ") or raw.startswith("    - "):
            if key is None:
                continue
            value = raw.split("- ", 1)[1].strip()
            if value.startswith('"') and value.endswith('"'):
                value = value[1:-1]
            out.setdefault(key, []).append(value)
            continue
        if ":" not in raw:
            continue
        key, value = raw.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value.startswith('"') and value.endswith('"'):
            value = value[1:-1]
        if value == "":
            out[key] = []
        elif value.lower() in ("true", "false"):
            out[key] = value.lower() == "true"
        elif re.fullmatch(r"-?\d+", value):
            out[key] = int(value)
        elif re.fullmatch(r"-?\d+\.\d+", value):
            out[key] = float(value)
        else:
            out[key] = value
    return out


def load() -> dict[str, dict]:
    cards: dict[str, dict] = {}
    for path in card_paths():
        card = parse_card(path)
        card["_path"] = path
        cards[str(card.get("id") or path.stem)] = card
    return cards


def link_ids(value) -> list[str]:
    """Every [[id]] inside a value or a list of values."""
    if isinstance(value, list):
        text = " ".join(str(v) for v in value)
    else:
        text = str(value or "")
    return re.findall(r"\[\[([^\]]+)\]\]", text)


def find(words: str) -> list[dict]:
    need = [w.lower() for w in words.split() if w]
    out: list[dict] = []
    for card in load().values():
        hay = " ".join(
            str(card.get(k, "")) for k in ("id", "name", "says", "also-called")
        ).lower()
        score = sum(1 for w in need if w in hay)
        if score:
            out.append((score, card))
    out.sort(key=lambda pair: (-pair[0], str(pair[1].get("id", ""))))
    return [card for _, card in out]


def check() -> list[str]:
    """Every failure is one plain sentence. V1 to V7, in the parts a script
    can test now."""
    cards = load()
    fails: list[str] = []
    for cid, card in cards.items():
        where = card["_path"]
        if cid != where.stem:
            fails.append(f"{where}: the file name is not the id '{cid}'.")
        kind = str(card.get("kind", ""))
        if not kind:
            fails.append(f"{where}: the card has no kind.")
        if not card.get("state"):
            fails.append(f"{where}: the card has no state.")
        for key in ("needs", "topic", "hook", "boss", "game", "idea", "key"):
            for link in link_ids(card.get(key, [])):
                if link not in cards:
                    fails.append(f"{where}: the link [[{link}]] points at no card.")
        field = str(card.get("field", ""))
        if kind == "idea":
            topics = link_ids(card.get("topic", []))
            if len(topics) != 1:
                fails.append(f"{where}: an idea needs exactly one topic.")
            elif topics[0] in cards:
                tfield = str(cards[topics[0]].get("field", ""))
                if tfield and tfield != field:
                    fails.append(f"{where}: the topic is not in the same field.")
            for link in link_ids(card.get("needs", [])):
                other = cards.get(link)
                if other is None:
                    continue
                if other.get("kind") == "idea" and other.get("field") != field:
                    if not other.get("ground"):
                        fails.append(
                            f"{where}: needs [[{link}]] from another field above ground."
                        )
        if kind == "hook":
            for key in ("game", "idea"):
                if len(link_ids(card.get(key, []))) != 1:
                    fails.append(f"{where}: a hook needs exactly one {key}.")
            for score in ("seen", "true", "heart", "toy"):
                value = card.get(score)
                if not isinstance(value, int) or value < 0 or value > 3:
                    fails.append(f"{where}: the score {score} is not 0 to 3.")
        if kind == "level":
            for key in ("hook", "boss"):
                if len(link_ids(card.get(key, []))) != 1:
                    fails.append(f"{where}: a level needs exactly one {key}.")
    return fails


def command(argv: list[str]) -> int:
    if not argv or argv[0] == "check":
        fails = check()
        if fails:
            print("THE VAULT CHECK")
            for line in fails:
                print("  " + line)
            print(f"{len(fails)} failure(s).")
            return 1
        print(f"The vault check passed on {len(load())} cards.")
        return 0
    if argv[0] == "find":
        if len(argv) < 2:
            print("am vault find WORDS")
            return 2
        for card in find(" ".join(argv[1:])):
            print(f"{card.get('id')}  {card.get('name', '')}  -- {card.get('says', '')}")
        return 0
    if argv[0] == "list":
        for cid in sorted(load()):
            print(cid)
        return 0
    print("am vault: use check, find WORDS or list.")
    return 2
