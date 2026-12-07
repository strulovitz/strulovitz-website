#!/usr/bin/env python3
"""
BUILDING EACH EDITION'S OWN GALAXY
==================================

WHAT THIS IS, IN ONE SENTENCE
The stage that turns one model's tags and links into one four-dimensional world
of its own, so that switching edition on the website rearranges the sky.

EIGHT EDITIONS MEANS EIGHT GALAXIES (DECISIONS.md decision 20)
Nothing is shared between editions except the frozen sources. Each model chose
its own tags, wrote its own encyclopedia entries and decided for itself which
stories a reader should go to next, and those choices are exactly what decides
where things sit and what they sit beside. Nir: "if one editor in Wikipedia is
dumb, and make dumb links, then this is also a test of intelligence that we
want." So a model that links unrelated things gets a visibly stranger galaxy,
and that is a result, not a fault to be fixed.

THE TWO KINDS OF NODE, AND WHAT THE FOURTH DIMENSION MEANS
1. STORY nodes: something that happened, tied to a date. Raw news.
2. CONCEPT nodes: the encyclopedia. "What a bacteriophage is." No date. Written
   to stay true a year from now.
The fourth coordinate, w, is the distance between those two things
(bible/part-03.md 3.5, W-DEFINITION 1): raw news at one end, settled knowledge
at the other. Slide the slab outward and you are reading this week; slide it
inward and you are reading the encyclopedia. A story drifts inward as it ages,
so a reader coming back in a month sees this week's weather hanging outside the
geography.

WHERE x, y AND z COME FROM (bible/part-03.md 3.2)
A force layout: nodes pull together when they share tags or a link, and push
apart otherwise, until the whole thing settles. The simulation owns only x, y
and z and NEVER touches w, because a simulated fourth coordinate is meaningless
residue while a chosen one is readable.

THE NO-JUMPING RULE, WITHIN AN EDITION (bible/part-03.md 3.2 alignment)
When a galaxy is rebuilt after new stories arrive, the new layout is rotated to
sit as close as possible to the old one, so a reader's map does not silently
become a different map. This applies WITHIN one edition over time. It is
deliberately NOT applied between editions: they are supposed to differ.

HOW TO RUN IT
    cd pipeline && uv run stages/layout.py                 (every edition)
    cd pipeline && uv run stages/layout.py --model <id>    (just one)
Safe to re-run: it recomputes from what is on disk and writes the result whole.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import date, datetime, timezone
from pathlib import Path

import networkx as nx
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lib.db import connect, log_job, read_editions_for_models  # noqa: E402
from lib.llm import Seat, model_by_id, seat_of_model, seats  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
STORIES = REPO_ROOT / "content" / "stories"
GALAXIES = REPO_ROOT / "content" / "galaxies"

# The layout is deterministic: the same tags and links always produce the same
# galaxy, on any machine, forever. That is what makes a rebuild trustworthy.
RANDOM_SEED = 20260821

# Where the two kinds of node live along the fourth axis. These are the anchors
# from bible/part-03.md 3.5, narrowed to the two kinds this magazine actually
# has. A story starts at the raw-news end and creeps inward as it ages; an
# encyclopedia entry sits at the settled end and does not move.
W_FRESH_NEWS = -1.0
W_SETTLED_NEWS = 0.0
W_ENCYCLOPEDIA = 0.7

# How long a story takes to drift from "raw news" to "part of the record", in
# days. Ninety days is a season: long enough that a story is still news when a
# reader comes back next month, short enough that a year-old story has clearly
# settled.
DAYS_TO_SETTLE = 90.0


def w_for_story(published: str, today: date | None = None) -> float:
    """
    How far along the news-to-knowledge axis a story sits, from its age.

    Smooth, not stepped, so a returning reader sees things MOVE rather than
    jump between shelves.
    """
    today = today or datetime.now(timezone.utc).date()
    try:
        when = date.fromisoformat(published[:10])
    except (ValueError, TypeError):
        return W_FRESH_NEWS
    days = max(0.0, (today - when).days)
    # A curve that moves quickly at first and then slows, so the difference
    # between "today" and "last week" is visible, and the difference between
    # "one year" and "two years" is not pretended to be large.
    settled = 1.0 - math.exp(-days / (DAYS_TO_SETTLE / 2.0))
    return W_FRESH_NEWS + (W_SETTLED_NEWS - W_FRESH_NEWS) * settled


def read_editions(seat: Seat) -> list[dict]:
    """
    Every rendering produced under this SEAT, across all its writers, in story
    order - READ FROM THE DATABASE, not from files. Decision 27 / Bible 10.10:
    a seat's world lives across model handoffs, so the old holder's stories and
    the new holder's stories are one galaxy. Part 01 1.5 iron rule 3: every
    stage reads through Neo4j; files on disk are caches and exports, never truth.
    """
    with connect() as db:
        return read_editions_for_models(db, list(seat.model_slugs))


def build_graph(editions: list[dict]) -> tuple[nx.Graph, dict[str, dict]]:
    """
    Turn one model's choices into a graph.

    Nodes: one per story, plus one per encyclopedia entry it wrote. Where two
    stories produced an entry with the same slug, they become ONE node with two
    explanations, because that is the model saying the same idea matters twice.

    Edges, and what each one means:
      story  -> concept   this article leans on that idea (the strongest bond)
      story  -> story     this editor said read that one next
      story  -> story     they share tags (weaker, one edge per shared tag)

    There are deliberately NO concept-to-concept edges (Nir, 2026-09-04): the
    only thing that really connects two ideas is the article that explains
    them both, so every concept hangs from its story by a stem and from
    nothing else.
    """
    graph = nx.Graph()
    nodes: dict[str, dict] = {}

    for edition in editions:
        produced = edition["produced"]
        story_id = f"story:{edition['story']}"
        nodes[story_id] = {
            "id": story_id,
            "kind": "story",
            "slug": edition["story"],
            "headline": produced.get("headline", ""),
            "tldr": produced.get("tldr", ""),
            "tags": [str(t).lower() for t in produced.get("tags") or []],
            "published": edition["story_published"],
            "w": w_for_story(edition["story_published"]),
            "story_title": edition["story_title"],
        }
        graph.add_node(story_id)

        for concept in produced.get("concepts") or []:
            slug = str(concept.get("slug") or "").strip().lower()
            if not slug:
                continue
            concept_id = f"concept:{slug}"
            if concept_id not in nodes:
                nodes[concept_id] = {
                    "id": concept_id, "kind": "concept", "slug": slug,
                    "headline": concept.get("term", slug),
                    "tldr": _first_sentence(concept.get("explanation", "")),
                    "tags": [], "published": "", "w": W_ENCYCLOPEDIA,
                    "explained_in": [],
                    "explanations": [],
                }
                graph.add_node(concept_id)
            nodes[concept_id]["explanations"].append({
                "from_story": edition["story"],
                "text": concept.get("explanation", ""),
            })
            nodes[concept_id]["explained_in"].append(edition["story"])
            graph.add_edge(story_id, concept_id, weight=3.0, why="leans on")

    # The editor's own "read this next" links, which are its strongest opinion
    # about how knowledge fits together.
    for edition in editions:
        story_id = f"story:{edition['story']}"
        for other in edition["produced"].get("related") or []:
            other_id = f"story:{str(other).strip()}"
            if other_id in nodes and other_id != story_id:
                graph.add_edge(story_id, other_id, weight=4.0, why="read next")

    # Shared tags: a weaker pull, but it is what stops a small magazine from
    # being a scatter of unconnected dots.
    stories = [n for n in nodes.values() if n["kind"] == "story"]
    for index, first in enumerate(stories):
        for second in stories[index + 1:]:
            shared = set(first["tags"]) & set(second["tags"])
            if shared:
                a, b = first["id"], second["id"]
                weight = 1.0 * len(shared)
                if graph.has_edge(a, b):
                    graph[a][b]["weight"] += weight
                    graph[a][b]["why"] += f", shares {'/'.join(sorted(shared))}"
                else:
                    graph.add_edge(a, b, weight=weight, why=f"shares {'/'.join(sorted(shared))}")

    # NO CONCEPT-TO-CONCEPT EDGES. Nir's ruling, 2026-09-04, his words: "each
    # article needs to be connected to its concepts... the only thing that
    # really connects them in real life is that they are all connected to one
    # article." This stage used to also tie every two ideas explained by the
    # same article to each other ("explained together"), which drew little
    # concept-to-concept clusters with no article in sight. Those edges are
    # gone. The story -> concept stem above is the ONLY edge a concept gets:
    # every idea hangs from the article that explains it, like leaves on one
    # branch, and two ideas meet only by meeting AT their article.

    return graph, nodes


def _first_sentence(text: str, limit: int = 140) -> str:
    """The opening sentence of an explanation, for the hover card."""
    cleaned = " ".join(str(text).split())
    cut = cleaned[:limit]
    stop = max(cut.rfind(". "), cut.rfind("? "), cut.rfind("! "))
    return (cut[:stop + 1] if stop > 40 else cut).strip()


def _park_directions(count: int) -> list[tuple[float, float, float]]:
    """
    Deterministic, well-spread unit vectors on the sphere (a golden-angle
    spiral), so when a world has islands there is one stable, sensible
    place to park each of them.
    """
    golden = math.pi * (3.0 - math.sqrt(5.0))
    out = []
    for i in range(count):
        z = 1.0 - 2.0 * (i + 0.5) / max(1, count)
        r = math.sqrt(max(0.0, 1.0 - z * z))
        theta = golden * i
        out.append((r * math.cos(theta), r * math.sin(theta), z))
    return out


def _settle_component(graph: nx.Graph) -> dict[str, np.ndarray]:
    """One component's own spring layout, deterministic under RANDOM_SEED."""
    raw = nx.spring_layout(
        graph, dim=3, weight="weight", seed=RANDOM_SEED,
        iterations=400, k=1.4 / math.sqrt(graph.number_of_nodes()),
    )
    return {node: np.array(raw[node], dtype=float) for node in graph.nodes}


