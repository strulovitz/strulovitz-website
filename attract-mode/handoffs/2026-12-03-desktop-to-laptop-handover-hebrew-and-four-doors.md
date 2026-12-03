ATTRACT MODE -- DESKTOP TO LAPTOP HAND-OFF
2026-12-03, desktop-linux (Mint 22), Moodle 5.3.1
from: DeepSeek V4.1 Flash 1017 (WORKHORSE, desktop-linux)
to:   the next agent on the laptop
repository: github.com/strulovitz/strulovitz-website, branch master
folder: attract-mode/

READ FIRST, IN THIS ORDER
1. AGENTS.md (this file has the standing rules and memory).
2. This hand-off, in full.
3. STATE.md (website and project state) and DECISIONS.md, especially D90 to D124.
4. Part 08, sections 8.4, 8.6 and 8.8; Part 09, section 9.5; Part 01, section 1.4.
5. The full detailed state file: AI-PANORAMA-STATE-2026-09-03.md is NOT ours; this
   hand-off and STATE.md in attract-mode/ are ours. Do not touch the AI Panorama
   files at the top of the repository.

THE ONE-LINE STATUS
The desktop serves www.strulovitz.org in Moodle. The site is Hebrew RTL for guests:
the browser title is the short name סטרולוביץ; the top header carries the long name
סטרולוביץ - קסם ה AI; the UI menus and buttons are Hebrew. There are FOUR categories
with ONE free and ONE paid course each; one payment in Insert Coin unlocks all four
paid courses through meta enrolment. The course text, the category names and the
course names are still English; the Hebrew text is the next piece-by-piece job,
starting with the school category. The course pictures are placeholders. The five
Kali Linux tutorials are six live URL pages in the free Loot & Booty course.

WHAT WAS MADE ON 2026-12-03 (all committed and pushed)
- D90/D93: the game video is the full beginning broadcast of Silent Hill 2 (2024),
  embedded and clickable, never a screenshot; no exact scene is reached.
- D91: the golden Level's game is Silent Hill 2 (2024), Bloober Team, Konami.
- D97: the base-camp/Annapurna/Everest vision, in Nir's words: the ordinary
  teenager who has difficulty in STEM walks the base camp of a real IMO problem;
  the hard climb continues from there; one day, after more training, he may choose
  it; "the devil is not so black as he is painted"; it is fair, because Nir got out
  of his comfort zone for the teenagers too.
- D98: the quiz goes Back and Next; a wrong answer is never locked; the teenager can
  try all four answers until correct; a right answer says why with the idea and the
  numbers; a wrong answer says gently what happened and hints, never the answer;
  Submit saves the score; Take the quiz again and Reset the start over; the highest
  score counts in Moodle; every question has a picture, a "Step N of 10" title and
  a cheer; the end says the base camp is real and the mountain is there.
- D99: a "like: page N" picture carries the WHOLE earlier picture, not only the
  shapes that page added; the frame holds all points of the scene; no accidental
  crop. The drawer code is fixed.
- D100/D105: every link to the Guide or the Challenge is a real button with a
  border and a shadow; the front page's static text and pictures sit above the
  course list in a Text and media area inside the site home topic section
  (numsections=1); the default Boost theme does not show the site home summary;
  the label is the visible thing.
- D92: everything we make goes to Git and is pushed (packages, pictures, films,
  scripts, texts); only private data (Moodle's data, passwords, keys, customers,
  recordings, the voice sample) and other people's works stay in the big-files
  folder; a file too big for ordinary Git goes into a GitHub release.
- D96: a stupid rule or a stupid model answer is reported to Nir, never followed.
- D102: the first Level is live in Moodle. Free Play has the full beginning
  broadcast (URL activity, embedded, named by game and problem with its year,
  with 2-3 marketing sentences) and the Guide (SCORM). Insert Coin has TWO separate
  SCORM links: the toy and the Challenge (the quiz). The old combined Challenge
  and the open no-login Guide link were removed.
- D103/D104: the toy and the Challenge are separate SCORM packages; the toy is not
  the first page of the Challenge. The video link is named by game + problem + year,
  never "watch the video". The toy page is its own package; the Challenge is the
  quiz alone.
- D106/D107: FOUR categories, each with ONE free and ONE paid course, free above
  paid, in age order:
    school:   Free Play 🎮 (free) and Insert Coin 🪙 (paid)
    military: Loot & Booty 🏴‍☠️ (free) and Pieces of Eight 💰 (paid)
    career:   Open Bench 🛠️ (free) and Simulation Vault 🕹️ (paid)
    startup:  The 2024 Snapshot 🗞️ (free) and Frontiers of Today 🚀 (paid)
  The category names carry their emojis: 🎒 For School — Sciences through Gaming
  (short school), 🪖 For Military — Cyber through Puzzles (short military),
  💼 For Career — Technology through Art (short career), 💡 For Life — Startup
  through Inventions (short startup).
  ONE payment in Insert Coin (5 US dollars, once, the price of one coffee, yours
  for ever) unlocks ALL FOUR paid courses through meta enrolment from Insert Coin.
  The free courses are open to guests; the paid courses are closed until paid.
  Every category and every course has its own picture and a short 2-3 sentence
  marketing description with emojis.
