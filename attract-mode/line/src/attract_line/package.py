"""The packer: a Level's Guide and Challenge become two closed packages.

Part 05, section 5.14. The Guide holds the pages and their pictures. The
Challenge holds the toy first, then the fixed questions. Both are SCORM 1.2,
and both open straight from the disk. Nothing calls an address outside the
package, except the beacon and the links in the Credits.
"""

from __future__ import annotations

import html
import pathlib
import re
import shutil
import socket
import shutil as _shutil
import subprocess
import sys
import time
import urllib.request

from . import level

AM = pathlib.Path(__file__).resolve().parents[3]
LEVELS = AM / "levels"
BIG = pathlib.Path.home() / "attract-mode-files"
PACKAGES = AM / "packages"
UPLOAD = BIG / "packages"
KITS = AM / "kits"


def source_folder(name: str, edition: str = "en") -> pathlib.Path:
    """English is the source at levels/NAME; another edition lives beside it
    under levels/NAME/editions/EDITION (D138)."""
    base = LEVELS / name
    if edition == "en":
        return base
    return base / "editions" / edition


def pack_root(name: str, edition: str = "en") -> pathlib.Path:
    if edition == "en":
        return PACKAGES / f"level-{name}"
    return PACKAGES / f"level-{name}-{edition}"


def upload_root(name: str, edition: str = "en") -> pathlib.Path:
    if edition == "en":
        return UPLOAD / f"level-{name}"
    return UPLOAD / f"level-{name}-{edition}"


def edition_suffix(edition: str) -> str:
    return "" if edition == "en" else "-" + edition


def edition_title(edition: str) -> str:
    if edition == "he":
        return " (Hebrew)"
    return "" if edition == "en" else " (" + edition + ")"

KIND_TAG = re.compile(r"\((.+)\)")
TITLES = {
    1: "The mirror twin 🪞: find the distance from the lamp to the spot. 📏",
    2: "The same distance, seen from the twin. 🪞🔁",
    3: "Unfold the bounce 🔁: the shortest path that touches the wall. 📐",
    4: "Where the bounce lands 🎯: the twin line decides the spot. 🪞",
    5: "The reach circle ⭕: stop one reach short of the coin. 🪙",
    6: "The touch point 🎯: one spot on the line sees the coin. ⭕",
    7: "The stamp 🔵: the square of the radius. 📐",
    8: "The corner 🔵: inside the stamp or outside? 😮",
    9: "The Boss 🏆: the shortest sweep of the soldier. 🧭",
    10: "The reach ⭕: the square the Boss uses. 🧮",
}
TITLES_HE = {
    1: "תאום המראה 🪞: מצאו את המרחק מהמנורה לנקודה. 📏",
    2: "אותו מרחק, במבט מהתאום. 🪞🔁",
    3: "פתחו את הקיפול 🔁: הדרך הקצרה שנוגעת בקיר. 📐",
    4: "איפה נוחתת הפגיעה 🎯: קו התאום קובע את הנקודה. 🪞",
    5: "מעגל הטווח ⭕: עצרו טווח אחד לפני המטבע. 🪙",
    6: "נקודת הנגיעה 🎯: נקודה אחת על הקו רואה את המטבע. ⭕",
    7: "החותמת 🔵: הריבוע של הרדיוס. 📐",
    8: "הקודקוד 🔵: בתוך החותמת או בחוץ? 😮",
    9: "הבוס 🏆: המעבר הקצר ביותר של החייל. 🧭",
    10: "הטווח ⭕: הריבוע שהבוס משתמש בו. 🧮",
}
BRA = re.compile(r"\{([a-z0-9-]+)\}")


def fill(text: str, numbers) -> str:
    def one(match):
        name = match.group(1)
        value = numbers.NUMBERS.get(name)
        if value is None:
            return match.group(0)
        if isinstance(value, float):
            return f"{value:g}"
        return str(value)

    return BRA.sub(one, text)


def says_of(picture: list[str]) -> str:
    for line in picture:
        if line.strip().startswith("says:"):
            return line.strip()[5:].strip()
    return ""


def page_tag(kind: str, edition: str = "en") -> str:
    match = KIND_TAG.search(kind)
    if match:
        inner = match.group(1).strip()
        if inner.startswith("checkpoint"):
            if edition == "he":
                return "נקודת ביקורת " + inner.split()[-1] + " מתוך 4 🎯"
            return "Checkpoint " + inner.split()[-1] + " of 4 🎯"
    upper = kind.upper()
    if edition == "he":
        if upper.startswith("QUESTION"):
            return "השאלה ❓"
        if upper.startswith("JOB"):
            return "העבודה 🛠️"
        if upper.startswith("MACHINE"):
            return "המכונה ⚙️"
        if upper.startswith("BOSS: PROBLEM") or upper.startswith("BOSS: STEP"):
            return "הבוס 🏆"
        if upper.startswith("CREDITS"):
            return "קרדיטים 📚"
        return kind.title()
    if upper.startswith("QUESTION"):
        return "The question ❓"
    if upper.startswith("JOB"):
        return "The job 🛠️"
    if upper.startswith("MACHINE"):
        return "The machine ⚙️"
    if upper.startswith("BOSS: PROBLEM") or upper.startswith("BOSS: STEP"):
        return "The Boss 🏆"
    if upper.startswith("CREDITS"):
        return "Credits 📚"
    return kind.title()


