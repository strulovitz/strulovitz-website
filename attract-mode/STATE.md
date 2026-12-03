ATTRACT MODE -- STATE
2026-12-03 (golden Level A started), desktop-linux

WHAT EXISTS
- bible/ (12 files, read in full), DECISIONS.md to D101, tasks/, costs.md,
  WORKFLOW-2026-11-28.md, handoffs/.
- D90: the game video is the full beginning broadcast, embedded whole; no
  exact scene is reached or shown. D91: the golden Level's game is Silent
  Hill 2 (2024 remake); Nir played and broadcast it on 2026-12-02. D92:
  everything we make goes to Git and is pushed. D93: the video is embedded
  and clickable, never a screenshot. D94: the toy loads live and works. D95:
  every question has a picture, a clear ask and explanations. D96: a stupid
  rule or model answer is reported, not followed. D97: the base-camp vision.
  D98: the quiz goes back, retries, submits and resets. D99: a like: picture
  carries the whole scene. D100: the Guide and Challenge links are big buttons.
  D101: the friendly voice -- emojis and encouragement everywhere.
- THE GOLDEN LEVEL A: IMO 1973, Problem 4 (the soldier and the detector).
  Game: Silent Hill 2 (2024), Bloober Team, Konami. Video:
  https://www.youtube.com/watch?v=aW7qt7-wqG8
- The vault now holds the maths cards of the Level: topic m-topic-reflection;
  ideas m-distance, m-perpendicular, m-triangle, m-circle, m-equilateral,
  m-altitude, m-midpoint, m-pythagoras, m-straight-is-shortest,
  m-equal-angles, m-mirror-twin, m-mirror-unfold, m-reach-circle,
  m-corner-rule; problem m-imo-1973-4; hook and Level cards.
- levels/silent-hill-2/: plan.md, numbers.py, guide.md (28 pages), challenge.md
  (10 questions), attract.md, and pictures/ (22 drawn SVGs + a still).
- line/src/attract_line/: doctor, serve, vault, level, drawer, package, voice,
  today. The words: doctor, serve, moodle, backup, tidy, vault, level, voice,
  today.
- The packages are built in attract-mode/packages/level-silent-hill-2/ in
  Git and pushed: guide/, toy/, quiz/ and preview.html. A copy is in
  /home/nir/attract-mode-files/packages/level-silent-hill-2/ for Nir's upload.
  The Guide has the 28 pages and pictures. The toy is its own package; the
  Challenge is the quiz alone, 10 questions, each with a picture, a clear ask
  and an explanation for right and wrong.
- config/pins (per-PC PHP, uv, ffmpeg; Syncthing 2.1.7; Moodle 5.3) and
  config/roles (EXPERT = GPT 6.2 Sol, WORKHORSE = DeepSeek V4.1 Flash).

WHAT WORKS TODAY
- "am doctor" passes; "am vault check" passes on 19 cards; "am level check
  silent-hill-2" passes; "am level pack silent-hill-2" builds both packages
  and the preview; "am level open silent-hill-2" opens the preview.
- The Guide's text is filled from numbers.py; every braced name exists; no
  digit is typed in the Guide or the Challenge; every drawn picture is a
  well-formed SVG; every page except NAME and CREDITS has a picture and a
  says line.
- The game video is the full beginning broadcast, embedded and clickable; the
  Level page opens with the video, never with a still. The toy loads at once
  and draws in a real browser; the first touch moves the spot.
- The friendly voice: the Level page, the Guide, every question and every
  explanation use emojis in context and cheer the teenager on. The quiz goes
  back and forward, lets him try all four answers until the right one, then
  Submit saves the score; Take it again and Reset start over. The end names the
  base camp and the mountain.
- The website half is still live: the desktop serves www in Moodle 5.3.1,
  the laptop is a proven twin, and the two-way drill passed. Do not touch the
  live site or Caddy unless Nir says.

