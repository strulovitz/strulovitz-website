"""The drawer: the Guide's PICTURE blocks become pictures.

Part 05, sections 5.5 to 5.7. A picture list is made of a small set of words
and the NAMES of points. This file draws them on the 400 by 300 stage and
writes two files for each page: the picture (SVG) and the final positions
(JSON), which the film reads. Nothing here is invented; every place comes
from the numbers file.
"""

from __future__ import annotations

import json
import math
import pathlib
import re

from . import level

AM = pathlib.Path(__file__).resolve().parents[3]
LEVELS = AM / "levels"

STAGE_W, STAGE_H = 400, 300
DOT_R = 4
FONT = 14
MARGIN = 24

DOT = re.compile(r'^dot:\s*([a-z0-9-]+)(?:\s+"([^"]*)")?$')
TEXT = re.compile(r'^text:\s*([a-z0-9-]+)\s+"([^"]*)"$')
LINE = re.compile(r'^(line|dashed-line|arrow):\s*([a-z0-9-]+)\s+to\s+([a-z0-9-]+)$')
SHAPE = re.compile(r'^shape:\s*(.+)$')
CIRCLE = re.compile(r'^circle:\s*([a-z0-9-]+)\s+through\s+([a-z0-9-]+)$')
LIKE = re.compile(r'^like:\s*page\s+(\d+)$')
KIND = re.compile(r'^kind:\s*(\w+)$')
SAYS = re.compile(r'^says:\s*(.+)$')


def scene_map(numbers) -> dict[str, str]:
    out: dict[str, str] = {}
    for scene, points in getattr(numbers, "POINTS", {}).items():
        for name in points:
            out.setdefault(name, scene)
    return out


def choose_scene(names: list[str], numbers) -> str | None:
    count: dict[str, int] = {}
    for scene, points in getattr(numbers, "POINTS", {}).items():
        count[scene] = sum(1 for n in names if n in points)
    best = max(count, key=lambda s: (count[s], s))
    return best if count[best] else None


def frame(points: dict[str, tuple[float, float]],
          pad: float = 0.0) -> tuple[float, float, float]:
    """The frame of a picture is the frame of its SCENE: the smallest box
    that holds ALL the points of the scene, with a margin. `pad` widens it
    by the largest circle radius used anywhere in that scene, so a reach
    circle is never cut off and every page of the scene keeps one frame
    (Part 05, 5.7)."""
    xs = [p[0] for p in points.values()]
    ys = [p[1] for p in points.values()]
    minx, maxx = min(xs) - pad, max(xs) + pad
    miny, maxy = min(ys) - pad, max(ys) + pad
    w = max(maxx - minx, 0.001)
    h = max(maxy - miny, 0.001)
    scale = min((STAGE_W - 2 * MARGIN) / w, (STAGE_H - 2 * MARGIN) / h)
    return scale, minx, miny


def place(p: tuple[float, float], scale: float, minx: float, miny: float):
    """A place in the scene becomes a place on the stage. The scene counts
    up; the stage counts down, so the picture is not upside down."""
    x = MARGIN + (p[0] - minx) * scale
    y = STAGE_H - MARGIN - (p[1] - miny) * scale
    return x, y


def parse_picture(lines: list[str]) -> dict:
    kind = "drawn"
    like = None
    says = ""
    shapes: list[dict] = []
    for raw in lines:
        line = raw.strip()
        if not line:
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
            shapes.append({"kind": "dot", "at": m.group(1), "label": m.group(2) or ""})
            continue
        m = TEXT.match(line)
        if m:
            shapes.append({"kind": "text", "at": m.group(1), "text": m.group(2)})
            continue
        m = LINE.match(line)
        if m:
            shapes.append({"kind": m.group(1), "from": m.group(2), "to": m.group(3)})
            continue
        m = CIRCLE.match(line)
        if m:
            shapes.append({"kind": "circle", "centre": m.group(1), "rim": m.group(2)})
            continue
        m = SHAPE.match(line)
        if m:
            names = [n.strip() for n in m.group(1).split(",") if n.strip()]
            shapes.append({"kind": "shape", "points": names})
            continue
    return {"kind": kind, "like": like, "says": says, "shapes": shapes}