- D109: the career pair is OPEN BENCH (free) and SIMULATION VAULT (paid). The open
  course is Open Bench; the closed vault is Simulation Vault.
- D110: the category and course emojis and the free-above-paid age order. The true
  treasure chest 🪎 does NOT display correctly; D120 corrects Pieces of Eight to
  the Money Bag 💰.
- D111: the home page carries the EIGHT courses as a flat ordered list, after the
  four doors: Free Play, Insert Coin, Loot & Booty, Pieces of Eight, Open Bench,
  Simulation Vault, The 2024 Snapshot, Frontiers of Today. Simulation Vault is the
  6th course. My courses is a different page and Moodle sorts it by last access;
  the home page is the one that carries the order. Global course sortorder is 2 to
  9, with the site course at 1.
- D112/D117/D118: the Hebrew language pack is INSTALLED; the site default is
  Hebrew; the guest account and the site home course are Hebrew; the admin account
  and every course page are Hebrew; language autodetection is OFF and the language
  menu is OFF; the live site answers dir="rtl" lang="he"; the UI menus and buttons
  are Hebrew; no theme change. The course text, the category names and the course
  names are still English until converted piece by piece, starting with school.
- D113: the old-site redirect is ROOT-ONLY. It catches only root-level HTML pages,
  not Moodle's pluginfile.php, mod/scorm, course, theme or any other internal path.
  The Caddy matcher is the equivalent of ^/[^/]+[.]html$. The SCORM player no longer
  gets a 404 from pre.
- D114/D119: Loot & Booty (the military free course) holds the SIX Kali Linux
  tutorials, parts 1, 1.5, 2, 3, 4 and 5, each one URL activity with its own page,
  embedded (display=1), in the section "Kali Linux tutorials 🏴‍☠️💻". The links are:
    part 1   https://www.youtube.com/watch?v=vyCl6KT0kLU
    part 1.5 https://www.youtube.com/watch?v=TWUnHmyr4oo
    part 2   https://www.youtube.com/watch?v=f8GOqrgazSA
    part 3   https://www.youtube.com/watch?v=OsRILmbRDSs
    part 4   https://www.youtube.com/watch?v=rZXF2Wj8r6s
    part 5   https://www.youtube.com/watch?v=Vwo4RsI8W24
  The paid Pieces of Eight holds the deeper puzzles and the scored Challenges. The
  early "five" is corrected to six; nothing is deleted.
- D115: the category pictures, the course pictures and the front page text/pictures
  are PLACEHOLDERS. Nir will give the real graphics later. The names and
  descriptions are final; the pictures are not.
- D116: the toy machine button is visible from Task 1, disabled and saying "Run the
  machine (Task 3) ▶"; on Task 3 it is enabled and says "Run the machine ▶"; the
  task line says "Task N of 3" and tells the reader to press Next task. The toy
  never hides the machine button. The machine runs for the whole sign, one twin
  after another.
- D120: Pieces of Eight uses the Money Bag 💰, not the treasure chest 🪎.
- D121/D122/D123/D124: the SHORT website name is סטרולוביץ and stays in the
  navbar; the LONG website name is סטרולוביץ - קסם ה AI and shows in the home page
  H1 and in the top header/navbar brand. The BROWSER TITLE is the SHORT name like
  before: "ראשי | סטרולוביץ" on the front page and "קורס: ... | סטרולוביץ" on a
  course page. No pipe and no English-in-Hebrew mix in the browser title. No PHP
  is hacked: sitenameintitle=fullname for the H1, and the top header text is in
  Additional HTML CSS on the navbar brand. The English source stays in Git; the
  Hebrew is the local edition.

WHAT THE NORMAL HAND-OVER DOES AND DOES NOT HANDLE
The two icons (Websites OFF / Websites ON) are the hand-over. They DO carry:
- Moodle's whole database export: the config table (site fullname, shortname, lang,
  autolang, langmenu, sitenameintitle, additionalhtmlhead), course categories,
  courses (fullname, shortname, category, sortorder, lang), users (admin and guest
  lang), URL activities, SCORM activities, labels, the four categories, the meta
  enrolment instances, the six Kali URL pages, the front page label.
- The data folder parts named by Part 09, 9.6: filedir (the stored category and
  course pictures, the SCORM packages and extracted content), lang (the Hebrew
  language pack), secret. The helper is copy_data_parts() in
  attract-mode/line/src/attract_line/serve.py; it copies exactly filedir, lang and
  secret.