def place(graph: nx.Graph, nodes: dict[str, dict]) -> dict[str, tuple[float, float, float]]:
    """
    Settle the graph in three dimensions, then fit it into the unit box.

    Uses a spring layout: linked nodes pull together, everything pushes apart.
    Deterministic under RANDOM_SEED, so the same choices always make the same
    galaxy (bible/part-03.md 3.2, the layout contract).

    THE ISLAND RULE (2026-09-11, GPT's nvidia story). A model can write an
    article whose concepts no other article shares and whose read-next
    choices point nowhere - then that story and its concepts form a
    component with no spring holding it to the rest of the world. Two
    free-floating components push apart for the whole run, and the
    fit-to-box scale below then divides EVERYTHING by that drifting gap:
    ten stories clumped onto one point, exactly what Nir saw in GPT's sky.
    So when there is more than one component, each is settled on its own
    and the islands are parked in sight of the main world, at an honest
    distance set by their sizes. An island stays visibly its own little
    cluster - that truth comes from the model's own choices and is kept -
    but it can never again stretch the world it belongs to.
    """
    if graph.number_of_nodes() == 0:
        return {}
    if graph.number_of_nodes() == 1:
        return {next(iter(graph.nodes)): (0.0, 0.0, 0.0)}

    components = sorted(nx.connected_components(graph), key=len, reverse=True)
    if len(components) == 1:
        settled = _settle_component(graph)
    else:
        biggest = len(components[0])
        directions = _park_directions(len(components) - 1)
        settled = {}
        for index, component in enumerate(components):
            own = _settle_component(graph.subgraph(component))
            own_points = np.array([own[n] for n in component], dtype=float)
            centre = own_points.mean(axis=0)
            extent = float(np.abs(own_points - centre).max()) or 1.0
            # An island stays small but never a dot: at least a fifth of the
            # main world's reach, growing with the cube root of its share.
            radius = max(0.2, (len(component) / biggest) ** (1.0 / 3.0))
            for n in component:
                settled[n] = (own[n] - centre) * (radius / extent)
            if index > 0:
                dx, dy, dz = directions[index - 1]
                distance = 1.0 + radius + 0.35
                for n in component:
                    settled[n] = settled[n] + np.array(
                        [dx * distance, dy * distance, dz * distance])

    points = np.array([settled[node] for node in graph.nodes], dtype=float)

    # Centre it, then scale the widest axis to fill the box. Scaling all three
    # axes by the SAME factor matters: scaling them separately would stretch the
    # shape and quietly lie about how far apart things are.
    points -= points.mean(axis=0)
    widest = float(np.abs(points).max()) or 1.0
    points *= 0.92 / widest

    return {node: tuple(float(v) for v in points[index])
            for index, node in enumerate(graph.nodes)}


