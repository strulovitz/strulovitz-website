"""The voice sample: the one minute Nir reads once, so his voice can be cloned.

Part 06, section 6.6. The text is plain, like a Guide, with numbers in it.
The recording itself is private and lives in attract-mode-files/voice/ --
never Git, never a chat (AM-LAW 13).
"""

from __future__ import annotations

SAMPLE = """Light leaves a lamp and touches a wet street. The street is flat, and the light bounces into your eye. A lamp hangs three squares above the street. An eye is one square above the street. They are eight squares apart. The bounce spot is six squares from the lamp. The way in is five squares. The way out is five squares too. The two angles are the same. This is the whole trick: the mirror twin of the lamp lies three squares under the street. Draw a straight line from the eye to the twin. It crosses the street at the bounce spot. That is how a wet street holds a whole city upside down. Now a problem from a real competition: a soldier checks a triangular field with a detector that reaches half the height. The least walk is the square root of a squared plus h squared, minus h over two. For a side of eight, the least walk is about seven point one two. The mirror is the half-height line nobody drew. That is the end of the sample.
"""


def main(argv: list[str] | None = None) -> int:
    args = list(argv or [])
    if not args or args[0] in ("-h", "--help", "sample"):
        print("THE VOICE SAMPLE -- read this once, in a quiet room, about one minute.")
        print("Save the recording as attract-mode-files/voice/sample.wav")
        print("It is private: never GitHub, never a chat.")
        print()
        print(SAMPLE)
        return 0
    if args[0] == "test":
        print("am voice test: the voice adapter is not built yet (Part 06, 6.6).")
        return 3
    print("am voice: use sample or test.")
    return 2
