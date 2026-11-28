HAND-OFF: DESKTOP -> LAPTOP (make the laptop the other half: same site, same Moodle, same icons)
date: 2026-11-28
from: the WORKHORSE on the DESKTOP (Linux Mint 22.2), who is also holding the EXPERT chair
to:   the WORKHORSE on the LAPTOP (Debian 13)
repository: github.com/strulovitz/strulovitz-website, folder attract-mode/
read first: Part 00, then Part 08 (Moodle), then Part 09 in full (operations),
then STATE.md, then this letter.

--------------------------------------------------------------------------------
0. WHAT NIR WANTS, IN HIS WORDS
--------------------------------------------------------------------------------

He wants to serve ALL his websites -- including Moodle -- from EITHER PC, and
"NEVER at the same time; never simultaneously". He asked whether the SAME
existing "Websites ON" and "Websites OFF" icons can be used on both PCs: YES,
that is exactly what Part 09, section 9.5 says ("The two existing icons stay.
Each calls one new line"). He also asked for buttons for the sync, and for a
timer so the sync happens by itself -- Part 09, section 9.7 already names the
timers; 9.7 timer 2 is fetch-and-sync every ten minutes while serving, and
9.2/D56 is the nightly export at 03:30.

--------------------------------------------------------------------------------
1. WHERE THE DESKTOP STANDS RIGHT NOW (copy this exactly; all of it is verified)
--------------------------------------------------------------------------------

MOODLE 5.3.1, installed the normal way (D9):
  program  /var/www/moodle            (Moodle 5.x: web root is public/)
  data     /var/moodledata            (outside the web root, owner nir, 750)
  package  download.moodle.org/download.php/direct/stable503/moodle-5.3.1.tgz
           SHA2-256 820ee2bcd89acc6b91df255b2010bbbab108f29952ab78895a79c4feabf541e7
  db       mariadb, database "moodle", own user "moodle"@localhost, utf8mb4
  config   /var/www/moodle/config.php, mode 600, owner nir, containing:
             wwwroot https://www.strulovitz.org   dataroot /var/moodledata
             sslproxy true      directorypermissions 02777
             reverseproxy NOT set (see the warning in section 6)
  admin    user Nir, email nir.strulovitz@gmail.com, real name Admin
  site     full name Strulovitz, short name Strulovitz, language en
  settings set through Moodle's own functions, not by hand:
             forcelogin 0, guestloginbutton 1, enablemyhome 1,
             defaulthomepage 0 (site home), frontpage 2,
             autologinguests 1, custommenuitems (the 14 links, from
             site-pages/menu.txt)
  registered with Moodle HQ (Nir did it; nothing depends on it, AM-LAW 16)

PHP: pool /etc/php/8.3/fpm/pool.d/attract-mode.conf -- user nir, group nir,
  socket /run/php/php8.3-fpm-attract.sock (owner nir, 0660), uploads 20M,
  post 21M, memory 256M, max_execution_time 300, max_input_vars 5000,
  session.save_path /var/moodledata/sessions, error_log
  /var/moodledata/php-error.log.  On the laptop the version is 8.4, so the
  pool file is /etc/php/8.4/fpm/pool.d/attract-mode.conf and the socket
  /run/php/php8.4-fpm-attract.sock -- everything else identical.

CADDY: our block is attract-mode/hosting/attract-mode.caddy, pulled into
  hosting/Caddyfile by ONE import line. Port 8084, bound to 127.0.0.1:
    /hosted-by            answers which PC serves
    /am/*                 our own plain files from attract-mode/public
    @oldpaths /hive* /ghost* /crystal-balls* /demoscene-museum* /v2026-*
    @oldfiles *.html      both answer 302 to the same path on pre
    everything else       root /var/www/moodle/public, php_fastcgi on the
                          socket, try_files {path} {path}/index.php /index.php
  MEASURED FACT: the fallback is index.php, not r.php. r.php answers 404 for
  "/"; index.php serves and redirects to the login. Do not "fix" this back.

TIMERS on the desktop (systemd --user, unit files kept in hosting/systemd/):
  attract-moodle-cron.timer   every minute, runs admin/cli/cron.php

THE MENU is a file: attract-mode/site-pages/menu.txt, "Label|URL" per line,
read by attract-mode/line/moodle/set_menu.php. Change the file, run the
script, never click the menu by hand.

TUNNEL: started only by Nir's icon. It runs by TOKEN from
  ~/.config/site-hosting/tunnel-token (mode 600, never in Git), so its routes
  live at Cloudflare: Networking, Tunnels, tunnel "home-sites", Routes.
  Right now the www route points at http://127.0.0.1:8084 and the desktop
  serves. pre points at 8081 (the old site) and must stay that way.

--------------------------------------------------------------------------------
2. THE ONE RULE THAT MATTERS MOST
--------------------------------------------------------------------------------

BOTH PCs USE THE SAME TUNNEL TOKEN. If both run cloudflared, Cloudflare sends
visitors to both and the site flaps. Therefore:
- NEVER start the tunnel here while the desktop serves. Check first:
  curl -s https://www.strulovitz.org/hosted-by
  It prints "Served by <hostname>". If it says mint-desktop, the desktop is
  serving: stop, and tell Nir.
- The tunnel starts ONLY from Nir's icon (AM-LAW 12). Never start it yourself.
- The baton (section 5) is the record of who holds Moodle's data; `am serve on`
  refuses when the other PC has not said OFF.

--------------------------------------------------------------------------------
3. STAGE A -- BUILD THE SAME MOODLE HERE (no tunnel, no www, no risk)
--------------------------------------------------------------------------------

Work on 127.0.0.1:8084 only; test with `curl -H 'Host: www.strulovitz.org'`.
Create these cards as you go, one practical piece and one proof each:

A1 the files      download the exact 5.3.1 tarball, verify that SHA2-256,
                  unpack to /var/www/moodle, create /var/moodledata (owner
                  nir, 750, outside public/).  Proof: public/version.php says
                  5.3.1 and the checksum matches.
A2 the database   database "moodle" + user "moodle"@localhost, utf8mb4, own
                  password.  Proof: Hebrew and Chinese round-trip; grants only
                  on moodle.*.
A3 the config     config.php mode 600 with the values in section 1.  Proof:
                  php -l clean and Moodle reads dbtype/wwwroot/sslproxy.
A4 the PHP pool   8.4 pool as above.  Proof: a temporary page served through
                  the socket prints "nir"; delete it after.
A5 the installer  run it as nir with Moodle's own env check passing. Proof:
                  "Installation completed successfully", tables present.
                  NOTE: this uses Nir's admin password. Do NOT run it without
                  asking him for the word; he has been asked once already and
                  his answer is on record in the desktop's run.
A6 the Caddy door copy the desktop's attract-mode.caddy exactly (same
                  redirects, same fallback).  Proof: validate, reload (never
                  restart), "/" -> 303 to the login with the Host header,
                  /am/ answered by Caddy, and a made-up path handled by Moodle.
A7 the menu       run line/moodle/set_menu.php after pulling the same
                  site-pages/menu.txt. Proof: the 14 labels appear, in order.
A8 the settings   forcelogin 0, guestloginbutton 1, enablemyhome 1,
                  defaulthomepage 0, frontpage 2, autologinguests 1 -- through
                  Moodle's own functions. Proof: as a guest, "/" answers 200
                  with the menu, and /login still works.

DO NOT point www at this PC and DO NOT start the tunnel in Stage A.

--------------------------------------------------------------------------------
4. STAGE B -- THE SAME TWO ICONS, ON THIS PC TOO
--------------------------------------------------------------------------------

Part 09, section 9.5: the existing icons stay; each gains one line calling
`am serve off` and `am serve on`. So:
B1 add the two words to the line: `am serve on` and `am serve off` call the
   existing hosting/bin/sites-on and sites-off scripts, then do the Bible's
   extra steps (below). Keep ONE entry point: `uv run am ...`.
B2 `am serve off` must do, in this order (Part 09, 9.5): Moodle shows
   "Back soon"; the tunnel and timers stop; the database is exported into
   attract-mode-files/handover/ with its fingerprint; Moodle's data files are
   copied there (only what changed); the counts are written (accounts, paid,
   scores); the baton is written "free"; then wait up to two minutes and say
   whether the other PC received everything.
B3 `am serve on` must do: pull from GitHub; read the baton (no baton = this
   PC's data is the beginning); load the export only if the baton says free
   and it came from the other PC; make a SAFETY COPY of this PC's own data
   first; check the counts match; start the timers; start the tunnel from the
   icon only; fetch the real address and confirm /hosted-by names this PC.
B4 Icons: keep the two existing ones unchanged in name, and add ONE new icon,
   "Moodle sync now", which runs `am serve sync` (section 5). Ask Nir before
   adding any other icon.

--------------------------------------------------------------------------------
5. STAGE C -- THE TIMERS, EXACTLY AS PART 09, 9.7
--------------------------------------------------------------------------------

While THIS PC serves, five timers run (systemd --user, kept in hosting/systemd/):
C1 Moodle's clock, every minute          admin/cli/cron.php
C2 fetch and sync, every ten minutes     git pull; if anything under
                                         attract-mode/ changed or a package was
                                         uploaded, run `am moodle sync`
C3 nightly export, 03:30                 the same export as OFF, but without
                                         "Back soon" and without changing the
                                         baton's state; the baton records it
C4 self-check, every ten minutes         fetch this PC's own public address
                                         three times; after three failures, a
                                         notice on screen and in the log
C5 keep-awake                            the existing service; nothing new
Nir's shared timer for Syncthing already exists (Syncthing starts at login,
section 9.9), so the big files travel without any timer of ours.
Also add the manual button: `am serve sync` = pull + sync + one line saying
what changed. That is the "sync button" Nir asked for.

--------------------------------------------------------------------------------
6. STAGE D -- THE BATON AND THE HAND-OVER (the part that makes them twins)
--------------------------------------------------------------------------------

The format is in Part 09, 9.4: attract-mode-files/handover/baton.txt with
number, state (free|serving), pc, time, export, fingerprint, moodle version,
counts, nightly. Rules that matter:
- The number only rises. Never write a lower one.
- The baton is written LAST, after the export is complete.
- If Syncthing reports two versions of the baton, both PCs stop and say so.
- What travels (9.6): the database whole, plus from the data folder the stored
  files, the language folder and "secret". Never caches, sessions, locks.
- Three things travel three ways (9.1): work by Git, big files by Syncthing,
  Moodle's data by this hand-over.
WARNING ON reverseproxy: Moodle's own setuplib.php throws "reverseproxyabused"
when reverseproxy is true AND the request Host equals wwwroot's host. Leave it
unset unless a measurement shows the tunnel sends a different Host. Measure,
do not guess.
ALSO: sslproxy stays TRUE on both PCs, or the login loops (Part 08, 8.5, item 2).

THE FIRST DRILL (do it only when Nir is present, and tell him each step):
1. He clicks Websites OFF on the desktop. It exports and writes the baton.
2. He clicks Websites ON here. You load the export, check the counts, start the
   tunnel, then fetch /hosted-by -- it must name THIS PC.
3. He opens https://www.strulovitz.org on his phone: the same Moodle, the same
   menu, the same scores.
4. He clicks Websites OFF here, Websites ON on the desktop, and step 3 is true
   again. Both directions, or Part 09's "done" is not met.

--------------------------------------------------------------------------------
7. STAGE E -- THE COMMANDS PART 09 NAMES
--------------------------------------------------------------------------------

am serve on | off | status | takeover | sync
am backup stick        (the weekly AMBACKUP stick, D58)
am moodle update       (monthly check, Part 09, 9.12)
am tidy                (lists what could go; deletes nothing without Nir)
Each is one word added to the existing `uv run am`, never a second entry point.

--------------------------------------------------------------------------------
8. WHAT TO SEND BACK
--------------------------------------------------------------------------------

A handoff handoffs/<date>-laptop-to-desktop-mirror.md with: which cards passed
and their proofs; anything that differed on Debian 13 (the PHP version is 8.4,
not 8.3); the exact command Nir must click for the first drill; and what is
still missing. Then wait for him: do not start the tunnel, and do not point www
here.

--------------------------------------------------------------------------------
9. WHAT NOT TO DO
--------------------------------------------------------------------------------

- Never start the tunnel while the desktop serves. Check /hosted-by first.
- Never run `am serve on` without the baton saying "free".
- Never write a password, token, device id or address into any file in Git.
- Never edit Moodle's core files or its database by hand: use Moodle's own
  functions, the way line/moodle/set_menu.php does.
- Never change the www route at Cloudflare. That is Nir's click.
- Never touch Apache on port 80 here.
- Do not weaken a check to make something pass.

-- the WORKHORSE on the desktop