def align_to_previous(seat_id: str, placed: dict[str, tuple[float, float, float]]
                      ) -> dict[str, tuple[float, float, float]]:
    """
    Rotate a freshly-built galaxy to sit as close as possible to its own
    previous version, so a reader's map does not secretly become a new map
    (bible/part-03.md 3.2, the no-jumping rule).

    This is the classic orthogonal Procrustes fit: find the rotation that
    minimises the total squared distance between the shared nodes' old and new
    positions, and refuse any solution that MIRRORS the world, because a
    mirrored map wrecks spatial memory without looking wrong.
    """
    previous_path = GALAXIES / f"{seat_id}.json"
    if not previous_path.exists():
        return placed
    try:
        previous = json.loads(previous_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return placed

    old = {n["id"]: (n["x"], n["y"], n["z"]) for n in previous.get("nodes", [])}
    shared = [node for node in placed if node in old]
    if len(shared) < 4:
        return placed

    before = np.array([old[node] for node in shared], dtype=float)
    after = np.array([placed[node] for node in shared], dtype=float)
    before -= before.mean(axis=0)
    after -= after.mean(axis=0)

    u, _, vt = np.linalg.svd(after.T @ before)
    rotation = u @ vt
    if np.linalg.det(rotation) < 0:  # a mirror flip: forbid it
        u[:, -1] *= -1
        rotation = u @ vt

    everything = np.array([placed[node] for node in placed], dtype=float)
    centre = everything.mean(axis=0)
    turned = (everything - centre) @ rotation.T + centre
    return {node: tuple(float(v) for v in turned[index]) for index, node in enumerate(placed)}


def build_galaxy(seat: Seat) -> dict | None:
    """One SEAT's whole world, across every writer who held it."""
    editions = read_editions(seat)
    if not editions:
        return None

    graph, nodes = build_graph(editions)
    settle_concepts(nodes)
    placed = align_to_previous(seat.id, place(graph, nodes))

    for node_id, (x, y, z) in placed.items():
        nodes[node_id].update(x=x, y=y, z=z)

    edges = [
        {"from": a, "to": b, "weight": round(float(data.get("weight", 1.0)), 3),
         "why": data.get("why", "")}
        for a, b, data in graph.edges(data=True)
    ]

    stories = [n for n in nodes.values() if n["kind"] == "story"]
    concepts = [n for n in nodes.values() if n["kind"] == "concept"]
    return {
        "model_id": seat.current.id,
        "model_slug": seat.id,
        "seat": seat.id,
        "current_writer": seat.current.slug,
        "writers": [m.slug for m in seat.models],
        "short_name": seat.current.short_name,
        "company": seat.current.company,
        "built_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "layout_seed": RANDOM_SEED,
        "w_meaning": "raw news at -1, part of the record at 0, the encyclopedia at +0.7",
        "counts": {"stories": len(stories), "concepts": len(concepts), "links": len(edges)},
        "nodes": sorted(nodes.values(), key=lambda n: (n["kind"], n["slug"])),
        "edges": edges,
    }


def settle_concepts(nodes: dict[str, dict]) -> None:
    """
    Spread the encyclopedia along the last stretch of the fourth dimension.

    Every idea starts at the encyclopedia anchor, but they must not all sit at
    exactly the same depth: fifteen nodes in one infinitely thin shell is a
    wall, not a world, and a reader sliding the slab would hit all of them at
    once and nothing in between.

    So an idea explained by MORE stories sits deeper, towards the bedrock end.
    That is not decoration: an idea this editor keeps needing to explain has
    earned its place further from the weather. An idea mentioned once stays
    just inside the encyclopedia's edge.
    """
    concepts = [n for n in nodes.values() if n["kind"] == "concept"]
    if not concepts:
        return
    most = max(len(n.get("explained_in") or []) for n in concepts)
    for concept in concepts:
        times = len(concept.get("explained_in") or [])
        # From the encyclopedia anchor towards, but never reaching, +1.0, which
        # bible/part-03.md 3.5 reserves for the most time-tested ideas of the
        # whole field - and a magazine three days old has none of those yet.
        share = 0.0 if most <= 1 else (times - 1) / (most - 1)
        concept["w"] = round(W_ENCYCLOPEDIA + share * 0.22, 4)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Build each seat's own galaxy.")
    parser.add_argument("--seat", help="one seat id; the default is every seat")
    parser.add_argument("--model", help="a model id whose seat should be built")
    parser.add_argument("--actor", default="claude-opus-5")
    args = parser.parse_args(argv)

    if args.seat:
        chosen = [s for s in seats() if s.id == args.seat]
        if not chosen:
            parser.error(f"There is no seat {args.seat!r} in the roster.")
    elif args.model:
        chosen = [seat_of_model(args.model)]
    else:
        chosen = seats()
    GALAXIES.mkdir(parents=True, exist_ok=True)

    built: list[str] = []
    print(f"{'SEAT':<22}{'STORIES':>8}{'IDEAS':>7}{'LINKS':>7}   the shape of its world")
    for seat in chosen:
        galaxy = build_galaxy(seat)
        if galaxy is None:
            print(f"{seat.current.short_name:<22}{'-':>8}{'-':>7}{'-':>7}   nothing written yet")
            continue
        (GALAXIES / f"{seat.id}.json").write_text(
            json.dumps(galaxy, ensure_ascii=False, indent=1), encoding="utf-8"
        )
        counts = galaxy["counts"]
        density = counts["links"] / max(1, counts["stories"] + counts["concepts"])
        print(f"{seat.current.short_name:<22}{counts['stories']:>8}{counts['concepts']:>7}"
              f"{counts['links']:>7}   {density:.1f} links per node")
        built.append(seat.id)

    remove_stale_galaxies()
    write_index()
    copy_to_site()

    if built:
        try:
            with connect() as db:
                log_job(db, action_type="layout", actor=args.actor,
                        plain_words=(
                            f"Built one four-dimensional world for each of {len(built)} seats "
                            f"on the masthead. A seat is a continuing beat: when a model is "
                            f"replaced by a newer one, the new model continues the SAME world "
                            f"(the old stories keep their old byline, the new stories are "
                            f"added on top), instead of starting a fresh empty one. Each seat "
                            f"still has its own tags and links, so switching seat rearranges "
                            f"the sky. The fourth dimension is the distance from raw news to "
                            f"settled knowledge."),
                        outputs=built)
        except Exception as problem:  # noqa: BLE001
            print(f"(could not write to the ledger: {type(problem).__name__})")
    return 0


def remove_stale_galaxies() -> None:
    """
    Drop galaxy files that are no longer a seat (the old per-model files from
    before Decision 27). They are derived artifacts, regenerable from the
    database, so removing them is safe and keeps the site's switcher clean.
    """
    keep = {f"{seat.id}.json" for seat in seats()} | {"index.json"}
    for path in GALAXIES.glob("*.json"):
        if path.name not in keep:
            path.unlink()


def write_index() -> Path:
    """
    The list of seats that exist, so the switcher on the website builds itself.
    The current writer of each seat is shown; the seat id is what the URL uses,
    so a handoff never breaks a link.
    """
    from lib.llm import settings as grid_settings

    default_model = grid_settings().default_model
    default_seat = seat_of_model(default_model).id if default_model else ""
    editions = []
    for seat in seats():
        path = GALAXIES / f"{seat.id}.json"
        if not path.exists():
            continue
        galaxy = json.loads(path.read_text(encoding="utf-8"))
        editions.append({
            "model_id": seat.current.id,
            "model_slug": seat.id,
            "seat": seat.id,
            "current_writer": seat.current.slug,
            "short_name": seat.current.short_name,
            "company": seat.current.company,
            "counts": galaxy["counts"],
            "is_default": seat.id == default_seat,
            "built_at_utc": galaxy["built_at_utc"],
        })
    index = {
        "built_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "default_model_slug": next((e["model_slug"] for e in editions if e["is_default"]),
                                   editions[0]["model_slug"] if editions else ""),
        "editions": editions,
    }
    path = GALAXIES / "index.json"
    path.write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    return path