def picture_file(name: str, page: dict) -> str | None:
    kind = page["kind"].upper()
    if kind.startswith("NAME") or kind.startswith("CREDITS"):
        return None
    if page["picture"] and any(line.strip().startswith("kind: drawn")
                               for line in page["picture"]):
        return f"pictures/page-{page['number']:02d}.svg"
    if page["picture"] and any(line.strip().startswith("kind: still")
                               for line in page["picture"]):
        return f"pictures/page-{page['number']:02d}.jpg"
    return None


def guide_html(name: str, pages: list[dict], numbers, edition: str = "en") -> str:
    blocks = []
    for page in pages:
        text = fill("\n".join(page["body"]).strip(), numbers)
        tag = page_tag(page["kind"], edition)
        pic = picture_file(name, page)
        image = ""
        if pic:
            says = html.escape(says_of(page["picture"]), quote=True)
            image = (f'<figure><img src="{pic}" alt="{says}" '
                     f'title="{says}"></figure>')
        blocks.append(
            f'<section class="page" data-n="{page["number"]}">'
            f'<div class="tag">{html.escape(tag)}</div>'
            f'{image}<div class="words">{html.escape(text)}</div>'
            f'</section>'
        )
    if edition == "he":
        title = "איך מראה יודעת מה עומד מולה?"
        lang, direction = "he", ' dir="rtl"'
        guide_word, back, next_word = "מדריך 🎯", "הקודם", "הבא"
    else:
        title = "How does a mirror know what stands in front of it?"
        lang, direction = "en", ""
        guide_word, back, next_word = "Guide 🎯", "Back", "Next"
    return f"""<!doctype html>
<html lang="{lang}"{direction}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} -- Guide</title>
<link rel="stylesheet" href="look.css">
</head>
<body>
<header><span class="name">📖 {html.escape(title)}</span>
<span class="tag">{guide_word}</span><span id="where"></span></header>
<main id="pages">
{''.join(blocks)}
</main>
<nav><button id="back">{back}</button><span id="counter"></span>
<button id="next">{next_word}</button></nav>
<script src="player.js"></script>
</body>
</html>
"""


def guide_js() -> str:
    return """'use strict';
var pages = Array.prototype.slice.call(document.querySelectorAll('.page'));
var i = 0;
function api() {
  var w = window;
  while (w) {
    if (w.API) return w.API;
    if (w.parent === w) break;
    w = w.parent;
  }
  return null;
}
function remember(n) {
  try {
    var a = api();
    if (a) {
      a.LMSInitialize('');
      a.LMSSetValue('cmi.core.lesson_location', String(n));
      if (n === pages.length - 1) a.LMSSetValue('cmi.core.lesson_status', 'completed');
      a.LMSCommit('');
    } else {
      localStorage.setItem('am-guide-page', String(n));
    }
  } catch (e) {}
}
function show(n) {
  i = Math.max(0, Math.min(pages.length - 1, n));
  pages.forEach(function (p, k) { p.classList.toggle('on', k === i); });
  document.getElementById('counter').textContent = (i + 1) + ' / ' + pages.length;
  var tag = pages[i].querySelector('.tag');
  document.getElementById('where').textContent = tag ? tag.textContent : '';
  document.getElementById('back').disabled = i === 0;
  document.getElementById('next').disabled = i === pages.length - 1;
  remember(i);
}
document.getElementById('back').onclick = function () { show(i - 1); };
document.getElementById('next').onclick = function () { show(i + 1); };
try {
  var a = api(), start = 0;
  if (a) { a.LMSInitialize(''); start = parseInt(a.LMSGetValue('cmi.core.lesson_location'), 10) || 0; }
  else { start = parseInt(localStorage.getItem('am-guide-page'), 10) || 0; }
  show(start);
} catch (e) { show(0); }
"""


def look_css() -> str:
    return """html, body { margin: 0; padding: 0; background: #ffffff; color: #1b1f24;
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif; }
body { max-width: 720px; margin: 0 auto; padding: 8px 8px 76px; }
header { display: flex; gap: 8px; align-items: baseline; flex-wrap: wrap;
  border-bottom: 2px solid #1b1f24; padding: 6px 4px; }
.name { font-weight: 700; font-size: 18px; }
#where { font-size: 14px; color: #4b5563; }
.page { display: none; padding: 12px 4px; }
.page.on { display: block; }
.tag { font-size: 14px; color: #4b5563; margin-bottom: 6px; }
figure { margin: 0 0 10px 0; }
figure img { width: 100%; height: auto; border: 1px solid #c9d1d9;
  border-radius: 8px; background: #ffffff; }
.words { font-size: 18px; line-height: 1.45; white-space: pre-wrap; }
nav { position: fixed; left: 0; right: 0; bottom: 0; background: #ffffff;
  border-top: 2px solid #1b1f24; display: flex; gap: 8px; align-items: center;
  justify-content: space-between; padding: 8px; max-width: 720px; margin: 0 auto; }
nav button { font-size: 18px; min-height: 48px; min-width: 96px; padding: 8px 16px;
  border-radius: 8px; border: 2px solid #1b1f24; background: #ffffff; color: #1b1f24; }
nav button:disabled { opacity: 0.4; }
#counter { font-size: 16px; }
@media (min-width: 720px) {
  .page.on { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; align-items: start; }
  .page.on .tag { grid-column: 1 / -1; }
}
"""