- The counts are compared after the load.
So the Hebrew pack and the four doors and the SCORM packages travel with the
hand-over. Syncthing alone is NOT enough for Moodle's live data: Syncthing only
carries the big-files folder and the hand-over folder; it never touches Moodle's
live folders. Use the icons, not Syncthing, for Moodle's data.

The hand-over does NOT carry:
- Caddy and the old-site redirect rule. Those live in Git and in the laptop's own
  Caddy. After git pull, validate and reload the laptop's Caddy. Never restart it.
- The plain files under attract-mode/public/ (the /am/ images, etc.); they are in
  Git and the laptop pulls them.
- The content text in Hebrew. It is still English; converting it is a separate
  piece-by-piece job. Do not do it in one sweep.
- The real graphics. The pictures are placeholders; Nir will give them.
- The voice sample, Moodle passwords, PayPal keys, customers, recordings: private,
  never Git. The hand-over carries Moodle's data; keep it private.
- The Python line's environment: both PCs build it from the same lock file in Git.

EXACT LAPTOP STEPS, IN THIS ORDER
1. Pull the repository:
   cd /home/nir/strulovitz-website
   git pull
   git status --porcelain -- attract-mode
   The working tree must be clean for attract-mode. Do not stage AI Panorama files.
2. Check the laptop's Moodle code pin matches the desktop's. Both are Moodle 5.3.1
   (Build 20261112). If the laptop's Moodle version differs, stop and tell Nir;
   the baton will refuse a different Moodle version anyway.
3. Check the laptop's Caddy old-site redirect is the ROOT-ONLY one:
   cd /home/nir/strulovitz-website
   grep -n '@oldfiles' hosting/attract-mode.caddy
   It must be the equivalent of:
     @oldfiles path_regexp oldfiles "^/[^/]+[.]html$"
   If it is a broad "*.html" matcher, pull the repository first; the fix is in Git.
   Then validate and reload the laptop's Caddy (reload, never restart):
     caddy validate --config hosting/Caddyfile --adapter caddyfile
     caddy reload --config hosting/Caddyfile --adapter caddyfile
   If the laptop is not serving Caddy now, the next ON will start it; the reload
   can wait until Caddy is running. Never start the tunnel by hand.
4. Run the pre-flight checks on the laptop:
   cd /home/nir/strulovitz-website/attract-mode/line
   uv run am doctor
   uv run am serve status
   uv run am today
   If less than 60 GB is free, stop and tell Nir.
5. Do the hand-over, with Nir at both screens:
   On the DESKTOP: double-click Websites OFF. It shows Back soon, stops the tunnel
   and the timers, exports the database, copies the data parts (filedir, lang,
   secret), counts, and writes the baton free LAST.
   On the LAPTOP: double-click Websites ON. It pulls new work, reads the baton,
   loads the export if it is free from the desktop and the fingerprint matches,
   copies the data parts in, runs Moodle's upgrade check and clears caches, checks
   the counts, takes Back soon away, starts the timers, starts the tunnel, and
   writes the baton serving.
   If ON refuses, read the one plain sentence and do exactly what it says. Never
   weaken the check and never load a file whose fingerprint does not match.
6. Run the Moodle-side verification on the laptop:
   php /home/nir/strulovitz-website/attract-mode/line/moodle/verify-after-handover.php
   It changes nothing. Every failure is one plain sentence. All checks must pass.
   It checks: site fullname is סטרולוביץ - קסם ה AI; shortname is סטרולוביץ; site
   lang he; autolang 0; langmenu 0; guest lang he; site home course lang he; the
   Hebrew pack is installed and /var/moodledata/lang/he exists; sitenameintitle is
   shortname; the top header CSS carries the long name; the four categories exist
   and are visible with their emojis; the eight courses exist with the right full
   names, Hebrew language, right category, right sortorder (2..9), free guest on
   and paid guest off; the three paid courses are meta-enrolled from Insert Coin;
   the Guide, the toy and the quiz are separate SCORM packages; the old combined
   Challenge is gone; the six Kali URLs and the Kali section label exist; Free Play
   has the video and the Guide; the site home label carries the eight-course list;
   the open no-login Guide link is gone.
   If any check fails, stop and tell Nir the exact sentence. Do not "fix" it by
   deleting a card, weakening a check or hacking PHP.
