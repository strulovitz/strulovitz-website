"""The one entry point: am WORD. Part 01, section 1.10.

Every word lives here, so a cheap model never has to guess which script to run.
"""

from __future__ import annotations

import sys

from . import doctor, level, serve, today, vault, voice

WORDS = {
    "doctor": "checks this PC and prints a plain-language report (Part 01, 1.10)",
    "serve": "on | off | sync | status | takeover | nightly | selfcheck (Part 09)",
    "moodle": "update -- the monthly check; a full sync arrives with Part 08",
    "backup": "stick -- the weekly AMBACKUP copy (Part 09, 9.10)",
    "tidy": "lists what could go; deletes nothing without Nir (Part 09, 9.8)",
    "vault": "check | find WORDS | list -- the cards of Part 02",
    "level": "check NAME | status NAME | pictures NAME | pack NAME [en|he] | open NAME [en|he] | voice NAME [en|he] [voxcpm2|drama3] [--list] (Parts 04, 06)",
    "voice": "sample | test -- the one minute of reading for Nir's cloned voice (Part 06)",
    "today": "prints the one list WAITING FOR NIR (Part 11, 11.12)",
    "build": "builds the plain files and course files into work/ (Part 05 -- not built yet)",
    "publish": "builds, tests, then copies into public/ and pushes (Part 05 -- not built yet)",
}


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help", "help"):
        print("Usage: am WORD")
        for word, what in WORDS.items():
            print(f"  {word:8s} {what}")
        return 0 if args else 1

    word, rest = args[0], args[1:]
    if word == "doctor":
        return doctor.main()
    if word == "serve":
        return serve.main(rest)
    if word == "moodle":
        if rest and rest[0] == "update":
            return serve.cmd_moodle_update(rest[1:])
        if rest and rest[0] == "sync":
            return serve.cmd_sync(rest[1:])
        print("am moodle: use 'am moodle update' (or 'am moodle sync' from a timer).")
        return 2
    if word == "backup":
        if rest and rest[0] == "stick":
            return serve.cmd_backup_stick(rest[1:])
        print("am backup: use 'am backup stick'.")
        return 2
    if word == "tidy":
        return serve.cmd_tidy(rest)
    if word == "vault":
        return vault.command(rest)
    if word == "level":
        return level.command(rest)
    if word == "voice":
        return voice.main(rest)
    if word == "today":
        return today.main()
    if word in WORDS:
        print(f"am {word}: not built yet. {WORDS[word]}")
        return 3
    print(f"am: I do not know the word '{word}'.")
    print("Known words: " + ", ".join(WORDS))
    return 2