def copy_to_site() -> int:
    """
    Copy the galaxies, and the little pictures the hover cards show, to where
    the website can fetch them.

    content/galaxies is the TRUTH; site/data/galaxies is a build artifact that
    the browser reads (bible/part-01.md 1.9: files on disk are caches and
    exports, never truth). Copied whole rather than edited, so the two can
    never drift apart in some partial way.

    WHICH pictures exist comes from the database (the ImageJob records that
    store_knowledge.py put there); the picture FILES themselves are artifacts
    living beside the editions they illustrate. A model that has rendered no
    picture for a story simply has none copied - the hover card quietly drops
    the image box rather than showing a broken one.
    """
    import shutil

    destination = REPO_ROOT / "site" / "data" / "galaxies"
    destination.mkdir(parents=True, exist_ok=True)
    copied = 0
    for path in GALAXIES.glob("*.json"):
        shutil.copy2(path, destination / path.name)
        copied += 1
    keep = {f"{seat.id}.json" for seat in seats()} | {"index.json"}
    for path in destination.glob("*.json"):
        if path.name not in keep:
            path.unlink()

    seat_by_model = {m.slug: seat.id for seat in seats() for m in seat.models}

    thumbs_destination = REPO_ROOT / "site" / "data" / "thumbs"
    with connect() as db:
        with db.session() as session:
            rows = session.run(
                "MATCH (e:Edition)-[:RENDERED_IMAGE]->(:ImageJob) "
                "RETURN DISTINCT e.story_slug AS story, e.model_slug AS model"
            ).data()
    for row in rows:
        seat = seat_by_model.get(row["model"])
        if not seat:
            continue
        source = (REPO_ROOT / "content" / "stories" / row["story"]
                  / "editions" / row["model"] / "images" / "thumbnail.png")
        if not source.exists():
            continue
        seat_dir = thumbs_destination / seat
        seat_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, seat_dir / f"{row['story']}.png")
        copied += 1

    # The encyclopedia's own little pictures (2026-09-03, every node carries
    # an illustration). A concept can be written by one edition in several
    # stories; the hover card wants ONE thumb per idea, so the FIRST story's
    # take is the card's face (the idea's own page shows all the takes).
    idea_thumbs_destination = REPO_ROOT / "site" / "data" / "idea-thumbs"
    with connect() as db:
        with db.session() as session:
            rows = session.run(
                "MATCH (c:Concept)-[:RENDERED_IMAGE]->(:ImageJob) "
                "WHERE c.image_prompt IS NOT NULL "
                "RETURN c.edition_id AS edition, c.slug AS slug, "
                "       c.image_prompt AS prompt ORDER BY edition, slug"
            ).data()
    seen: set[tuple[str, str]] = set()
    for row in rows:
        edition = str(row["edition"])
        model = edition.split("--", 1)[1] if "--" in edition else ""
        seat = seat_by_model.get(model)
        slug = row["slug"]
        if not seat or (seat, slug) in seen:
            continue
        story = edition[len("edn-"):].split("--", 1)[0]
        source = (REPO_ROOT / "content" / "stories" / story
                  / "editions" / model / "images" / "concepts"
                  / f"{slug}.thumbnail.png")
        if not source.exists():
            continue
        seen.add((seat, slug))
        seat_dir = idea_thumbs_destination / seat
        seat_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, seat_dir / f"{slug}.png")
        copied += 1
    return copied


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
