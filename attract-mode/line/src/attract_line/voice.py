"""The voice sample: the one minute Nir reads once, so his voice can be cloned.

Part 06, section 6.6. The text is plain, like a Guide, with numbers in it.
The reference recording and this text are public by Nir's decision D139
(2026-12-10): the recording lives under attract-mode-files/voice/reference/
and is also committed under attract-mode/kits/voice/reference/.
"""

from __future__ import annotations

SAMPLE = """Light leaves a lamp and touches a wet street. The street is flat, and the light bounces into your eye. A lamp hangs three squares above the street. An eye is one square above the street. They are eight squares apart. The bounce spot is six squares from the lamp. The way in is five squares. The way out is five squares too. The two angles are the same. This is the whole trick: the mirror twin of the lamp lies three squares under the street. Draw a straight line from the eye to the twin. It crosses the street at the bounce spot. That is how a wet street holds a whole city upside down. Now a problem from a real competition: a soldier checks a triangular field with a detector that reaches half the height. The least walk is the square root of the side squared plus the height squared, minus half the height. For a side of eight, the least walk is about seven point one two. The mirror is the half-height line nobody drew. That is the end of the sample.
"""


def main(argv: list[str] | None = None) -> int:
    args = list(argv or [])
    if not args or args[0] in ("-h", "--help", "sample"):
        print("THE VOICE SAMPLE -- read this once, in a quiet room, about one minute.")
        print("Save the recording under attract-mode-files/voice/reference/ with its exact text beside it.")
        print("It is public by Nir's D139: the recording and the text are also committed in Git.")
        print()
        print(SAMPLE)
        return 0
    if args[0] == "test":
        print("am voice test: not wired to the adapter yet; use kits/voice/adapter.py speak|batch.")
        return 3
    print("am voice: use sample or test.")
    return 2