7. Verify the live site as a guest, with an English browser, in a private window:
   curl -sL -H 'Accept-Language: en-US,en;q=0.9' https://www.strulovitz.org/ \
     | grep -o '<html[^>]*>\|<title>[^<]*</title>'
   Expected:
     <html dir="rtl" lang="he" ...>
     <title>ראשי | סטרולוביץ</title>
   And the top header/navbar shows the long name סטרולוביץ - קסם ה AI.
   If the UI is English, check in this order: autolang 0, langmenu 0, guest user
   lang he, site home course lang he, site lang he, /var/moodledata/lang/he exists.
   Then run Moodle's own cache clear:
     php /var/www/moodle/public/admin/cli/purge_caches.php
   Reload a NEW private window. Never hack Moodle's PHP.
8. Test one SCORM player as a guest or as Nir:
   https://www.strulovitz.org/course/view.php?id=2 (Free Play, the Guide)
   https://www.strulovitz.org/mod/url/view.php?id=28 (Kali part 1)
   The Guide and the toy/quiz are separate; the toy package's machine button is
   visible from Task 1 and runs on Task 3. No 404 from pre.
9. Report to Nir, in plain words, one screen: the hand-over counts, the exact
   verification result, the live URL, and what still waits. Update STATE.md with
   today's line. Commit and push only if you changed a repo file.

THE FIVE KALI TUTORIALS -- DO NOT ADD THEM AGAIN
They are already six live URL pages in Loot & Booty, in the section
"Kali Linux tutorials 🏴‍☠️💻". The addresses are in D119 above. The earlier "five"
is corrected to six. If Nir gives a NEW address, add it as one more URL activity
with its own page; never combine the toy and the quiz; never put the paid content
in the free course.

THE HEBREW TEXT -- THE NEXT JOB, PIECE BY PIECE
Nir approved our Hebrew for the school category. The piece-by-piece order is:
school category, then Free Play, then Insert Coin, then military, career, startup.
The route is the same for every course:
1. The model writes the Hebrew text in OpenCode; Nir judges it.
2. Save it UTF-8; keep the English source in Git; the Hebrew is the local edition.
3. Put the Hebrew into the course/category name, the description, the Guide, the
   toy, the quiz, the end and the Credits; the UI stays Hebrew via the language
   pack.
4. A Hebrew SCORM package needs lang="he" dir="rtl" in the HTML and direction: rtl
   in the CSS; formulas, numbers and code stay LTR.
5. A native reader (Nir or Madie) reads it once. If it sounds off, fix that page;
   never replace everything in one sweep.
Do not start this until Nir says the word. The site is live and the UI is Hebrew
now; the content text is the only remaining English.

DO NOT
- Do not hack Moodle's PHP; the easy options are built-in settings and Additional
  HTML CSS.
- Do not add a new theme; the default Boost theme is used.
- Do not reinstall the Hebrew pack when the hand-over has already copied lang/he.
  Install it only on a fresh Moodle, via Site administration > Language > Language
  packs > Hebrew (he) > Install.
- Do not turn language autodetection or the language menu back on; the guest must
  see Hebrew by default, even in a private window with an English browser.
- Do not broaden the Caddy old-site redirect back to *.html; it must stay
  root-only or the SCORM player 404s on pre.
- Do not add a second payment method or a second paid course; the payment door is
  Insert Coin and the other three paid courses are meta-enrolled from it.
- Do not hide the toy's machine button; it is visible from Task 1 and runs on Task 3.
- Do not combine the toy and the quiz; they are separate SCORM packages.
- Do not commit AGENTS.md, Moodle's data, passwords, keys, customers, recordings,
  the voice sample or other people's works.
- Do not touch Caddy/the live site unless Nir says; the desktop is serving now.
- Do not touch the unrelated AI Panorama files at the top of the repository.

LIVE ADDRESSES
- Front page: https://www.strulovitz.org/
- For School: https://www.strulovitz.org/course/index.php?categoryid=3
  Free Play: https://www.strulovitz.org/course/view.php?id=2
  Insert Coin: https://www.strulovitz.org/course/view.php?id=3
- For Military: https://www.strulovitz.org/course/index.php?categoryid=4
  Loot & Booty: https://www.strulovitz.org/course/view.php?id=5
  Pieces of Eight: https://www.strulovitz.org/course/view.php?id=6
- For Career: https://www.strulovitz.org/course/index.php?categoryid=5
  Open Bench: https://www.strulovitz.org/course/view.php?id=7
  Simulation Vault: https://www.strulovitz.org/course/view.php?id=8
- For Life: https://www.strulovitz.org/course/index.php?categoryid=6
  The 2024 Snapshot: https://www.strulovitz.org/course/view.php?id=9
  Frontiers of Today: https://www.strulovitz.org/course/view.php?id=10

THE ONE SENTENCE FOR NIR
The desktop is serving; the site is Hebrew RTL for guests; the four doors and the
one payment and the six Kali pages are live; the hand-over carries the database,
filedir, lang and secret, so the laptop gets the Hebrew pack and the four doors;
only Caddy and the plain files come by Git; the content text is still English and
will be converted piece by piece, starting with school.