def manifest(title: str, identifier: str, files: list[str] | None = None,
             launch: str = "index.html") -> str:
    if files is None:
        files = ["index.html", "player.js", "look.css"]
    file_lines = "\n".join(f'      <file href="{html.escape(f)}"/>' for f in files)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="{html.escape(identifier)}" version="1.2"
  xmlns="http://www.imsproject.org/xsd/imscp_rootv1p1p2"
  xmlns:adlcp="http://www.adlnet.org/xsd/adlcp_rootv1p2"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
  xsi:schemaLocation="http://www.imsproject.org/xsd/imscp_rootv1p1p2 imscp_rootv1p1p2.xsd
    http://www.adlnet.org/xsd/adlcp_rootv1p2 adlcp_rootv1p2.xsd">
  <metadata><schema>ADL SCORM</schema><schemaversion>1.2</schemaversion></metadata>
  <organizations default="am-org">
    <organization identifier="am-org">
      <title>{html.escape(title)}</title>
      <item identifier="am-item" identifierref="am-resource">
        <title>{html.escape(title)}</title>
      </item>
    </organization>
  </organizations>
  <resources>
    <resource identifier="am-resource" type="webcontent" adlcp:scormtype="sco" href="{html.escape(launch)}">
{file_lines}
    </resource>
  </resources>
</manifest>
"""


def build_guide(name: str, edition: str = "en") -> pathlib.Path:
    base = LEVELS / name
    folder = source_folder(name, edition)
    numbers = level.load_numbers(base)
    pages = level.parse_pages((folder / "guide.md").read_text(encoding="utf-8"))
    out = pack_root(name, edition) / "guide"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / "index.html").write_text(guide_html(name, pages, numbers, edition), encoding="utf-8")
    (out / "player.js").write_text(guide_js(), encoding="utf-8")
    (out / "look.css").write_text(look_css(), encoding="utf-8")
    pic_names = sorted(p.name for p in (base / "pictures").glob("*") if p.suffix.lower() in (".svg", ".jpg", ".png"))
    guide_files = ["index.html", "player.js", "look.css"] + ["pictures/" + n for n in pic_names]
    (out / "imsmanifest.xml").write_text(
        manifest("איך מראה יודעת מה עומד מולה? -- מדריך" if edition == "he" else "How does a mirror know what stands in front of it? -- Guide",
                 f"am-level-{name}{edition_suffix(edition)}-guide", guide_files), encoding="utf-8")
    pics = out / "pictures"
    pics.mkdir()
    src = base / "pictures"
    for pattern in ("*.svg", "*.jpg", "*.png"):
        for path in src.glob(pattern):
            shutil.copy2(path, pics / path.name)
    upload = upload_root(name, edition) / "guide"
    if upload.exists():
        shutil.rmtree(upload)
    shutil.copytree(out, upload)
    zip_base = out.parent / "guide"
    if zip_base.with_suffix(".zip").exists():
        zip_base.with_suffix(".zip").unlink()
    shutil.make_archive(str(zip_base), "zip", root_dir=str(out))
    shutil.copy2(zip_base.with_suffix(".zip"), upload.parent / "guide.zip")
    return out


def challenge_js(with_toy: bool = True, edition: str = "en") -> str:
    js = """'use strict';