FACTS THAT COST TIME -- DO NOT REDISCOVER
- The Caddy fallback is index.php, not r.php.
- sslproxy stays TRUE; reverseproxy stays UNSET.
- $CFG->admin is the directory "admin", not the username. The admin is Nir.
- The laptop's PHP is 8.4 but its pool socket keeps the name
  php8.3-fpm-attract.sock on purpose.
- Moodle 5.x keeps its web root in public/ and reports 5.3.1.
- Cloudflare answers a bare Python request with 403; use curl for /hosted-by.
- Moodle's admin/cli/cron.php has a 60-second tail before it exits.
- A loopback request to 8084 must send "Host: www.strulovitz.org".
- Never use pkill -f with a pattern that appears in the command line.

MOODLE LIVE (2026-12-03)
- Category Attract Mode: https://www.strulovitz.org/course/index.php?categoryid=2
- Free course Mathematics: https://www.strulovitz.org/course/view.php?id=2
- Paid course Insert Coin: https://www.strulovitz.org/course/view.php?id=3
- The Level section: "IMO 1973, Problem 4 — The Soldier and the Detector — Silent
  Hill 2 (2024) 🎮🪞". Free Play has the full beginning broadcast (URL activity,
  embedded, named by game and problem with its year, with 2-3 marketing sentences)
  and the Guide (SCORM). Insert Coin has TWO separate SCORM links: the toy and the
  Challenge (the quiz); it is closed to guests. The old combined Challenge package
  and the open no-login Guide link were removed. D103/D104.
- Course images and the category banner are uploaded and show on the category
  page. The default Boost theme is used; no new theme. The builder is
  attract-mode/line/moodle/build-first-level.php.
- The free course has guest access on; Insert Coin does not. The Bible's split
  stands: Attract/Guide/Walkthrough free; toy/Challenge paid in Insert Coin.
- THE FRONT PAGE: the site home's "Include a topic section" is on (numsections=1),
  and one Text and media area (label) shows the Attract Mode banner, the tagline
  and the two links above the course list. Builder:
  attract-mode/line/moodle/build-front-page.php. The text and pictures are our
  current draft; Nir will give the exact words and graphics and they will replace
  the label. The default Boost theme does not show the site home summary; the
  label is the visible thing.
- The free course is ONE course, "Free Play", for all the STEM topics, above
  "Insert Coin", which is ONE paid course for all the STEM topics. Each course
  carries a general 2-3 sentence marketing description with emojis, saying what
  the course is, not just the first Level. The first Level's section stays inside
  Free Play. D106.
- The SCORM 404 is fixed: the old-site redirect now catches only root-level HTML,
  so Moodle's pluginfile and SCORM content stay on www. The toy and the quiz are
  separate packages; the old combined Challenge is gone.

WHAT COMES NEXT
1. Nir records the one-minute voice sample: "am voice sample" prints the text;
   the recording is private, in attract-mode-files/voice/sample.wav.
2. The voice adapter and the Walkthrough film (Part 06): the Guide's own text,
   spoken in Nir's cloned voice, with the pictures drawn line by line.
3. The audits of the golden Level (Part 07): A5, A6, A8, A9, A10, A12.
4. Nir uploads the two packages to Moodle, and the Level goes live (Part 08).
5. The first research sitting for Silent Hill 2 (Part 03, 3.9): the game
   dossier, from Nir-carried searches.

WAITING FOR NIR
- The one-minute voice sample (private; never Git, never a chat).
- The first research sitting for Silent Hill 2.
- The upload of the Guide, the toy and the Challenge packages to Moodle.
- D64, the price of a Co-op hour; and the public contact address.

OPEN AND UNCHANGED
- The Level is planned, not live. No film, no Moodle course, no audits yet.
- The RAG is decided, not built (D89). No GUI. No paid OCR. No Docker.
- The unrelated AI Panorama changes in the repo (pipeline/snapshots,
  ops/pointers) are NOT ours; leave them untouched.
