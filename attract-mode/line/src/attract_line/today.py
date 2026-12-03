"""am today -- the one list WAITING FOR NIR. Part 11, 11.9 and 11.12.

It says only what really waits, in the shape the Bible asks: DECIDE, CARRY,
RECORD, UPLOAD, MAKE, ANSWER, DUE.
"""

from __future__ import annotations

import pathlib

from . import level

AM = pathlib.Path(__file__).resolve().parents[3]
LEVEL = "silent-hill-2"
PACKAGES = AM / "packages" / f"level-{LEVEL}"


def main() -> int:
    packed = (
        (PACKAGES / "guide" / "index.html").is_file()
        and (PACKAGES / "toy" / "toy.html").is_file()
        and (PACKAGES / "quiz" / "index.html").is_file()
    )
    print("WAITING FOR NIR")
    print("1. CARRY   the first research sitting for Silent Hill 2 (Part 03, 3.9)")
    print("2. RECORD  the voice sample, about one minute (Part 06, 6.6)")
    if packed:
        print("3. UPLOAD  the Guide, the toy and the Challenge packages to Moodle (Part 08)")
    else:
        print("3. MAKE    the packages: run 'am level pack silent-hill-2'")
        print("4. UPLOAD  nothing yet: the packages are not built")
    print()
    print("The game video is already on YouTube and stands on the Level card:")
    print("  https://www.youtube.com/watch?v=aW7qt7-wqG8")
    print()
    fails = level.check(LEVEL)
    if fails:
        print(f"The golden Level has {len(fails)} open check(s).")
    else:
        print("The golden Level passes every check that exists now.")
    return 0