var QUESTIONS = window.QUESTIONS || [];
var i = 0, state = [], submitted = false;
function fresh() {
  state = QUESTIONS.map(function () { return { chosen: null, solved: false }; });
  submitted = false;
  var note = document.getElementById('submitted');
  if (note) note.textContent = '';
}
function api() {
  var w = window;
  while (w) { if (w.API) return w.API; if (w.parent === w) break; w = w.parent; }
  return null;
}
function send(score) {
  try {
    var a = api();
    if (a) {
      a.LMSInitialize('');
      a.LMSSetValue('cmi.core.score.raw', String(Math.round(score * 100 / QUESTIONS.length)));
      a.LMSSetValue('cmi.core.lesson_status', 'completed');
      a.LMSCommit('');
    } else {
      localStorage.setItem('am-challenge-score', String(score));
    }
  } catch (e) {}
}
function show(id) {
  ['toy', 'question', 'end'].forEach(function (k) {
    document.getElementById(k).classList.toggle('on', k === id);
  });
}
function solved() {
  return state.filter(function (st) { return st.solved; }).length;
}
function render() {
  var q = QUESTIONS[i], st = state[i];
  document.getElementById('title').textContent = 'Step ' + (i + 1) + ' of ' + QUESTIONS.length + ' -- ' + q.title;
  document.getElementById('where').textContent = q.checkpoint + ' -- ' + q.idea;
  document.getElementById('ask').textContent = q.ask;
  var pic = document.getElementById('qpic');
  pic.innerHTML = '';
  if (q.picture) {
    var img = document.createElement('img');
    img.src = 'pictures/page-' + String(q.picture).padStart(2, '0') + '.svg';
    img.alt = q.picture_says || 'A picture for this question.';
    pic.appendChild(img);
  }
  var box = document.getElementById('answers');
  box.innerHTML = '';
  q.options.forEach(function (text, k) {
    var b = document.createElement('button');
    b.textContent = text;
    if (st.chosen === k) b.className = st.solved ? 'right' : 'wrong';
    b.onclick = function () { choose(k); };
    box.appendChild(b);
  });
  var fb = document.getElementById('feedback');
  if (st.solved) fb.textContent = q.why;
  else if (st.chosen !== null) fb.textContent = q.slips[st.chosen] || ('Not this one. Look at the picture. The idea is at ' + q.checkpoint + '.');
  else fb.textContent = '';
  document.getElementById('progress').textContent = solved() + ' of ' + QUESTIONS.length + ' solved';
  document.getElementById('back').disabled = i === 0;
  document.getElementById('next').textContent = i === QUESTIONS.length - 1 ? 'Go to the result 🎯' : 'Next ➡️';
}
function choose(k) {
  var q = QUESTIONS[i], st = state[i];
  if (st.solved) return;
  st.chosen = k;
  if (k === q.correct) st.solved = true;
  render();
}
function back() { if (i > 0) { i -= 1; render(); } }
function next() { if (i < QUESTIONS.length - 1) { i += 1; render(); } else { result(); } }
function startQuestions() { i = 0; fresh(); show('question'); render(); }
function result() {
  document.getElementById('result').textContent = 'You solved ' + solved() + ' of ' + QUESTIONS.length + '.';
  var list = document.getElementById('missed');
  list.innerHTML = '';
  QUESTIONS.forEach(function (q, k) {
    if (!state[k].solved) {
      var p = document.createElement('p');
      p.textContent = q.checkpoint + ' -- ' + q.idea + ': the Guide shows the way.';
      list.appendChild(p);
    }
  });
  document.getElementById('submit').hidden = false;
  document.getElementById('again').hidden = true;
  document.getElementById('reset').hidden = true;
  show('end');
}
function submit() {
  send(solved());
  document.getElementById('submitted').textContent = 'Saved. You solved ' + solved() + ' of ' + QUESTIONS.length + '. You can take it again.';
  document.getElementById('submit').hidden = true;
  document.getElementById('again').hidden = false;
  document.getElementById('reset').hidden = false;
}
function again() { i = 0; fresh(); show('question'); render(); }
function reset() { fresh(); i = 0; try { localStorage.removeItem('am-challenge-score'); } catch (e) {} document.getElementById('toybox').hidden = false; show('toy'); }
document.getElementById('start').onclick = function () { document.getElementById('toybox').hidden = true; startQuestions(); };
document.getElementById('back').onclick = back;
document.getElementById('next').onclick = next;
document.getElementById('submit').onclick = submit;
document.getElementById('again').onclick = again;
document.getElementById('reset').onclick = reset;
window.addEventListener('load', function () {
  document.getElementById('toyframe').src = 'toy.html';
  fresh();
  show('toy');
});
"""
    if not with_toy:
        js = js.replace("document.getElementById('start').onclick = function () { document.getElementById('toybox').hidden = true; startQuestions(); };\n", "")
        js = js.replace("window.addEventListener('load', function () {\n  document.getElementById('toyframe').src = 'toy.html';\n  fresh();\n  show('toy');\n});", "window.addEventListener('load', function () { fresh(); i = 0; show('question'); render(); });")
        js = js.replace("function reset() { fresh(); i = 0; try { localStorage.removeItem('am-challenge-score'); } catch (e) {} document.getElementById('toybox').hidden = false; show('toy'); }", "function reset() { fresh(); i = 0; try { localStorage.removeItem('am-challenge-score'); } catch (e) {} show('question'); render(); }")
    if edition == "he":
        pairs = [
            ("document.getElementById('title').textContent = 'Step ' + (i + 1) + ' of ' + QUESTIONS.length + ' -- ' + q.title;",
             "document.getElementById('title').textContent = 'שלב ' + (i + 1) + ' מתוך ' + QUESTIONS.length + ' -- ' + q.title;"),
            ("img.alt = q.picture_says || 'A picture for this question.';",
             "img.alt = q.picture_says || 'תמונה לשאלה הזו.';"),
            ("fb.textContent = q.slips[st.chosen] || ('Not this one. Look at the picture. The idea is at ' + q.checkpoint + '.');",
             "fb.textContent = q.slips[st.chosen] || ('לא זה עדיין. הסתכלו בתמונה. הרעיון נמצא ב' + q.checkpoint + '.');"),
            ("document.getElementById('progress').textContent = solved() + ' of ' + QUESTIONS.length + ' solved';",
             "document.getElementById('progress').textContent = solved() + ' מתוך ' + QUESTIONS.length + ' נפתרו';"),
            ("document.getElementById('next').textContent = i === QUESTIONS.length - 1 ? 'Go to the result 🎯' : 'Next ➡️';",
             "document.getElementById('next').textContent = i === QUESTIONS.length - 1 ? 'לתוצאה 🎯' : 'הבא ➡️';"),
            ("document.getElementById('result').textContent = 'You solved ' + solved() + ' of ' + QUESTIONS.length + '.';",
             "document.getElementById('result').textContent = 'פתרתם ' + solved() + ' מתוך ' + QUESTIONS.length + '.';"),
            ("p.textContent = q.checkpoint + ' -- ' + q.idea + ': the Guide shows the way.';",
             "p.textContent = q.checkpoint + ' -- ' + q.idea + ': המדריך מראה את הדרך.';"),
            ("document.getElementById('submitted').textContent = 'Saved. You solved ' + solved() + ' of ' + QUESTIONS.length + '. You can take it again.';",
             "document.getElementById('submitted').textContent = 'נשמר. פתרתם ' + solved() + ' מתוך ' + QUESTIONS.length + '. אפשר לנסות שוב.';"),
        ]
        for old, new in pairs:
            js = js.replace(old, new)
    return js


def challenge_html(name: str, questions: list[dict], with_toy: bool = True, edition: str = "en") -> str:
    import json

    if edition == "he":
        title = "איך מראה יודעת מה עומד מולה?"
        lang, direction = "he", ' dir="rtl"'
        tag = "אתגר 🎯"
        toy_intro = ("שחקו קודם עם המנורה והשלולית. 🪞✨ החליקו את הנקודה, ואז לחצו על המשימה הבאה ▶️. "
                     "במשימה השלישית, לחצו על הפעל את המכונה ▶️. 🤖 ואז התחילו את השאלות. אפשר לחזור ולנסות "
                     "שוב כמה פעמים שתרצו. 🙂💪")
        start_word = "התחילו את השאלות ▶️"
        back, next_word = "הקודם ⬅️", "הבא ➡️"
        end_title = "מה עברתם עכשיו 🏕️"
        end_text = ("הלכתם את מחנה הבסיס של בעיית IMO אמיתית. 🏕️ הטיפוס המלא ארוך יותר: הבעיה האמיתית מבקשת "
                    "את הדרך הקצרה ביותר לכל משולש, לא רק למספרים שניסינו. 🏔️ יום אחד, אחרי עוד אימון, אולי "
                    "תבחרו לטפס את כל ההר. 💪 בינתיים ראיתם את טביעות הרגל, וזה אמיתי. 👣🌟 יצאתם מאזור "
                    "הנוחות שלכם, וזה שווה משהו. 😊")
        submit_word = "שלחו ושמרו את הניקוד ✅"
        again_word = "נסו שוב 🔁"
        reset_word = "אפסו את הניקוד והתחילו מחדש 🔄"
    else:
        title = "How does a mirror know what stands in front of it?"
        lang, direction = "en", ""
        tag = "Challenge 🎯"
        toy_intro = ("Play with the lamp and the puddle first. 🪞✨ Slide the spot, then press Next task ▶️. "
                     "On Task 3, press Run the machine ▶️. 🤖 Then start the questions. You can go back and try "
                     "again as many times as you want. 🙂💪")
        start_word = "Start the questions ▶️"
        back, next_word = "Back ⬅️", "Next ➡️"
        end_title = "What you just walked 🏕️"
        end_text = ("You have walked the base camp of a real IMO problem. 🏕️ The full climb is longer: the real "
                    "problem asks for the least path for every triangle, not just the numbers we tried. 🏔️ One "
                    "day, after more training, you may choose to climb the whole mountain. 💪 For now you have "
                    "seen the footsteps, and that is real. 👣🌟 You got out of your comfort zone, and that is "
                    "worth something. 😊")
        submit_word = "Submit and save my score ✅"
        again_word = "Take the quiz again 🔁"
        reset_word = "Reset the score and start over 🔄"

    toy_html = (f'<section id="toy" class="page on">\n'
                f'<p class="words">{toy_intro}</p>\n'
                f'<div id="toybox"><iframe id="toyframe" title="The mirror-bounce toy"></iframe></div>\n'
                f'<button id="start">{start_word}</button>\n'
                f'</section>') if with_toy else '<section id="toy" class="page"></section>'
    return f"""<!doctype html>