def names_of(shapes: list[dict]) -> set[str]:
    out: set[str] = set()
    for shape in shapes:
        for key in ("at", "from", "to", "centre", "rim"):
            if key in shape:
                out.add(shape[key])
        for key in ("points",):
            out.update(shape.get(key, []))
    return out


def label_box(x: float, y: float, text: str):
    w = max(8, len(text) * 7)
    return x, y - FONT, x + w, y + 3


def overlaps(a, b) -> bool:
    return not (a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1])


def draw_frame(page: dict, numbers) -> tuple[str, dict]:
    parsed = parse_picture(page["picture"])
    if parsed["kind"] != "drawn":
        return "", parsed, parsed["shapes"]
    shapes = []
    if parsed["like"] is not None:
        earlier = next((p for p in page["earlier"] if p["number"] == parsed["like"]), None)
        if earlier is not None:
            shapes = [dict(s) for s in earlier.get("shapes", [])]
    base_count = len(shapes)
    shapes.extend(parsed["shapes"])
    names = names_of(shapes)
    scene = choose_scene(sorted(names), numbers)
    if scene is None:
        return "", parsed, shapes
    points = numbers.POINTS[scene]
    scale, minx, miny = frame(points, page.get("pad", 0.0))

    placed = []
    for shape in shapes:
        s = dict(shape)
        if "from" in s:
            s["_from"] = place(points[s["from"]], scale, minx, miny)
        if "to" in s:
            s["_to"] = place(points[s["to"]], scale, minx, miny)
        if "at" in s:
            s["_at"] = place(points[s["at"]], scale, minx, miny)
        if "centre" in s:
            s["_centre"] = place(points[s["centre"]], scale, minx, miny)
            s["_rim"] = place(points[s["rim"]], scale, minx, miny)
            s["_r"] = math.dist(s["_centre"], s["_rim"])
        if "points" in s:
            s["_points"] = [place(points[n], scale, minx, miny) for n in s["points"]]
        placed.append(s)

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {STAGE_W} {STAGE_H}" width="{STAGE_W}" height="{STAGE_H}">',
             f'<rect x="0" y="0" width="{STAGE_W}" height="{STAGE_H}" fill="#ffffff"/>']
    labels = []
    seen_labels: set[tuple[float, float, str]] = set()
    for shape in shapes:
        if shape["kind"] == "dot":
            x, y = place(points[shape["at"]], scale, minx, miny)
            parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{DOT_R}" fill="#1b1f24"/>')
            if shape.get("label"):
                key = (round(x, 1), round(y, 1), shape["label"])
                if key not in seen_labels:
                    seen_labels.add(key)
                    labels.append((x, y, shape["label"]))
        elif shape["kind"] == "text":
            x, y = place(points[shape["at"]], scale, minx, miny)
            key = (round(x, 1), round(y, 1), shape["text"])
            if key not in seen_labels:
                seen_labels.add(key)
                labels.append((x, y, shape["text"]))
        elif shape["kind"] in ("line", "dashed-line", "arrow"):
            x1, y1 = place(points[shape["from"]], scale, minx, miny)
            x2, y2 = place(points[shape["to"]], scale, minx, miny)
            dash = ' stroke-dasharray="6 4"' if shape["kind"] == "dashed-line" else ""
            parts.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#1b1f24" stroke-width="2"{dash}/>')
            if shape["kind"] == "arrow":
                parts.append(f'<circle cx="{x2:.2f}" cy="{y2:.2f}" r="2.5" fill="#1b1f24"/>')
        elif shape["kind"] == "circle":
            cx, cy = place(points[shape["centre"]], scale, minx, miny)
            rx, ry = place(points[shape["rim"]], scale, minx, miny)
            r = math.dist((cx, cy), (rx, ry))
            parts.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="#1b1f24" stroke-width="2"/>')
        elif shape["kind"] == "shape":
            pts = " ".join(f"{place(points[n], scale, minx, miny)[0]:.2f},{place(points[n], scale, minx, miny)[1]:.2f}" for n in shape["points"])
            parts.append(f'<polygon points="{pts}" fill="#eaf0f6" stroke="#1b1f24" stroke-width="2"/>')

    used_dots = []
    for s in shapes:
        if s["kind"] == "dot":
            used_dots.append(place(points[s["at"]], scale, minx, miny))
    placed_labels = []
    for x, y, text in labels:
        box = None
        for dx, dy in ((8, 4), (8, -14), (-8, 4), (-8, -14), (0, -18), (0, 18)):
            cand = label_box(x + dx, y + dy, text)
            if any(overlaps(cand, b) for b in placed_labels):
                continue
            if any(math.dist((x + dx, y + dy), dot) < DOT_R + 6 for dot in used_dots):
                continue
            box = cand
            break
        if box is None:
            box = label_box(x + 8, y + 4, text)
        placed_labels.append(box)
        parts.append(f'<text x="{x + 8:.2f}" y="{y + 4:.2f}" font-family="system-ui, sans-serif" font-size="{FONT}" fill="#1b1f24">{text}</text>')
    parts.append("</svg>")
    final = {
        "scene": scene,
        "page": page["number"],
        "says": parsed["says"],
        "frame": {"scale": scale, "minx": minx, "miny": miny},
        "shapes": [],
    }
    for s in placed:
        plain = {k: v for k, v in s.items() if not k.startswith("_")}
        for key in ("from", "to", "at", "centre", "rim"):
            if "_" + key in s:
                plain[key] = list(s["_" + key])
        if "_r" in s:
            plain["r"] = s["_r"]
        if "_points" in s:
            plain["points"] = [list(p) for p in s["_points"]]
        final["shapes"].append(plain)
    return "\n".join(parts), final, shapes


