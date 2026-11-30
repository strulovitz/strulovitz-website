#!/usr/bin/env python3
"""
FETCH THE THREE HEADLINE CHARTS FROM ARTIFICIAL ANALYSIS
========================================================

WHAT THIS DOES, IN ONE SENTENCE
Opens https://artificialanalysis.ai/models in a real (invisible) Chrome, finds
the three headline charts at the top of the page - "Intelligence", "Time per
Task" and "Cost per Task" - keeps ONLY the models that appear in ALL THREE,
and writes their exact numbers and their exact bar colours into
ai-4d-graphs/site/data/latest.json, which the 4-D graph page draws.

WHY NO AI MODEL IS NEEDED (Nir's choice, 2026-11-30)
The page carries, hidden inside itself, the full data record of every model:
the exact numbers behind each bar, the company colour, and many more
measurements (price, context window, speed...). Reading that is plain,
exact bookkeeping: five seconds, zero cost, and it can never "misread" a bar.
An AI model reading a screenshot would be slower and less exact.

WHERE EACH THING COMES FROM
  WHICH models  -> the model names written under the three headline charts
                   (what a visitor actually sees, nothing else)
  COLOURS       -> the fill colour of each model's bar in those charts
                   (so if they recolour a company tomorrow, we follow)
  NUMBERS       -> the data record the page itself uses to draw the bars

THE SELF-CHECK THAT PROVES WE READ THE RIGHT NUMBERS
The Intelligence chart is sorted best-first, the two others cheapest/fastest
first. If the numbers we read do not put the bars in exactly the order the
site drew them, something on their side changed, and the script STOPS with a
plain message instead of publishing wrong numbers.

IF IT STOPS
Nothing is published and the old graph stays online, untouched. The message
says what was missing. The usual reason is that the site was redesigned; then
this one file needs updating (the 4-D page itself does not).

Run:  python3 fetch_artificial_analysis.py        (needs google-chrome)
"""

import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

SOURCE_URL = "https://artificialanalysis.ai/models"
SOURCE_NAME = "Artificial Analysis"
HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(HERE, "..", "site", "data", "latest.json")

# The three headline charts, in the order they stand on the page, and how each
# one is sorted on the site (used by the self-check above).
CHARTS = [
    ("Intelligence", "intelligence", "descending"),
    ("Time per Task", "time_per_task", "ascending"),
    ("Cost per Task", "cost_per_task", "ascending"),
]

# Every measurement we take, where it lives in the site's data record, and how
# to draw it. "better" says which end is good: the 4-D page always puts the
# good end to the right / up / near / bigger, whatever the measurement.
METRICS = {
    "intelligence": {
        "label": "Intelligence", "unit": "index points", "scale": "linear", "better": "higher",
        "path": ["intelligenceIndex"], "format": "0.0",
        "short": "smarter",
        "about": "Artificial Analysis Intelligence Index: one score blended from their set of hard tests.",
    },
    "time_per_task": {
        "label": "Time per task", "unit": "minutes", "scale": "log", "better": "lower",
        "path": ["intelligenceIndexTimePerTask"], "divide": 60, "format": "0.0 min",
        "short": "faster",
        "about": "How many minutes the model needs, on average, to finish one of the Intelligence Index tasks.",
    },
    "cost_per_task": {
        "label": "Cost per task", "unit": "US dollars", "scale": "log", "better": "lower",
        "path": ["intelligenceIndexCostPerTask", "cost", "total"], "format": "$0.00",
        "short": "cheaper",
        "about": "What one Intelligence Index task really costs, including all the thinking tokens the model burns.",
    },
    "price_per_million": {
        "label": "Price per million tokens", "unit": "US dollars", "scale": "log", "better": "lower",
        "path": ["price1mBlended0To3To1"], "format": "$0.00",
        "short": "cheaper per token",
        "about": "The list price for one million tokens (3 parts input to 1 part output, the site's standard blend).",
    },
    "context_window": {
        "label": "Context window", "unit": "tokens", "scale": "log", "better": "higher",
        "path": ["contextWindowTokens"], "format": "tokens",
        "short": "bigger memory",
        "about": "How much text the model can hold in mind at once.",
    },
    "output_speed": {
        "label": "Output speed", "unit": "tokens per second", "scale": "log", "better": "higher",
        "path": ["headline", "outputSpeed"], "format": "0 tok/s",
        "short": "types faster",
        "about": "How many tokens per second the model writes once it has started.",
    },
    "first_answer_seconds": {
        "label": "Time to first answer token", "unit": "seconds", "scale": "log", "better": "lower",
        "path": ["headline", "timeToFirstAnswerToken"], "format": "0.0 s",
        "short": "answers sooner",
        "about": "Seconds from sending a question to the first word of the actual answer (after any thinking).",
    },
    "tokens_per_task": {
        "label": "Tokens used per task", "unit": "tokens", "scale": "log", "better": "lower",
        "path": ["intelligenceIndexOutputTokensPerTask", "output"], "format": "tokens",
        "short": "fewer words burned",
        "about": "How many tokens (thinking plus answer) the model writes for one Intelligence Index task.",
    },
    "hallucination_rate": {
        "label": "Hallucination rate", "unit": "percent", "scale": "linear", "better": "lower",
        "path": ["omniscienceHallucinationRate"], "multiply": 100, "format": "0%",
        "short": "invents less",
        "about": "AA-Omniscience: when the model does not know an answer, how often it makes one up instead of saying so.",
    },
    "release_date": {
        "label": "Release date", "unit": "date", "scale": "date", "better": "higher",
        "path": ["releaseDate"], "format": "date",
        "short": "newer",
        "about": "The day the model was released.",
    },
}