<html lang="{lang}"{direction}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} -- Challenge</title>
<link rel="stylesheet" href="look.css">
</head>
<body>
<header><span class="name">{html.escape(title)}</span>
<span class="tag">{tag}</span></header>
<main>
{toy_html}
<section id="question" class="page">
<div class="tag" id="where"></div>
<h2 id="title"></h2>
<div id="qpic"></div>
<p id="ask" class="words"></p>
<div id="answers"></div>
<p id="feedback" class="feedback"></p>
<p id="progress" class="tag"></p>
<div class="nav"><button id="back">{back}</button><button id="next">{next_word}</button></div>
</section>
<section id="end" class="page">
<h2>{end_title}</h2>
<p class="words">{end_text}</p>
<p id="result" class="result"></p>
<div id="missed"></div>
<p id="submitted" class="feedback"></p>
<button id="submit">{submit_word}</button>
<div class="nav"><button id="again" hidden>{again_word}</button><button id="reset" hidden>{reset_word}</button></div>
</section>
</main>
<script>window.QUESTIONS = {json.dumps(questions)};</script>
<script src="player.js"></script>
</body>
</html>
"""


def challenge_look() -> str:
    return """html, body { margin: 0; padding: 0; background: #ffffff; color: #1b1f24;
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif; }
body { max-width: 720px; margin: 0 auto; padding: 8px 8px 24px; }
header { display: flex; gap: 8px; align-items: baseline; border-bottom: 2px solid #1b1f24;
  padding: 6px 4px; margin-bottom: 10px; flex-wrap: wrap; }
