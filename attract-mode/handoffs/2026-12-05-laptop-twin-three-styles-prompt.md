ATTRACT MODE — LAPTOP TWIN PROMPT — THE THREE STYLES
date: 2026-12-05
from: DeepSeek V4.1 Flash 1017 (desktop-linux, Linux Mint 22)
to:   the next agent on the laptop (laptop-linux, Debian 13), also DeepSeek V4.1 Flash 1017
repository: github.com/strulovitz/strulovitz-website, branch master
folder: attract-mode/

READ FIRST, IN THIS ORDER
1. AGENTS.md (local only, never commit it).
2. This prompt, in full.
3. attract-mode/handoffs/2026-12-03-desktop-to-laptop-handover-hebrew-and-four-doors.md
   (the big hand-over; it is the law for Moodle's data).
4. attract-mode/STATE.md and attract-mode/DECISIONS.md (D90 to D125).
5. attract-mode/pages/front-template.html, about-template.html, generate.py,
   page-urls.json and generated/*.html.
6. attract-mode/line/moodle/build-three-styles.php.

THE ONE-LINE SITUATION
The desktop serves www.strulovitz.org in Moodle. The three styles are live: the
site home is Anime by default, the switcher buttons are visible on the front page
and on every about page (twice each), and the six hidden Pages are the
Impressionist / Heroes / Anime front and about pages. The 75 JPGs, the two
templates, the generator and build-three-styles.php are in Git. The Moodle side
(the six Pages, the site home label, the category/course images and
allowstealth) lives in the Moodle database and filedir, which the existing
"Websites OFF / Websites ON" hand-over already carries. Your job: make the laptop
an exact twin, so Nir can switch computers at any moment and the visitor sees
the same site.

THE TWIN RULE
- ONE tunnel at a time. Stop the desktop with "Websites OFF" before starting the
  laptop with "Websites ON". Never run both.
- The Moodle database + filedir + lang + secret travel with the OFF/ON hand-over.
  That is how the six Pages keep the SAME cmids (37 to 42) and the SAME URLs on
  both computers.
- Caddy and the plain files under attract-mode/public/ travel by Git.
- The static pictures are at
  attract-mode/public/images/pages/{impressionist,heroes,anime}/ and Caddy serves
  them at https://www.strulovitz.org/am/images/pages/<style>/...
- The PNG originals are in attract-mode/art/originals/<style>/ and are not served.
- Never commit AGENTS.md, the Moodle database dump, filedir, the tunnel token,
  passwords, keys, customers, recordings or the voice sample.

EXACT STEPS

STEP 0 — PULL AND CHECK CLEAN
  cd /home/nir/strulovitz-website
  git pull
  git status --porcelain -- attract-mode
The output must be empty. If not, stop and tell Nir exactly what is modified.
Do not stage the unrelated AI Panorama files.

STEP 1 — CHECK THE LAPTOP'S MOODLE, PHP, MARIADB, CADDY AND TUNNEL
  php -v
  php -r 'define("CLI_SCRIPT", true); require("/var/www/moodle/config.php"); echo $CFG->wwwroot, " | ", $CFG->dataroot, " | ", $CFG->dbname, "\n";'
  test -f /var/www/moodle/public/mod/page/lib.php && echo "page module OK"
  caddy version
  cloudflared --version
  test -f ~/.config/site-hosting/tunnel-token && stat -c '%a' ~/.config/site-hosting/tunnel-token
  systemctl --user status site-caddy.service site-tunnel.service site-nosleep.service
  df -h /
Expected: wwwroot https://www.strulovitz.org, dataroot /var/moodledata, dbname
moodle, the page module present, the tunnel token present with mode 600, and at
least 60 GB free on /. If PHP, MariaDB or Moodle are missing, stop and tell Nir;
the laptop is not ready for the hand-over. Do not install anything without his
word.
The laptop machine file (attract-mode/machines/laptop.md) is from 2026-11-28 and
is stale about PHP and MariaDB; trust the live commands above, not that file.

STEP 2 — THE HAND-OVER (this is what makes the twins exact)
On the DESKTOP: double-click "Websites OFF". Wait for "Back soon". It stops the
tunnel and timers, exports the database, copies the data parts (filedir, lang,
secret), counts, and frees the baton last.
On the LAPTOP: double-click "Websites ON". It pulls new work, reads the baton,
loads the export if it is free from the desktop and the fingerprint matches,
copies the data parts in, runs Moodle's upgrade check and clears caches, checks
the counts, takes "Back soon" away, starts the timers and the tunnel, and writes
the baton serving.
If ON refuses, read its one plain sentence and do exactly what it says. Never
weaken the check and never load a file whose fingerprint does not match.
This is the step that gives the laptop the same six Pages (cmids 37 to 42), the
same site home label, the same category/course images and allowstealth=1.
If Nir is not at the desktop to press "Websites OFF", stop after Step 1 and tell
him; do NOT start the tunnel while the desktop is serving.

STEP 3 — SYNC THE THREE STYLES IN MOODLE
After the hand-over, on the laptop:
  php /home/nir/strulovitz-website/attract-mode/line/moodle/build-three-styles.php
It is idempotent. It will:
- find the six Pages by name and update their content from the Git templates;
- write attract-mode/pages/page-urls.json with the laptop's six Page URLs;
- update the site home label with the default style's front page;
- set the 12 category and course images from the default style folder;
- set allowstealth=1.
If the database came from the desktop, the cmids stay 37 to 42 and
page-urls.json is identical to the desktop's. If the six Pages were missing
(older database), the script creates them with NEW cmids; then tell Nir plainly
that the laptop's page IDs differ and the two computers are not yet identical
until the next OFF/ON hand-over. Do not hide this.
If the script prints "picture Pxx not found", the Git pull is incomplete; run
git pull again and stop if it still fails.

STEP 4 — CADDY AND THE STATIC PICTURES
- Confirm the import line exists:
  grep -n "attract-mode.caddy" /home/nir/strulovitz-website/hosting/Caddyfile
  Expected: import ../attract-mode/hosting/attract-mode.caddy
- Confirm the /am/ handler exists in attract-mode/hosting/attract-mode.caddy:
  handle_path /am/* { root * {$HOME}/strulovitz-website/attract-mode/public; file_server }
- Validate and reload Caddy only if it is running; never restart it, and never
  touch Apache on port 80 (it is not ours):
  caddy validate --config /home/nir/strulovitz-website/hosting/Caddyfile --adapter caddyfile
  caddy reload --config /home/nir/strulovitz-website/hosting/Caddyfile --adapter caddyfile
- Check the 75 JPGs are present:
  for s in impressionist heroes anime; do echo -n "$s: "; ls /home/nir/strulovitz-website/attract-mode/public/images/pages/$s/*.jpg | wc -l; done
  Expected: 25 each.
- Check a few images on the laptop:
  curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8084/am/images/pages/anime/P01-whole-website-hero-front-page-anime.jpg
  Expected: 200.

STEP 5 — MOODLE VERIFICATION
  php /home/nir/strulovitz-website/attract-mode/line/moodle/verify-after-handover.php
Every check must pass. It changes nothing. It checks the site names, the Hebrew
settings, the four categories, the eight courses, the meta enrolment, the SCORM
packages, the six Kali URLs and the site home label.

STEP 6 — VERIFY THE THREE STYLES AS A GUEST (no login, no cookies)
Read the six URLs from attract-mode/pages/page-urls.json.
- Home:
  curl -sL http://127.0.0.1:8084/ > /tmp/home.html
  grep -c "אותו אתר, שלושה סגנונות ציור" /tmp/home.html        -> 2
  grep -c "am/images/pages/anime/" /tmp/home.html              -> 18
  grep -c "אודות — אימפרסיוניזם\|אודות — גיבורי-על\|אודות — אנימה" /tmp/home.html -> 0
  grep -c 'tel:+972544752626' /tmp/home.html                   -> 1
  grep -c 'id="tutoring"' /tmp/home.html                       -> 1
- Each of the six Pages: 200, the switcher text twice, the right style colours
  and picture folder:
  curl -sL -A "Mozilla/5.0" "http://127.0.0.1:8084/mod/page/view.php?id=<id>" > /tmp/page.html
  grep -c "אותו אתר, שלושה סגנונות ציור" /tmp/page.html        -> 2
  Impressionist pages: #24507a and /impressionist/.
  Heroes pages: #a3151c and /heroes/.
  Anime pages: #2e6b4a and /anime/.
  The switcher must NOT be inside an HTML comment:
  grep -c '<!-- <div class="text-center rounded-3 border p-3' /tmp/page.html -> 0
  If it is 1, the template still has <!-- SWITCHER_HERE -->; change both
  templates to plain SWITCHER_HERE, run the generator and build-three-styles.php,
  and check again.
- The front pages' "📖 לסיפור המלא" must link to the about page of the same style.
- The about pages' "🏠 חזרה לעמוד הראשי" must link to the front page of the same
  style; the default style's front page is the site root.
- The six Pages must be "available but not shown on course page":
  php -r 'define("CLI_SCRIPT",true); require("/var/www/moodle/config.php"); global $DB; foreach ($DB->get_records("page", ["course"=>SITEID]) as $p) { $cm=$DB->get_record("course_modules",["module"=>$DB->get_field("modules","id",["name"=>"page"]),"instance"=>$p->id]); echo $p->name," cmid=",$cm->id," visible=",$cm->visible," oncourse=",$cm->visibleoncoursepage,"\n"; }'
  Expected: six rows, visible=1, oncourse=0.
- allowstealth:
  php -r 'define("CLI_SCRIPT",true); require("/var/www/moodle/config.php"); echo get_config("core","allowstealth"),"\n";'
  Expected: 1.

STEP 7 — SWITCH THE LIVE SITE TO THE LAPTOP AND TEST OVER THE REAL INTERNET
- The desktop must be OFF (Websites OFF).
- The laptop must be ON (Websites ON). Wait for the tunnel.
- From a private browser window, with no login:
  https://www.strulovitz.org/ -> Anime default, the three buttons visible below
  the hero and again at the bottom.
  Click Impressionist, Heroes and Anime; open the about page from each style;
  click the buttons there. Do it on the computer and on the phone.
  Expected: all six pages open without a login screen; the six Pages are not
  listed on the front page; the category and course cards show the default style
  pictures; the call button and the private-tutoring jump work.
- curl checks:
  curl -sL https://www.strulovitz.org/ | grep -c "אותו אתר, שלושה סגנונות ציור" -> 2
  curl -sL https://www.strulovitz.org/ | grep -c "am/images/pages/anime/"       -> 18
  curl -sL https://www.strulovitz.org/ | grep -c "אודות —"                     -> 0
  For each of the six Page URLs: 200 and the switcher.
  For a few images: 200.

STEP 8 — REPORT AND DOCUMENT
- Report to Nir, one screen, in plain words: the hand-over counts, the six Page
  URLs, the default style, what passed and what still waits.
- Update attract-mode/STATE.md with one dated line.
- Commit and push only the repo files you changed. Never commit AGENTS.md, the
  database, filedir, tokens or passwords.
- If the laptop's page IDs differ from 37 to 42, say it plainly: the content is
  identical, but the URLs differ until the next OFF/ON hand-over. Do not pretend
  the computers are twins.

WHAT TRAVELS WHERE
| Thing | How it travels |
| Moodle code 5.3.1 | already on both; do not reinstall |
| Moodle database (six Pages, label, allowstealth) | Websites OFF/ON hand-over |
| Moodle filedir (category/course pictures, SCORM) | Websites OFF/ON hand-over |
| lang/he and secret | Websites OFF/ON hand-over |
| Caddyfile and attract-mode.caddy | Git |
| 75 JPGs and 75 PNG originals | Git |
| templates, generator, page-urls.json, generated HTML, build-three-styles.php | Git |
| tunnel token | private, ~/.config/site-hosting/tunnel-token, never Git |

DO NOT
- Do not run two tunnels at once.
- Do not hack Moodle's PHP; use the script and Moodle's own settings.
- Do not add a second payment, a second paid course, a fifth category or a theme.
- Do not turn language autodetection or the language menu back on.
- Do not broaden the Caddy old-site redirect to *.html; it must stay root-only.
- Do not commit AGENTS.md, the database, filedir, the tunnel token, passwords,
  keys, customers, recordings or the voice sample.
- Do not touch Apache on port 80; it is not ours.
- Do not touch the unrelated AI Panorama files at the top of the repository.
- Do not hide a failure; report the exact sentence.

THE ONE SENTENCE FOR NIR
The desktop is the master; the laptop becomes its twin by the existing Websites
OFF/ON hand-over (database + filedir + lang + secret) plus git pull (Caddy + the
75 JPGs + the templates and generator); run build-three-styles.php once on the
laptop to sync the six Pages, the site home and the category/course pictures; the
default style is Anime; the six Pages are hidden; the switcher buttons are
visible on the front page and on every about page, twice each.