# The pages the visitor flips through, in order. Page 1 is the three headline
# charts combined (a 3-D graph); every next page adds ONE fourth measurement.
# To add a page: add a line here with a key from METRICS. Nothing else changes.
PAGES = [
    {"w": None,
     "title": "The three charts, combined",
     "look_for": "Up, right and toward you is the dream corner, the green box. Balls far from it are where you pay for what you get, in money or in waiting."},
    {"w": "price_per_million",
     "title": "+ Price per million tokens",
     "look_for": "A ball far OUT (cheap tokens) but sitting LEFT (costly per task) burns so many tokens that each task ends up expensive."},
    {"w": "tokens_per_task",
     "title": "+ Tokens used per task",
     "look_for": "Balls deep INSIDE are wordy thinkers. Compare with the cost axis: wordiness is the hidden reason some 'cheap' models are not cheap."},
    {"w": "hallucination_rate",
     "title": "+ Hallucination rate",
     "look_for": "Smart is not the same as honest. Look for HIGH balls that sit deep INSIDE: clever models that still invent answers they do not know."},
    {"w": "output_speed",
     "title": "+ Output speed",
     "look_for": "Typing speed is not task speed. A ball far OUT but far BACK types fast yet thinks long before it is done."},
    {"w": "first_answer_seconds",
     "title": "+ Time to first answer",
     "look_for": "For chatting, the wait before the first word matters most. Balls far OUT start answering quickly."},
    {"w": "context_window",
     "title": "+ Context window",
     "look_for": "Balls far OUT can read longer documents in one go. Many top models now tie here, so they sit at the same depth: that tie is the finding."},
    {"w": "release_date",
     "title": "+ Release date",
     "look_for": "Balls far OUT are the newest. See whether newer really means smarter, cheaper or faster - often it is only one of the three."},
]


def say(step, total, text, started):
    """Live progress, printed for Nir to watch (his standing rule)."""
    elapsed = time.time() - started
    print(f"[{step}/{total}] {round(100 * step / total):3d}%  {text}   (running {elapsed:4.0f} s)", flush=True)


def stop(message):
    print("\n" + "!" * 70, flush=True)
    print("STOPPED - nothing was published, the old graph stays online.", flush=True)
    print(message, flush=True)
    print("!" * 70, flush=True)
    sys.exit(1)


def find_chrome():
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        path = shutil.which(name)
        if path:
            return path
    stop("No Chrome or Chromium was found on this computer. It is needed to open the page.")


