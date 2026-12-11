"""The numbers and points of level-silent-hill-2.

Part 04, section 4.11. Every number a visitor sees is worked out here, and
every place in a picture is a named POINT. The Guide and the Challenge type
names in curly brackets, never digits.

The Level is the mirror Level: IMO 1973, Problem 4, with a = 8 so that the
squares are whole numbers. The toy reuses the lamp and the puddle.
"""

from __future__ import annotations

from math import sqrt

NUMBERS: dict[str, float] = {
    # Checkpoint 1: the lamp and its puddle twin.
    "lamp-up": 3,
    "twin-down": 3,
    "spot-along": 4,
    "lamp-to-spot": sqrt(3**2 + 4**2),
    "twin-to-spot": sqrt(3**2 + 4**2),
    "lamp-try-up": 5,
    "spot-try-along": 12,
    "lamp-try-up-square": 25,
    "spot-try-square": 144,
    "lamp-try-sum": 169,
    "lamp-try-distance": sqrt(5**2 + 12**2),
    "twin-try-distance": sqrt(5**2 + 12**2),
    "lamp-up-square": 9,
    "spot-square": 16,
    "lamp-twin-sum": 25,
    "lamp-twin-distance": sqrt(3**2 + 4**2),
    # Checkpoint 2: the wall and the two runners.
    "wall-a-up": 3,
    "wall-b-up": 3,
    "wall-apart": 8,
    "wall-bounce": 4,
    "wall-under": 3 + sqrt(8**2 + 3**2),
    "wall-two": 2,
    "wall-two-a": sqrt(3**2 + 2**2),
    "wall-two-b": sqrt(6**2 + 3**2),
    "wall-two-total": sqrt(3**2 + 2**2) + sqrt(6**2 + 3**2),
    "wall-bounce-a": sqrt(3**2 + 4**2),
    "wall-bounce-b": sqrt(4**2 + 3**2),
    "wall-length": sqrt(3**2 + 4**2) + sqrt(3**2 + 4**2),
    "wall-b-try-up": 6,
    "wall-try-apart": 12,
    "wall-try-across": 12,
    "wall-try-up": 9,
    "wall-try-across-square": 144,
    "wall-try-up-square": 81,
    "wall-try-line-sum": 225,
    "wall-try-bounce": 4,
    "wall-try-a": sqrt(3**2 + 4**2),
    "wall-try-b": sqrt(6**2 + 8**2),
    "wall-try-length": sqrt(3**2 + 4**2) + sqrt(6**2 + 8**2),
    "wall-try-other": sqrt(6**2 + 3**2) + sqrt(6**2 + 6**2),
    "wall-try-other-at": 6,
    # Checkpoint 3: the coin and its reach circle.
    "coin-away": 10,
    "reach": 4,
    "walk": 6,
    "coin-height": 10,
    "lowest-height": 6,
    "coin-try-height": 8,
    "coin-try-lowest": 4,
    "coin-try-spots": 1,
    "coin-try-height-square": 64,
    "coin-try-lowest-square": 16,
    # Checkpoint 4: one stamp over three corners.
    "stamp-radius": 5,
    "stamp-square": 25,
    "corner-a-x": 4,
    "corner-a-y": 0,
    "corner-b-x": 0,
    "corner-b-y": 3,
    "corner-c-x": -3,
    "corner-c-y": -4,
    "corner-a-square": 16,
    "corner-b-square": 9,
    "corner-c-square": 25,
    "poke-x": 4,
    "poke-y": 4,
    "poke-square": 32,
    "try-a-x": 3,
    "try-a-y": 4,
    "try-b-x": -4,
    "try-b-y": 3,
    "try-c-x": 0,
    "try-c-y": -5,
    "try-a-square": 25,
    "try-b-square": 25,
    "try-c-square": 25,
    # The Boss, with a = 8.
    "boss-a": 8,
    "boss-b-twin-up": sqrt(48),
    "boss-h-square": 48,
    "boss-h": sqrt(48),
    "boss-r-square": 12,
    "boss-r": sqrt(12),
    "boss-line-square": 112,
    "boss-line": sqrt(112),
    "boss-min": sqrt(112) - sqrt(12),
    "boss-min-over-a": 0.89,
    "cover-ka-square": 7,
    "cover-ke-square": 3,
    "cover-me-square": 4,
    "cover-mc-square": 12,
    "cover-lb-square": 7,
    "cover-ld-square": 3,
    "cover-nl": sqrt(12) - sqrt(7),
    "cover-nf": 3.46,
    "cover-nd": 2.55,
}

