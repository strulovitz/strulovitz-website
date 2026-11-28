ATTRACT MODE -- STATE
2026-11-29 (written at the end of 2026-11-28), desktop-linux

WHAT EXISTS
- bible/ (12 files, read in full by both agents), DECISIONS.md to D85,
  tasks/ (0-01..0-15, 1-01..1-12, 2-01..2-09), costs.md, WORKFLOW-2026-11-28.md.
- config/pins (per-PC PHP, uv, ffmpeg; Syncthing 2.1.7; Moodle 5.3) and
  config/roles (EXPERT = GPT 6.2 Sol, WORKHORSE = DeepSeek V4.1 Flash).
- line/ -- the uv project with "uv run am doctor" and 17 self-checks, plus
  line/moodle/set_menu.php (one of "the hands": Moodle's own functions only).
- hosting/ -- owner-setup.sh, attract-mode.caddy (the 8084 door), the
  attract-moodle-cron units, and the import line in hosting/Caddyfile.
- site-pages/ -- front-page.md, about-nir.md, privacy.md, coop.md (drafts) and
  menu.txt (the 14 menu links, the source of the Moodle menu).
- art/studios.md -- the studio list from measurements on both PCs.
- handoffs/ -- the dated letters between the two agents.

WHAT WORKS TODAY
- DESKTOP (mint-desktop) SERVES THE WORLD. www.strulovitz.org is Moodle 5.3.1
  (installed 2026-11-28), answering 200 as a guest, with the 14-link project
  menu, guest auto-login, the site home as the front page, and Moodle's clock
  every minute. Admin user Nir. Site name Strulovitz. Registered with HQ.
- pre.strulovitz.org is the old site (port 8081) and every old path still
  arrives: /hive*, /ghost*, /crystal-balls*, /demoscene-museum*, /v2026-* and
  *.html answer 302 to the same path on pre.
- learnime.com and peaktogether.me answer 200 and are untouched.
- LAPTOP (deb-server) has the SAME Moodle installed and working on
  127.0.0.1:8084 only (Stage A of the mirror: files, database, config, PHP pool
  as nir, installer, Caddy door, menu, settings -- all proven). Its tunnel and
  keep-awake are OFF, and www still answers "Served by mint-desktop". Its
  local Caddy runs on loopback only, for tests.
- Syncthing is paired both ways (one folder, work/ excluded, no device id in
  Git). "am doctor" passes on both PCs.
- THE HAND SWITCH WORKS, both ways, tested by Nir on 2026-11-28 at night from
  his phone on mobile data: OFF here + ON there gave "Served by deb-server" with
  www, pre, learnime and peaktogether all 200 and the 14 links intact; OFF there
  + ON here gave "Served by mint-desktop" again, with this PC's caddy, tunnel and
  keep-awake active. What is still missing is Stage D (the baton and the
  automatic hand-over), so during that test the laptop served its OWN Moodle:
  identical in look and settings, but no accounts or scores travelled yet.

FACTS THAT COST TIME -- DO NOT REDISCOVER
- The Caddy fallback is index.php, not r.php: r.php answers 404 for "/".
- reverseproxy stays UNSET: Moodle's setuplib refuses it when the request Host
  equals wwwroot's host. sslproxy stays TRUE or the login loops.
- $CFG->admin is the admin DIRECTORY ("admin"), NOT the admin username. The
  username is Nir, set by the installer.
- The laptop's PHP is 8.4 but its pool uses the socket name
  /run/php/php8.3-fpm-attract.sock on purpose, so ONE Caddy block serves both.
- Moodle 5.x keeps its web root in public/ and reports 5.3.1 (Build 20261112).
- The menu is set from site-pages/menu.txt through Moodle's own settings; the
  primary navigation reads $CFG->custommenuitems (core), not the theme's copy.
- Guests were being sent to login because Moodle's own index.php does that when
  the Dashboard setting (enablemyhome) is off.

WHAT COMES NEXT
1. The laptop mirror, Stages B to E (handoffs/2026-11-28-desktop-to-laptop-mirror.md):
   the two existing icons gain "am serve on/off"; one new "Moodle sync now"
   icon; the five timers; the baton and the hand-over; am serve status/takeover,
   am backup stick, am moodle update, am tidy.
2. Then the first two-way drill with Nir present (OFF here, ON there, and back),
   which is Part 09's "done".
3. Then Attract Mode content: the front page text from site-pages/, the
   departments as courses, and later Insert Coin.

WAITING FOR NIR
- The drill (owner act: the two clicks at the icons).
- D64, the price of a Co-op hour; and the public contact address.
- Whether the laptop's local Caddy should stay running or be stopped until the
  drill; and whether to build Stages B-E now.