.name { font-weight: 700; font-size: 18px; }
.tag { font-size: 14px; color: #4b5563; }
.page { display: none; }
.page.on { display: block; }
h2 { font-size: 20px; line-height: 1.25; margin: 8px 0; }
#toyframe { width: 100%; height: 620px; border: 1px solid #c9d1d9; border-radius: 8px; }
#qpic img { width: 100%; border: 1px solid #c9d1d9; border-radius: 8px; margin: 6px 0; }
.words { font-size: 18px; line-height: 1.45; }
#answers button { display: block; width: 100%; font-size: 18px; min-height: 52px;
  margin: 8px 0; padding: 8px 14px; border-radius: 8px; border: 2px solid #1b1f24;
  background: #ffffff; color: #1b1f24; text-align: left; }
#answers button:disabled { opacity: 0.55; }
#answers button.right { background: #d1fae5; border-color: #065f46; }
#answers button.wrong { background: #fee2e2; border-color: #991b1b; }
button { font-size: 18px; min-height: 48px; padding: 8px 16px; border-radius: 8px;
  border: 2px solid #1b1f24; background: #ffffff; color: #1b1f24; }
.nav { display: flex; gap: 8px; flex-wrap: wrap; margin: 10px 0; }
.nav button { flex: 1 1 auto; }
.feedback { font-size: 18px; min-height: 1.4em; }
.result { font-size: 32px; font-weight: 700; }
"""


def read_questions(name: str, numbers, edition: str = "en") -> list[dict]:
    folder = source_folder(name, edition)
    text = (folder / "challenge.md").read_text(encoding="utf-8")
    blocks = re.split(r"^QUESTION\s+(\d+)\s+--\s+PICK\s*(?:\((.*?)\))?$", text, flags=re.M)
    out: list[dict] = []
    for k in range(1, len(blocks), 3):
        number = int(blocks[k])
        where = (blocks[k + 1] or "the Boss").strip()
        body = blocks[k + 2]
        ask = ""
        answers = ""
        after = ""
        why = ""
        picture = None
        picture_says = ""
        slips: dict[int, str] = {}
        for line in body.splitlines():
            line = line.strip()
            if line.startswith("ask:"):
                ask = line[4:].strip()
            elif line.startswith("answers:"):
                answers = line[8:].strip()
            elif line.startswith("after:"):
                after = line[6:].strip()
            elif line.startswith("why:"):
                why = line[4:].strip()
            elif line.startswith("picture:"):
                value = line[8:].strip()
                if value.startswith("page "):
                    picture = int(value.split()[-1])
            elif line.startswith("picture-says:"):
                picture_says = line[13:].strip()
            elif line.startswith("slip"):
                label, sentence = line.split(":", 1)
                slips[len(slips) + 1] = sentence.strip()
        row = numbers.ANSWERS.get(answers, {})
        if not row:
            continue
        right = row["right"]
        values = [right, row.get("slip"), row.get("slip2"), row.get("near")]
        values = [v for v in values if v is not None]
        values = sorted(set(values), key=lambda v: (isinstance(v, str), v))
        options = [str(v) for v in values]
        correct = options.index(str(right))
        slip_by_value = {row.get("slip"): slips.get(1, ""),
                         row.get("slip2"): slips.get(2, "")}
        slip_feedback = [slip_by_value.get(v, "") for v in values]
        idea = "The idea"
        checkpoint = "The checkpoint"
        if where.startswith("checkpoint"):
            n = where.split()[-1]
            if edition == "he":
                based = {"1": "תאום המראה", "2": "פתיחת הקיפול",
                         "3": "מעגל הטווח", "4": "כלל הקודקודים"}
                idea = based.get(n, "הרעיון")
                checkpoint = "נקודת ביקורת " + n
            else:
                based = {"1": "Mirror twin", "2": "Unfold the bounce",
                         "3": "Reach circle", "4": "Corner rule"}
                idea = based.get(n, "The idea")
                checkpoint = "Checkpoint " + n
        else:
            if edition == "he":
                idea = "הבוס"
                checkpoint = "הבוס"
            else:
                idea = "The Boss"
                checkpoint = "The Boss"
        out.append({
            "ask": fill(ask, numbers),
            "options": options,
            "correct": correct,
            "after": after,
            "why": fill(why, numbers),
            "picture": picture,
            "picture_says": picture_says,
            "slips": [fill(s, numbers) for s in slip_feedback],
            "title": (TITLES_HE if edition == "he" else TITLES).get(
                number, "הרעיון" if edition == "he" else "The idea"),
            "idea": idea,
            "checkpoint": checkpoint,
        })
    return out


def build_challenge(name: str, edition: str = "en") -> pathlib.Path:
    base = LEVELS / name
    numbers = level.load_numbers(base)
    questions = read_questions(name, numbers, edition)
    out = pack_root(name, edition) / "challenge"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / "index.html").write_text(challenge_html(name, questions, True, edition), encoding="utf-8")
    (out / "player.js").write_text(challenge_js(True, edition), encoding="utf-8")
    (out / "look.css").write_text(challenge_look(), encoding="utf-8")
    (out / "imsmanifest.xml").write_text(
        manifest("איך מראה יודעת מה עומד מולה? -- אתגר" if edition == "he" else "How does a mirror know what stands in front of it? -- Challenge",
                 f"am-level-{name}{edition_suffix(edition)}-challenge"), encoding="utf-8")
    shutil.copy2(KITS / "toys" / "mirror-bounce" / "toy.html", out / "toy.html")
    pics = out / "pictures"
    pics.mkdir()
    src = base / "pictures"
    for pattern in ("*.svg", "*.jpg", "*.png"):
        for path in src.glob(pattern):
            shutil.copy2(path, pics / path.name)
    upload = upload_root(name, edition) / "challenge"
    if upload.exists():
        shutil.rmtree(upload)
    shutil.copytree(out, upload)
    zip_base = out.parent / "challenge"
    if zip_base.with_suffix(".zip").exists():
        zip_base.with_suffix(".zip").unlink()
    shutil.make_archive(str(zip_base), "zip", root_dir=str(out))
    shutil.copy2(zip_base.with_suffix(".zip"), upload.parent / "challenge.zip")
    return out



def build_toy(name: str, edition: str = "en") -> pathlib.Path:
    folder = source_folder(name, edition)
    out = pack_root(name, edition) / "toy"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    toy_source = KITS / "toys" / "mirror-bounce" / "toy.html"
    if edition != "en":
        toy_source = folder / "toy.html"
        if not toy_source.is_file():
            raise FileNotFoundError(
                f"levels/{name}/editions/{edition}/toy.html: the toy's words are missing for this edition."
            )
    shutil.copy2(toy_source, out / "toy.html")
    (out / "imsmanifest.xml").write_text(
        manifest("הצעצוע -- איך מראה יודעת מה עומד מולה?" if edition == "he" else "The toy -- How does a mirror know what stands in front of it?",
                 f"am-level-{name}{edition_suffix(edition)}-toy", ["toy.html"], "toy.html"), encoding="utf-8")
    upload = upload_root(name, edition) / "toy"
    if upload.exists():
        shutil.rmtree(upload)
    shutil.copytree(out, upload)
    zip_base = out.parent / "toy"
    if zip_base.with_suffix(".zip").exists():
        zip_base.with_suffix(".zip").unlink()
    shutil.make_archive(str(zip_base), "zip", root_dir=str(out))
    shutil.copy2(zip_base.with_suffix(".zip"), upload.parent / "toy.zip")
    return out


def build_quiz(name: str, edition: str = "en") -> pathlib.Path:
    base = LEVELS / name
    numbers = level.load_numbers(base)
    questions = read_questions(name, numbers, edition)
    out = pack_root(name, edition) / "quiz"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / "index.html").write_text(challenge_html(name, questions, with_toy=False, edition=edition), encoding="utf-8")
    (out / "player.js").write_text(challenge_js(with_toy=False, edition=edition), encoding="utf-8")
    (out / "look.css").write_text(challenge_look(), encoding="utf-8")
    pics = out / "pictures"
    pics.mkdir()
    src = base / "pictures"
    for pattern in ("*.svg", "*.jpg", "*.png"):
        for path in src.glob(pattern):
            shutil.copy2(path, pics / path.name)
    pic_names = sorted(p.name for p in pics.glob("*"))
    files = ["index.html", "player.js", "look.css"] + ["pictures/" + n for n in pic_names]
    (out / "imsmanifest.xml").write_text(
        manifest("האתגר -- איך מראה יודעת מה עומד מולה?" if edition == "he" else "The Challenge -- How does a mirror know what stands in front of it?",
                 f"am-level-{name}{edition_suffix(edition)}-quiz", files), encoding="utf-8")
    upload = upload_root(name, edition) / "quiz"
    if upload.exists():
        shutil.rmtree(upload)
    shutil.copytree(out, upload)
    zip_base = out.parent / "quiz"
    if zip_base.with_suffix(".zip").exists():
        zip_base.with_suffix(".zip").unlink()
    shutil.make_archive(str(zip_base), "zip", root_dir=str(out))
    shutil.copy2(zip_base.with_suffix(".zip"), upload.parent / "quiz.zip")
    return out


def preview_html(name: str) -> str:
    title = "How does a mirror know what stands in front of it?"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Attract Mode</title>
<style>
html, body {{ margin: 0; padding: 0; background: #ffffff; color: #1b1f24;
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif; }}
body {{ max-width: 760px; margin: 0 auto; padding: 10px 10px 40px; }}
h1 {{ font-size: 24px; line-height: 1.25; margin: 10px 0; }}
.video {{ width: 100%; aspect-ratio: 16 / 9; border: 0; border-radius: 8px; }}
.tag {{ font-size: 14px; color: #4b5563; }}
p {{ font-size: 18px; line-height: 1.45; }}
a.button {{ display: block; font-size: 20px; font-weight: 700; min-height: 56px;
  margin: 12px 0; padding: 14px 18px; border-radius: 10px; border: 3px solid #1b1f24;
  background: #ffffff; color: #1b1f24; text-align: center; text-decoration: none;
  box-shadow: 0 5px 0 #1b1f24; }}
a.button.main {{ background: #f2c14e; color: #1b1f24; }}
a.button:active {{ transform: translateY(3px); box-shadow: 0 2px 0 #1b1f24; }}
</style>
</head>
<body>
<div class="tag">Attract Mode -- a Level 🎮✨</div>
<h1>{html.escape(title)}</h1>
<iframe class="video" src="https://www.youtube.com/embed/aW7qt7-wqG8" title="Nir's full beginning broadcast of Silent Hill 2" allowfullscreen></iframe>
<p>Silent Hill 2 (2024), Bloober Team, Konami. 🎮 Nir's full beginning broadcast is the door. 🚪 No exact scene is reached or shown. 🙂</p>
<h2>The Guide 📖</h2>
<p>Pages of text with pictures. 📖 The idea, the plain numbers, the four checkpoints, and the Boss: a real problem from IMO 1973. 🧮✨</p>
<a class="button main" href="guide/index.html">&#9654; Open the Guide 📖</a>
<h2>The toy and the Challenge 🎮🧩</h2>
<p>The toy is the job of the moment, first by hand, then done by the machine. 🎮 The Challenge is the scored questions. 📝 In Moodle both sit in Insert Coin. 🪙</p>
<a class="button" href="quiz/index.html">&#9654; Open the Challenge 🎯</a>
<a class="button" href="toy/index.html">&#9654; Open the toy 🎮</a>
<h2>Where this path goes 🏕️🏔️</h2>
<p>You have walked the base camp of a real IMO problem. 🏕️ The full climb is longer: the real problem asks for the least path for every triangle, not just the numbers we tried. 🏔️ One day, after more training, you may choose to climb the whole mountain. 💪 For now you have seen the footsteps, and that is real. 👣🌟</p>
<p class="tag">Narration: Nir Strulovitz's own voice, made with a voice model. 🎙️ The three Stage 2 plans are credited in the design note; the Level is Nir's. 📚</p>
</body>
</html>
"""


def build_preview(name: str, edition: str = "en") -> pathlib.Path:
    out = pack_root(name, edition)
    out.mkdir(parents=True, exist_ok=True)
    path = out / "preview.html"
    if edition != "en":
        source = source_folder(name, edition) / "preview.html"
        if not source.is_file():
            raise FileNotFoundError(
                f"levels/{name}/editions/{edition}/preview.html: the Level page's words are missing for this edition."
            )
        shutil.copy2(source, path)
        return path
    path.write_text(preview_html(name), encoding="utf-8")
    return path


def open_preview(name: str, edition: str = "en") -> int:
    """Open the Level page over local http, not file://, so the YouTube player
    is allowed to answer (the file:// origin gives error 153)."""
    import webbrowser

    path = build_preview(name, edition)
    port_file = pathlib.Path("/tmp/opencode/am-level-port")
    port = None
    if port_file.is_file():
        try:
            port = int(port_file.read_text().strip())
            urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=1)
        except Exception:
            port = None
    if port is None:
        s = socket.socket()
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
        s.close()
        log = pathlib.Path("/tmp/opencode/am-level-http.log").open("a", encoding="utf-8")
        subprocess.Popen(
            [sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1",
             "--directory", str(PACKAGES)],
            stdout=log, stderr=log, start_new_session=True,
        )
        port_file.parent.mkdir(parents=True, exist_ok=True)
        port_file.write_text(str(port))
        time.sleep(0.5)
    label = pack_root(name, edition).name
    url = f"http://127.0.0.1:{port}/{label}/preview.html"
    webbrowser.open(url)
    print(f"{label}: opened {url}")
    print("The page is served from this PC only; the game video is the full broadcast.")
    return 0


def command(argv: list[str]) -> int:
    if len(argv) < 2 or argv[0] not in ("pack", "open"):
        print("am level pack NAME [en|he] | open NAME [en|he]")
        return 2
    name = argv[1]
    edition = argv[2] if len(argv) > 2 else "en"
    if edition not in ("en", "he"):
        print(f"am level: unknown edition '{edition}' -- use en or he.")
        return 2
    label = pack_root(name, edition).name
    if argv[0] == "open":
        return open_preview(name, edition)
    try:
        guide = build_guide(name, edition)
        toy = build_toy(name, edition)
        quiz = build_quiz(name, edition)
        preview = build_preview(name, edition)
    except Exception as exc:
        print(f"{label}: the pack stopped: {exc}")
        return 1
    print(f"{label}: the Guide is in {guide}")
    print(f"{label}: the toy is in {toy}")
    print(f"{label}: the Challenge (quiz) is in {quiz}")
    print(f"{label}: the Level page is {preview}")
    return 0
