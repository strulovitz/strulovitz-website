ATTRACT MODE -- STATE
2026-12-01 (after the two-way drill), desktop-linux

WHAT EXISTS
- bible/ (12 files, read in full by both agents), DECISIONS.md to D87, tasks/,
  costs.md, WORKFLOW-2026-11-28.md, handoffs/.
- THE BIBLE NOW CARRIES D86 and D87: a Boss's solution is settled by two
  DIFFERENT AI models, each solving independently and criticising the other
  (no published book required); and every correction by Nir is a clearly marked
  block immediately BEFORE the corrected place, naming the model and the date,
  saying what he means and why. Nothing is deleted.
- Part 11, 11.13 (addition by DeepSeek V4.1 Flash 1017, with Nir's permission,
  2026-12-01): the future RAG solution concept search is decided and fully
  specified (corpus, reader, cutter, models, quantization/offload, evaluation),
  but NOT built; no GUI; config/rag-models holds the pins.
- config/pins (per-PC PHP, uv, ffmpeg; Syncthing 2.1.7; Moodle 5.3) and
  config/roles (EXPERT = GPT 6.2 Sol, WORKHORSE = DeepSeek V4.1 Flash).
- line/ -- the uv project. "uv run am doctor" passes; 39 self-checks pass.
  Words: serve on/off/sync/status/takeover/nightly/selfcheck (with --dry),
  moodle update, moodle sync, backup stick, tidy.
- line/src/attract_line/serve.py -- the Part 09 operations: baton, hand-over,
  export, load, timers, counts, the public check.
- hosting/ -- owner-setup.sh, attract-mode.caddy, the four attract timer units,
  and the one import line in hosting/Caddyfile.
- hosting/bin/sites-on and sites-off -- each gained ONE line for am serve;
  install-launchers also installs the "Moodle sync now" icon.
- site-pages/ (front-page.md, about-nir.md, privacy.md, coop.md, menu.txt),
  art/studios.md, and the letter of 2026-12-01 to the desktop.

WHAT WORKS TODAY -- THE TWO-WAY DRILL PASSED (2026-12-01)
- The DESKTOP serves now. www.strulovitz.org is Moodle 5.3.1; /hosted-by says
  "Served by mint-desktop". pre is the old site on 8081.
- The LAPTOP is a true, proven twin: it served the public site, then handed the
  data back. Its tunnel, timers and local Caddy are OFF now.
- The drill, both ways, with Nir at both screens and the phone:
    desktop OFF -> export-0001, baton 1 free desktop
    laptop  ON  -> loaded, counts matched, baton 2 serving laptop
    public      -> "Served by deb-server", phone showed the same Moodle
    laptop  OFF -> export-0003, baton 3 free laptop
    desktop ON  -> loaded, counts matched, baton 4 serving desktop
    public      -> "Served by mint-desktop", phone showed the same Moodle
  Every fingerprint matched; every count was accounts 1, paid 0, scores 0.
- The hand-over and baton are proven: the number only rises, the baton is
  written last, a wrong fingerprint refuses, and ON refuses while the other PC
  says serving. Safety: ON also refuses if /hosted-by names the other PC.
- CORRECTED by the desktop on 2026-12-01: when ON refuses, sites-on follows
  Part 09, 9.5. If the other PC answers /hosted-by, this PC starts nothing
  (every site already runs there). Otherwise the three websites start and
  Moodle stays on "Back soon".
- The four timers are linked; they start from ON and stop from OFF; each was
  run once with a log line. Keep-awake is the existing site-nosleep.service.
- The "Moodle sync now" icon is installed on the Desktop and in the menu.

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
- One transient during the laptop's sites-on: "Cannot fast-forward to multiple
  branches" for strulovitz-website; a direct pull right after was clean and
  sites-check passed. Watch it, but it broke nothing.

WHAT COMES NEXT
1. The Expert finishes am serve takeover's real load (E2 PARTIAL) and
   am backup stick's weekly copy.
2. Then Attract Mode content: the front page text from site-pages/, the
   departments as courses, and later Insert Coin.
3. The golden Level of Part 11, 11.6, when Nir names the game.

WAITING FOR NIR
- D64, the price of a Co-op hour; and the public contact address.
- Which game for the golden Level (a moment of reflection).
- Which program he records his games with.