def pictures(name: str) -> list[str]:
    folder = LEVELS / name
    numbers = level.load_numbers(folder)
    guide = (folder / "guide.md").read_text(encoding="utf-8")
    pages = level.parse_pages(guide)
    out_dir = folder / "pictures"
    out_dir.mkdir(exist_ok=True)

    # PASS 1: resolve every page's shapes, then give each SCENE one frame:
    # all its points, padded by the largest circle body drawn in it.
    seen: list[dict] = []
    prepared: list[tuple[dict, list[dict]]] = []
    for page in pages:
        page["earlier"] = list(seen)
        parsed = parse_picture(page["picture"]) if page["picture"] else {"kind": "drawn", "shapes": []}
        shapes: list[dict] = []
        if page["picture"] and parsed.get("kind") == "drawn":
            if parsed.get("like") is not None:
                earlier = next((p for p in page["earlier"] if p["number"] == parsed["like"]), None)
                if earlier is not None:
                    shapes = [dict(s) for s in earlier.get("shapes", [])]
            shapes.extend(parsed.get("shapes", []))
        prepared.append((page, shapes))
        seen.append({"number": page["number"], "shapes": shapes})

    pads: dict[str, float] = {}
    for page, shapes in prepared:
        if not shapes:
            continue
        scene = choose_scene(sorted(names_of(shapes)), numbers)
        if scene is None:
            continue
        points = numbers.POINTS[scene]
        for shape in shapes:
            if shape.get("kind") == "circle":
                rad = math.dist(points[shape["centre"]], points[shape["rim"]])
                pads[scene] = max(pads.get(scene, 0.0), rad)

    # PASS 2: draw with the scene's frame.
    fails: list[str] = []
    for page, _shapes in prepared:
        if not page["picture"]:
            continue
        page["earlier"] = [{"number": n, "shapes": s} for n, s in
                           ((p["number"], sh) for p, sh in prepared if p["number"] < page["number"])]
        parsed = parse_picture(page["picture"])
        names = names_of(_shapes)
        scene = choose_scene(sorted(names), numbers) if _shapes else None
        page["pad"] = pads.get(scene, 0.0) if scene else 0.0
        svg, final, resolved = draw_frame(page, numbers)
        if parsed["kind"] == "drawn":
            if not svg:
                fails.append(f"page {page['number']}: no point of the picture is known.")
            else:
                (out_dir / f"page-{page['number']:02d}.svg").write_text(svg, encoding="utf-8")
                (out_dir / f"page-{page['number']:02d}.json").write_text(
                    json.dumps(final, indent=2), encoding="utf-8"
                )
    return fails


def command(argv: list[str]) -> int:
    if len(argv) < 2 or argv[0] != "pictures":
        print("am level pictures NAME")
        return 2
    fails = pictures(argv[1])
    if fails:
        for line in fails:
            print(line)
        return 1
    print(f"level-{argv[1]}: the drawn pictures are written into pictures/.")
    return 0