def render_page(chrome):
    """Let a real invisible Chrome open the page and hand back the finished page."""
    profile = tempfile.mkdtemp(prefix="aa-chrome-")
    try:
        command = [
            chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
            f"--user-data-dir={profile}", "--window-size=1400,2200",
            "--virtual-time-budget=25000", "--dump-dom", SOURCE_URL,
        ]
        result = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True,
                                text=True, timeout=180)
        return result.stdout
    except subprocess.TimeoutExpired:
        return ""
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def read_records(page):
    """The site's own data records, keyed by the model's web-address name (slug)."""
    chunks = re.findall(r'self\.__next_f\.push\(\[1,"((?:[^"\\]|\\.)*)"\]\)', page)
    text = "".join(json.loads('"' + c + '"') for c in chunks)
    decoder = json.JSONDecoder()
    records = {}

    def walk(node):
        if isinstance(node, dict):
            if "intelligenceIndex" in node and "slug" in node and "name" in node:
                records.setdefault(node["slug"], node)
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    for match in re.finditer(r'\{"id":"', text):
        try:
            obj, _ = decoder.raw_decode(text, match.start())
        except ValueError:
            continue
        walk(obj)
    return records


def read_headline_charts(page):
    """The first three charts on the page: their bars' colours and their names."""
    # Each chart is one drawing surface; the names under it live inside it too.
    pieces = page.split('class="recharts-surface"')[1:]
    if len(pieces) < 3:
        stop(f"Expected at least 3 charts on the page, found {len(pieces)}.")
    # Check the three chart titles stand in the expected order before the charts.
    cursor = 0
    for title, _, _ in CHARTS:
        found = page.find(f">{title}<", cursor)
        if found < 0:
            stop(f'Could not find the chart titled "{title}" at the top of the page.')
        cursor = found
    charts = []
    for (title, key, order), piece in zip(CHARTS, pieces[:3]):
        bars = re.findall(r'<path[^>]*class="recharts-rectangle"[^>]*>', piece)
        fills = []
        for bar in bars:
            fill = re.search(r'fill="([^"]+)"', bar)
            fills.append(fill.group(1) if fill else "")
        labels = re.findall(r'<title>([^<]+)</title>.*?href="/models/([^"/?#]+)"', piece, re.S)
        if not labels or len(labels) != len(fills):
            stop(f'The "{title}" chart has {len(fills)} bars but {len(labels)} names; the page layout changed.')
        charts.append({"title": title, "key": key, "order": order,
                       "entries": [{"name": n, "slug": s, "fill": f} for (n, s), f in zip(labels, fills)]})
    return charts


def colour_of(fill, record):
    """A bar is either a plain colour or a pattern made from one colour."""
    plain = re.fullmatch(r"#([0-9a-fA-F]{6})", fill or "")
    if plain:
        return "#" + plain.group(1).lower(), None
    patterned = re.search(r"url\(#texture-([a-z]+)-([0-9a-fA-F]{6})\)", fill or "")
    if patterned:
        return "#" + patterned.group(2).lower(), patterned.group(1)
    creator = (record.get("creator") or {}).get("color") or "#888888"
    return creator.lower(), None


def dig(record, path):
    node = record
    for part in path:
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def value_of(record, metric):
    raw = dig(record, metric["path"])
    if raw is None:
        return None
    if metric["scale"] == "date":
        try:
            datetime.date.fromisoformat(str(raw)[:10])
        except ValueError:
            return None
        return str(raw)[:10]
    try:
        number = float(raw)
    except (TypeError, ValueError):
        return None
    number /= metric.get("divide", 1)
    number *= metric.get("multiply", 1)
    if metric["scale"] == "log" and number <= 0:
        return None
    return number