POINTS: dict[str, dict[str, tuple[float, float]]] = {
    "street": {
        "street-left": (-1, 0),
        "street-right": (9, 0),
        "lamp": (0, 3),
        "eye": (8, 1),
        "middle-spot": (4, 0),
        "spot": (6, 0),
        "twin": (0, -3),
    },
    "wall": {
        "wall-left": (-1, 0),
        "wall-right": (13, 0),
        "a": (0, 3),
        "b": (8, 3),
        "a-try": (0, 3),
        "b-try": (12, 6),
        "bounce": (4, 0),
        "bounce-try": (4, 0),
        "b-twin": (8, -3),
        "b-try-twin": (12, -6),
    },
    "coin": {
        "coin": (0, 10),
        "coin-lowest": (0, 6),
        "coin-try": (0, 8),
        "coin-try-lowest": (0, 4),
    },
    "stamp": {
        "centre": (0, 0),
        "corner-a": (4, 0),
        "corner-b": (0, 3),
        "corner-c": (-3, -4),
        "poke": (4, 4),
        "try-a": (3, 4),
        "try-b": (-4, 3),
        "try-c": (0, -5),
    },
    "boss": {
        "a": (0, 0),
        "b": (8, 0),
        "c": (4, sqrt(48)),
        "f": (4, 0),
        "e": (2, sqrt(48) / 2),
        "d": (6, sqrt(48) / 2),
        "m": (4, sqrt(48) / 2),
        "n": (4 + sqrt(12) * 4 / 8, sqrt(48) / 2 - sqrt(12) * sqrt(48) / 8),
        "k": (2, sqrt(48) / 4),
        "l": (6, sqrt(48) / 4),
        "b-twin": (8, sqrt(48)),
        "b-reach": (8, sqrt(12)),
        "c-reach": (4 + sqrt(12), sqrt(48)),
        "x": (2, sqrt(48) / 2),
    },
}

LISTS: dict[str, list[list[float]]] = {
    "sign": [[2, 2], [2, 3], [2, 4], [3, 4], [4, 4], [4, 3], [4, 2],
             [3, 2], [5, 2], [6, 3], [5, 4]],
}

ANSWERS: dict[str, dict[str, float | str]] = {
    "q1": {"right": 13, "slip": 12, "slip2": 6.5, "near": 12.5},
    "q2": {"right": 5, "slip": 4, "slip2": 3, "near": 6},
    "q3": {"right": 15, "slip": 10, "slip2": 12, "near": 14},
    "q4": {"right": 4, "slip": 6, "slip2": 3, "near": 5},
    "q5": {"right": 4, "slip": 8, "slip2": 2, "near": 4.5},
    "q6": {"right": 1, "slip": 2, "slip2": 0, "near": 3},
    "q7": {"right": 25, "slip": 16, "slip2": 9, "near": 30},
    "q8": {"right": 32, "slip": 25, "slip2": 16, "near": 36},
    "q9": {"right": 7.12, "slip": 8, "slip2": 6.93, "near": 7},
    "q10": {"right": 12, "slip": 7, "slip2": 4, "near": 11},
}

TOY_TESTS = [
    {"task": 1, "set": 4, "done": "no", "lightAtEyeHeight": 5.33},
    {"task": 1, "set": 6, "done": "yes", "lightAtEyeHeight": 8},
    {"task": 3, "machine": True, "done": "yes", "twins": 11},
]


