#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path

DEFAULT_STYLE = "anime"

PICTURES_ROOT = "https://www.strulovitz.org/am/images/pages"
SILVER_TONGUE_HERO = "https://www.strulovitz.org/am/images/silver-tongue/hero.png"
ROOT_URL = "https://www.strulovitz.org/"

STYLES = {
    "impressionist": {"heading": "#24507a", "soft": "#f6f1e4", "label": "אימפרסיוניזם", "emoji": "🎨"},
    "heroes": {"heading": "#a3151c", "soft": "#eef1f8", "label": "גיבורי-על", "emoji": "🦸"},
    "anime": {"heading": "#2e6b4a", "soft": "#eef7ee", "label": "אנימה", "emoji": "🌸"},
}

SWITCHER = '''<div class="text-center rounded-3 border p-3 mx-auto mb-4" style="max-width:48rem;background-color:#f6f1e4">
<p class="fs-5 fw-bold mb-2">🖼️ אותו אתר, שלושה סגנונות ציור. באיזה סגנון תרצו לראות אותו?</p>
<p class="mb-0">
<a class="btn CLASS_IMPRESSIONIST m-1" href="URL_IMPRESSIONIST">🎨 אימפרסיוניזם</a>
<a class="btn CLASS_HEROES m-1" href="URL_HEROES">🦸 גיבורי-על</a>
<a class="btn CLASS_ANIME m-1" href="URL_ANIME">🌸 אנימה</a>
</p>
</div>'''

HERE = Path(__file__).resolve().parent
PICTURES = HERE.parent / "public" / "images" / "pages"


def picture_map(style):
    result = {}
    for path in sorted((PICTURES / style).glob("P*.jpg")):
        match = re.match(r"^(P\d{2})-.*-" + re.escape(style) + r"\.jpg$", path.name)
        if not match:
            raise SystemExit(f"unexpected picture name: {path.name}")
        result[match.group(1)] = path.name
    if len(result) != 25:
        raise SystemExit(f"{style}: expected 25 pictures, found {len(result)}")
    return result


def front_url(style, urls):
    if style == DEFAULT_STYLE:
        return ROOT_URL
    return urls[style]["front"]


def render(template, style, urls, kind):
    html = template.replace("SWITCHER_HERE", SWITCHER)

    pictures = picture_map(style)

    def picture(match):
        number = match.group(1)
        if number not in pictures:
            raise SystemExit(f"{style}: no picture for {number}")
        return f"{PICTURES_ROOT}/{style}/{pictures[number]}"

    html = re.sub(r"PICTURES/(P\d{2})\.jpg", picture, html)

    html = html.replace("#24507a", STYLES[style]["heading"])
    html = html.replace("#f6f1e4", STYLES[style]["soft"])

    for other in STYLES:
        css = "btn-primary" if other == style else "btn-outline-primary"
        html = html.replace(f"CLASS_{other.upper()}", css)

    for other in STYLES:
        target = front_url(other, urls) if kind == "front" else urls[other]["about"]
        html = html.replace(f"URL_{other.upper()}", target)

    html = html.replace("ABOUT_URL", urls[style]["about"])
    html = html.replace("FRONT_URL", front_url(style, urls))
    html = html.replace("SILVER_TONGUE_HERO", SILVER_TONGUE_HERO)
    html = html.replace("SILVER_TONGUE_URL", urls["silver_tongue"]["comics"])
    return html


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--urls", default=str(HERE / "page-urls.json"))
    args = parser.parse_args()

    urls = json.loads(Path(args.urls).read_text(encoding="utf-8"))
    for style in STYLES:
        if style not in urls or "front" not in urls[style] or "about" not in urls[style]:
            raise SystemExit(f"missing urls for {style}")
    if "silver_tongue" not in urls or "comics" not in urls["silver_tongue"]:
        raise SystemExit("missing urls for silver_tongue")

    front_template = (HERE / "front-template.html").read_text(encoding="utf-8")
    about_template = (HERE / "about-template.html").read_text(encoding="utf-8")

    out = HERE / "generated"
    out.mkdir(exist_ok=True)

    for style in STYLES:
        front = render(front_template, style, urls, "front")
        about = render(about_template, style, urls, "about")
        (out / f"front-{style}.html").write_text(front, encoding="utf-8")
        (out / f"about-{style}.html").write_text(about, encoding="utf-8")
        print(f"{style}: front {len(front)} chars, about {len(about)} chars")

    manifest = {
        "default_style": DEFAULT_STYLE,
        "styles": STYLES,
        "urls": urls,
        "pictures_root": PICTURES_ROOT,
    }
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"default style: {DEFAULT_STYLE}")


if __name__ == "__main__":
    main()