def main():
    started = time.time()
    total = 6
    print("=" * 70, flush=True)
    print("AI MODELS IN 4-D  -  reading artificialanalysis.ai/models", flush=True)
    print("started", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), flush=True)
    print("=" * 70, flush=True)

    say(1, total, "Opening the page in an invisible Chrome (about 30 seconds)...", started)
    chrome = find_chrome()
    page = ""
    for attempt in range(1, 4):
        page = render_page(chrome)
        if page.count('class="recharts-surface"') >= 3:
            break
        print(f"      the charts had not appeared yet (try {attempt} of 3), trying again...", flush=True)
        time.sleep(5)
    if page.count('class="recharts-surface"') < 3:
        stop("The page opened but its charts never appeared (3 tries). Is the internet working?")

    say(2, total, "Reading the three headline charts (names and colours)...", started)
    charts = read_headline_charts(page)
    for chart in charts:
        print(f"      {chart['title']}: {len(chart['entries'])} models", flush=True)

    say(3, total, "Reading the exact numbers behind the bars...", started)
    records = read_records(page)
    if not records:
        stop("The page no longer carries its data records in the expected place.")
    print(f"      data records found for {len(records)} models", flush=True)

    say(4, total, "Self-check: do our numbers put the bars in the site's own order?", started)
    for chart in charts:
        metric = METRICS[chart["key"]]
        values = []
        for entry in chart["entries"]:
            record = records.get(entry["slug"])
            value = value_of(record, metric) if record else None
            if value is None:
                stop(f'"{entry["name"]}" is in the {chart["title"]} chart but its number was not found.')
            values.append(value)
        pairs = zip(values, values[1:])
        ok = all(a >= b - 1e-9 for a, b in pairs) if chart["order"] == "descending" \
            else all(a <= b + 1e-9 for a, b in zip(values, values[1:]))
        if not ok:
            stop(f'Our numbers do not match the order of the {chart["title"]} chart, so the site changed '
                 f'what its numbers mean. Nothing is published until this file is updated.')
        print(f"      {chart['title']}: order matches exactly", flush=True)

    say(5, total, "Keeping only the models present in ALL THREE charts...", started)
    in_each = [set(e["slug"] for e in c["entries"]) for c in charts]
    keep = in_each[0] & in_each[1] & in_each[2]
    first_seen = {}
    for chart in charts:
        for entry in chart["entries"]:
            first_seen.setdefault(entry["slug"], entry)
    excluded = []
    for slug, entry in first_seen.items():
        if slug not in keep:
            missing = [c["title"] for c, s in zip(charts, in_each) if slug not in s]
            excluded.append({"name": entry["name"], "missing_from": missing})
    models = []
    for entry in charts[0]["entries"]:          # Intelligence order: best first
        if entry["slug"] not in keep:
            continue
        record = records[entry["slug"]]
        colour, pattern = colour_of(entry["fill"], record)
        values = {key: value_of(record, metric) for key, metric in METRICS.items()}
        models.append({
            "slug": entry["slug"],
            "name": entry["name"],
            "creator": (record.get("creator") or {}).get("name", ""),
            "colour": colour,
            "pattern": pattern,
            "url": f"https://artificialanalysis.ai/models/{entry['slug']}",
            "open_weights": bool(record.get("isOpenWeights")),
            "values": values,
        })
    if len(models) < 3:
        stop(f"Only {len(models)} models are in all three charts; a graph needs at least 3.")
    print(f"      {len(models)} models are in all three charts:", flush=True)
    for m in models:
        print(f"        {m['colour']}  {m['name']}", flush=True)
    for e in excluded:
        print(f"      left out: {e['name']} (not in: {', '.join(e['missing_from'])})", flush=True)

    say(6, total, "Writing the data file for the 4-D page...", started)
    version = re.search(r"Intelligence Index (v\d+(?:\.\d+)*)", page)
    now = datetime.datetime.now(datetime.timezone.utc)
    metrics_out = {k: {x: v for x, v in m.items() if x not in ("path", "divide", "multiply")}
                   for k, m in METRICS.items()}
    data = {
        "schema_version": 1,
        "source_name": SOURCE_NAME,
        "source_url": SOURCE_URL,
        "intelligence_index_version": version.group(1) if version else None,
        "fetched_at_utc": now.isoformat(timespec="seconds"),
        "as_of_date": now.date().isoformat(),
        "base_axes": {"x": "cost_per_task", "y": "intelligence", "z": "time_per_task"},
        "metrics": metrics_out,
        "pages": PAGES,
        "models": models,
        "excluded": excluded,
    }
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    temporary = OUTPUT + ".tmp"
    with open(temporary, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=1, ensure_ascii=False)
        handle.write("\n")
    os.replace(temporary, OUTPUT)       # all at once: never a half-written file
    print(f"      wrote {os.path.relpath(OUTPUT, os.path.join(HERE, '..'))}", flush=True)
    print("=" * 70, flush=True)
    print(f"DONE in {time.time() - started:.0f} seconds: {len(models)} models, {len(PAGES)} pages.", flush=True)


if __name__ == "__main__":
    main()