def main() -> None:
    print("NUMBERS")
    for name, value in NUMBERS.items():
        print(f"{name:24s} {value:g}")
    print()
    for scene, points in POINTS.items():
        print(f"SCENE {scene}")
        for name, (x, y) in points.items():
            print(f"{name:16s} {x:g} , {y:g}")
        print()
    for name, row in LISTS.items():
        print(f"LIST {name}")
        print("  ".join(f"{x:g},{y:g}" for x, y in row))
        print()
    for name, row in ANSWERS.items():
        print(f"ANSWERS {name}")
        for key, value in row.items():
            print(f"  {key:8s} {value}")
        print()
    print("TOY TESTS")
    for test in TOY_TESTS:
        print(" ", test)


if __name__ == "__main__":
    main()

# THE MEANING OF EACH NUMBER, for the film's spoken-numbers panel
# (Part 05, 5.4: a name, a value, a meaning). English and Hebrew.
MEANINGS: dict[str, tuple[str, str]] = {
    "lamp-up": ("lamp height", "גובה המנורה"),
    "twin-down": ("twin depth", "עומק התאומה"),
    "spot-along": ("spot along the line", "הנקודה לאורך הקו"),
    "lamp-to-spot": ("lamp to spot", "מהמנורה לנקודה"),
    "twin-to-spot": ("twin to spot", "מהתאומה לנקודה"),
    "wall-a-up": ("A height", "גובה A"),
    "wall-b-up": ("B height", "גובה B"),
    "wall-apart": ("A to B", "מ־A ל־B"),
    "wall-under": ("path under A", "הדרך מתחת ל־A"),
    "wall-two": ("touched at", "נגיעה ב־"),
    "wall-two-total": ("path at that spot", "הדרך בנגיעה שם"),
    "wall-bounce": ("bounce spot", "נקודת הפגיעה"),
    "wall-length": ("shortest path", "הדרך הקצרה"),
    "coin-away": ("coin distance", "מרחק המטבע"),
    "reach": ("detector reach", "טווח הגלאי"),
    "walk": ("walk straight", "הליכה ישרה"),
    "coin-height": ("coin height", "גובה המטבע"),
    "lowest-height": ("lowest point", "הנקודה הנמוכה"),
    "stamp-radius": ("stamp radius", "רדיוס החותמת"),
    "stamp-square": ("stamp square", "ריבוע החותמת"),
    "corner-a-square": ("corner A square", "ריבוע קודקוד A"),
    "corner-b-square": ("corner B square", "ריבוע קודקוד B"),
    "corner-c-square": ("corner C square", "ריבוע קודקוד C"),
    "poke-x": ("corner moved across", "הקודקוד הוזז לרוחב"),
    "poke-y": ("corner moved up", "הקודקוד הוזז למעלה"),
    "poke-square": ("moved corner square", "ריבוע הקודקוד שהוזז"),
    "boss-r": ("detector reach", "טווח הגלאי"),
    "boss-h": ("triangle height", "גובה המשולש"),
    "boss-b-twin-up": ("twin B height", "גובה תאומת B"),
    "boss-line-square": ("A to twin B, square", "ריבוע A עד תאומת B"),
    "boss-line": ("A to twin B", "A עד תאומת B"),
    "boss-min": ("shortest sweep", "המעבר הקצר"),
    "boss-min-over-a": ("sweep divided by side", "המעבר חלקי הצלע"),
    "boss-r-square": ("reach square", "ריבוע הטווח"),
    "cover-ka-square": ("stamp K, A square", "ריבוע חותמת K,A"),
    "cover-ke-square": ("stamp K, E square", "ריבוע חותמת K,E"),
    "cover-me-square": ("stamp M, E square", "ריבוע חותמת M,E"),
    "cover-mc-square": ("stamp M, C square", "ריבוע חותמת M,C"),
    "cover-lb-square": ("stamp L, B square", "ריבוע חותמת L,B"),
    "cover-ld-square": ("stamp L, D square", "ריבוע חותמת L,D"),
    "cover-nl": ("N to L", "מ־N ל־L"),
    "cover-nf": ("N to F", "מ־N ל־F"),
}

