ATTRACT MODE -- STATE
2026-12-01, laptop-linux (deb-server)

WHAT EXISTS
- bible/ (12 files, read in full by this agent on 2026-12-01), DECISIONS.md
  to D85, tasks/, costs.md, WORKFLOW-2026-11-28.md, handoffs/.
- config/pins (per-PC PHP, uv, ffmpeg; Syncthing 2.1.7; Moodle 5.3) and
  config/roles (EXPERT = GPT 6.2 Sol, WORKHORSE = DeepSeek V4.1 Flash).
- line/ -- the uv project. "uv run am doctor" passes; 39 self-checks pass.
  New words: serve on/off/sync/status/takeover/nightly/selfcheck (with --dry),
  moodle update, moodle sync, backup stick, tidy.
- line/src/attract_line/serve.py -- the Part 09 operations: baton, hand-over,
  export, load, timers, counts, the public check.
- hosting/ -- owner-setup.sh, attract-mode.caddy, the four attract timer units,
  and the one import line in hosting/Caddyfile.
- hosting/bin/sites-on and sites-off -- each gained ONE line for am serve;
  install-launchers now also installs the "Moodle sync now" icon.
- site-pages/ -- front-page.md, about-nir.md, privacy.md, coop.md, menu.txt.
- art/studios.md -- the studio list from both PCs.
- handoffs/2026-12-01-laptop-to-desktop-stages-B-to-E.md -- the answer to the
  desktop's letter of today, item by item, with the evidence.

WHAT WORKS TODAY
- DESKTOP (mint-desktop) SERVES THE WORLD. www.strulovitz.org is Moodle 5.3.1,
  guest-open, with the project menu and Moodle's clock. /hosted-by says
  "Served by mint-desktop". pre is the old site on 8081.
- LAPTOP (deb-server) is the tested twin on loopback: same Moodle 5.3.1 at
  /var/www/moodle, /var/moodledata, DB "moodle", answering on 127.0.0.1:8084
  with "Host: www.strulovitz.org" (200). Local Caddy is ON, loopback only.
  The tunnel and keep-awake are OFF; www still says mint-desktop.
- The laptop's hand-over code is proven in dry mode: OFF exports, fingerprints
  and counts without changing anything; ON applies every Part 09, 9.5 rule and
  refuses when the desktop serves, when the export is missing, when its
  fingerprint is wrong, or when Moodle's version differs.
- Four timers are linked (cron, fetch+sync, nightly 03:30, self-check); they
  are stopped now, start only from ON, and each was run once to prove its log.
  Keep-awake is the existing site-nosleep.service, not a new timer.
- The "Moodle sync now" icon is installed on the Desktop and in the menu.
- "am backup stick" answers plainly when AMBACKUP is not plugged in.
- Syncthing is paired both ways; a test file travelled both ways.
- CORRECTED 2026-12-01 by the desktop to follow Part 09, 9.5 exactly: when ON
  refuses, the three other websites start as always, with Moodle kept on
  "Back soon". The one measured exception: if the OTHER PC is answering
  /hosted-by, this PC starts nothing, because every website is already being
  served there and a second tunnel would break them.

FACTS THAT COST TIME -- DO NOT REDISCOVER
- The Caddy fallback is index.php, not r.php.
- sslproxy stays TRUE; reverseproxy stays UNSET.
- $CFG->admin is the directory "admin", not the username. The admin is Nir.
- The laptop's PHP is 8.4 but its pool socket keeps the name
  php8.3-fpm-attract.sock on purpose, so ONE Caddy block serves both PCs.
- Moodle 5.x keeps its web root in public/ and reports 5.3.1 (Build 20261112).
- Cloudflare answers a bare Python request with 403; use curl for /hosted-by.
- Moodle's admin/cli/cron.php has a 60-second tail before it exits.
- A loopback request to 8084 must send "Host: www.strulovitz.org" or Moodle
  answers 403.
- The hand-over safety: a real ON refuses if /hosted-by names the other PC,
  even with no baton; a real OFF on a non-serving PC exports nothing and does
  not write the baton.

WHAT COMES NEXT
1. The first two-way drill with Nir at both screens (the drill sheet is in
   section 6 of the reply letter). Only then does Part 09 count as done.
2. The Expert finishes am serve takeover's actual load and am backup stick's
   weekly copy.
3. Then Attract Mode content: the front page text from site-pages/, the
   departments as courses, and later Insert Coin.

WAITING FOR NIR
- The drill (owner act: the two icon clicks).
- D64, the price of a Co-op hour; and the public contact address.
- Whether the laptop's local Caddy should stay running until the drill (it is
  ON now, loopback only, and costs nothing).
