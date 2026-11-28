ATTRACT MODE -- STATE

Read this first, after Part 00. One page. Rewritten, not appended to, at
the end of every session: what exists, what works, what comes next, and
what is waiting for Nir.
Last rewritten: 2026-11-28, laptop-linux (Debian 13).

WHAT EXISTS
- bible/ -- 12 files; laws.md matches Part 11, 11.8. Decisions D1 to D85.
  D82 fills the chairs: GPT 6.2 Sol is the EXPERT, DeepSeek is the WORKHORSE.
  D83 lets the agents test the art studios; D85 puts Moodle at www at once.
- Both machine surveys; config/pins (PHP, uv and ffmpeg per PC); config/roles.
- Stage 0: closed under D81. The tag bible-v1 is on GitHub.
- Stage 1: cards 1-01 to 1-12; site-pages/ (front page, About Nir, Privacy,
  Co-op) and art/studios.md. The studio list has real evidence: an ACE-Step
  30 s song, a Ruach 30 s test render, VoxCPM2 with no output, LatentSync
  demo on the 24 GB card. No Making Of is live yet.
- Stage 2: cards 2-01 to 2-09. Moodle 5.3.1 is LIVE on the desktop at
  https://www.strulovitz.org, with the 14-link project menu, guests let in,
  the clock timer, and old paths redirected to pre. The old site answers at
  pre.strulovitz.org.
- Stage 3: handoffs/2026-11-28-desktop-to-laptop-mirror.md, and the laptop's
  Stage A result: handoffs/2026-11-28-laptop-to-desktop-mirror.md.
- Syncthing 2.1.7 on both PCs; one folder attract-mode-files, work/ excluded,
  test file carried BOTH ways. "am doctor" sees the other PC.

WHAT WORKS
- DESKTOP: serves all three old sites, pre, and Moodle at www. Only one PC
  serves at a time. The tunnel is started only by Nir's icon.
- LAPTOP: the same Moodle 5.3.1 is installed LOCALLY at /var/www/moodle
  (499 tables), data at /var/moodledata, database "moodle", PHP 8.4 pool
  running as nir. Caddy is running on loopback only (8081-8084); as a guest,
  http://127.0.0.1:8084 with Host: www.strulovitz.org answers 200,
  "Home | Strulovitz", with the menu. /hosted-by says deb-server.
  The tunnel and keep-awake are OFF. The public www still says mint-desktop.
- The laptop's PHP pool uses the socket NAME php8.3-fpm-attract.sock even
  though the binary is 8.4, so the ONE shared Caddy block works on both PCs.
- No password, token or device id is in Git. The Moodle DB password is only
  in config.php, mode 600. The admin user is Nir (real name Nir Strulovitz).

WHAT COMES NEXT
1. Stage 3, Stages B to E on the laptop: the two icons call am serve on/off,
   the "Moodle sync now" icon, the five timers, the baton and hand-over,
   then am serve status/takeover/sync, am backup stick, am moodle update,
   am tidy.
2. The first switch drill, only when Nir is at both PCs: Websites OFF on the
   desktop, Websites ON on the laptop, then www on his phone must show the
   same Moodle, menu and scores, and /hosted-by must name the laptop.
3. Stage 1's first Making Of (the ACE-Step song) and card 1-06, the Ear and
   recording plan. The site pages are drafts; the Co-op price and contact
   address are still blanks.
4. Then Stage 2/3 polish and the public opening of Insert Coin, per Part 11.

WAITING FOR NIR
- The first drill, after Stages B to E exist. Do not start the tunnel or
  point www at the laptop before it.
- The Co-op price (D64) and the public contact address.
- Approval of the Co-op wording once the first Making Of is live.
- A decision, if he wants the laptop's local Caddy stopped between sessions;
  it is loopback only and serves the local Moodle test.
- The mail service and PayPal accounts are owner work in Stage 1; Moodle
  already lives at www, so Stage 2 is done.