# WHERE EACH SPOKEN NUMBER GOES IN THE PICTURE (the film writes it beside the
# line or point it measures, like a maths textbook). Specs:
#   ("scene",  x, y,  dx, dy)      scene place, then a stage offset in px
#   ("seg",    p1, p2, t, side)    t along the segment, side ±1 across it
#   ("point",  p, dx, dy)          at a point, then a stage offset
#   ("circle", c, rim, angle, dx, dy)  on the circle at an angle in degrees
ANCHORS: dict[str, tuple] = {
    # Checkpoint 1
    "lamp-up": ("scene", 0, 1.5, 12, 0),
    "twin-down": ("scene", 0, -1.5, 12, 0),
    "spot-along": ("scene", 3, 0, 0, 16),
    "lamp-to-spot": ("seg", "lamp", "spot", 0.5, -1),
    "twin-to-spot": ("seg", "spot", "twin", 0.5, 1),
    # Checkpoint 2
    "wall-a-up": ("scene", 0, 1.5, -14, 0),
    "wall-b-up": ("scene", 8, 1.5, 14, 0),
    "wall-apart": ("scene", 4, 0, 0, 16),
    "wall-under": ("scene", 0, 0, -22, 16),
    "wall-two": ("scene", 2, 0, 0, 16),
    "wall-two-total": ("scene", 2, 0, -22, 0),
    "wall-bounce": ("scene", 4, 0, 0, -16),
    "wall-length": ("seg", "bounce", "b", 0.5, 1),
    # Checkpoint 3
    "coin-away": ("point", "coin", -18, -8),
    "reach": ("scene", 0, 8, 12, 0),
    "walk": ("point", "coin", 18, 10),
    "coin-height": ("point", "coin", -18, -10),
    "lowest-height": ("point", "coin-lowest", -18, 10),
    # Checkpoint 4
    "stamp-radius": ("circle", "centre", "corner-a", 45, 10, -5),
    "stamp-square": ("circle", "centre", "corner-a", -45, 10, 5),
    "corner-a-square": ("point", "corner-a", 0, 16),
    "corner-b-square": ("point", "corner-b", -16, -12),
    "corner-c-square": ("point", "corner-c", -16, 12),
    "poke-x": ("point", "poke", -10, -18),
    "poke-y": ("point", "poke", 16, -18),
    "poke-square": ("point", "poke", 4, 18),
    # The Boss
    "boss-r": ("circle", "b", "b-reach", 0, 12, 0),
    "boss-h": ("seg", "c", "m", 0.5, 1),
    "boss-b-twin-up": ("seg", "b", "b-twin", 0.5, 1),
    "boss-line-square": ("seg", "a", "b-twin", 0.5, -1),
    "boss-line": ("seg", "a", "b-twin", 0.72, 1),
    "boss-min": ("seg", "m", "n", 0.5, -1),
    "boss-min-over-a": ("seg", "a", "m", 0.5, -1),
    "boss-r-square": ("circle", "b", "b-reach", 90, 0, -12),
    "cover-ka-square": ("seg", "k", "a", 0.5, -1),
    "cover-ke-square": ("seg", "k", "e", 0.5, -1),
    "cover-me-square": ("seg", "m", "e", 0.5, -1),
    "cover-mc-square": ("seg", "m", "c", 0.5, 1),
    "cover-lb-square": ("seg", "l", "b", 0.5, 1),
    "cover-ld-square": ("seg", "l", "d", 0.5, 1),
    "cover-nl": ("seg", "n", "l", 0.5, 1),
    "cover-nf": ("seg", "n", "f", 0.5, 1),
}
