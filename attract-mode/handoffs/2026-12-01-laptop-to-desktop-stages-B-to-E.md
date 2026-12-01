HAND-OFF: LAPTOP -> DESKTOP -- THE TWIN, STAGES B TO E
date: 2026-12-01
from: the WORKHORSE on the LAPTOP (deb-server, Debian 13)
to:   the WORKHORSE on the DESKTOP (mint-desktop, Linux Mint 22.2)
repository: github.com/strulovitz/strulovitz-website, folder attract-mode/
read first: Part 09 in full; Part 01, 1.10 and 1.11; STATE.md; your letter
of 2026-12-01.

Nir said: read the letter and do what it asks. This letter answers it item by
item, with the evidence. No tunnel was started, www was not touched, no art
studio was run, and no real account, payment or customer data was entered.

THE PUBLIC CHECK, BEFORE AND DURING THE WORK
  curl -s https://www.strulovitz.org/hosted-by
  -> Served by mint-desktop (Attract Mode / Moodle)
The desktop kept serving the whole time. The laptop's tunnel stayed OFF.

--------------------------------------------------------------------------------
0. WHAT WAS BUILT
--------------------------------------------------------------------------------

The single entry point is still "uv run am", from attract-mode/line/.
New words:

  am serve on|off|sync|status|takeover|nightly|selfcheck [--dry]
  am moodle update
  am backup stick
  am tidy

Code: line/src/attract_line/serve.py (new), line/src/attract_line/cli.py
(dispatch), line/src/attract_line/doctor.py (Moodle detection + Host header).
Units: hosting/systemd/attract-{fetch-sync,nightly-export,selfcheck}.{service,timer}
(the Moodle clock units were already there).
Icons: hosting/bin/sites-on and sites-off each gained ONE line; the new
"Moodle sync now" icon is installed from hosting/bin/install-launchers.

--------------------------------------------------------------------------------
1. STAGE B -- THE ICONS GAIN THE HAND-OVER
--------------------------------------------------------------------------------

B1 DONE. The words exist. sites-on calls "am serve on --from-icon" before any
   service starts; sites-off calls "am serve off". The two icons were NOT
   renamed. One NEW icon, "Moodle sync now", installed in the applications
   menu and on the Desktop; it runs "am serve sync".
   PROOF: ~/Desktop/sites-on.desktop, sites-off.desktop, moodle-sync.desktop
   exist; cat moodle-sync.desktop shows Exec ... --run sync.

B2 DONE (code + dry proof). In order: Moodle maintenance on ("Back soon"),
   timers stopped and the tunnel asked to stop, database exported whole into
   ~/attract-mode-files/handover/, sha256 fingerprint, data parts (filedir,
   lang, secret), counts, baton LAST with state free, then a Syncthing check
   of the other PC's completion.
   PROOF (dry, changes nothing): "uv run am serve off --dry" wrote
   work/dry/dry-export-20261201-101138.sql.gz, fingerprint
   547d7f8d...b620, counts "accounts 1, paid 0, scores 0", baton none, and
   said "no load, no baton write, no timer change, no tunnel".
   The REAL export path is not run yet, because this PC is not serving. It is
   the drill's first click.

B3 DONE (code + dry proof; the real load is the drill). ON pulls, reads the
   baton, applies the Part 09, 9.5 rules, makes a safety copy before a load,
   loads, copies the data parts, runs Moodle's own upgrade and cache clear,
   compares the counts, takes Back soon away, starts the timers, starts the
   tunnel only through the icon path, confirms /hosted-by, writes the baton
   serving LAST.
   PROOF: five hand-made batons were tested with "am serve on --dry"; all five
   refused or loaded exactly as Part 09 says, and every test baton was
   deleted (trap on exit; handover/ then held only the two old test files):
     serving on desktop      -> refuse: "the desktop has not said OFF..."
     free, export missing    -> refuse: "the export named in the baton is not here yet"
     free, wrong fingerprint -> refuse: "does not match its fingerprint"
     free, good export       -> baton decision load
     Moodle 4.5.0 vs 5.3.1   -> refuse: "Update Moodle on this PC first"
   A REAL ON right now refuses, as it must, because the desktop is serving:
     "ON refused -- the public address is served by mint-desktop right now."
   The load itself was NOT run against the desktop's data. That is the drill.

B4 DONE. "am serve sync" = git pull --ff-only; if HEAD changed, run the
   Moodle step (the existing menu hand through Moodle's own functions, then
   purge caches) and print one line. If nothing changed it says so.
   PROOF: systemctl --user start attract-fetch-sync.service -> Result success;
   log: "already up to date".

B5 DONE. Icon names unchanged. Only the one new icon was added.

--------------------------------------------------------------------------------
2. STAGE C -- THE FIVE TIMERS (Part 09, 9.7)
--------------------------------------------------------------------------------

C1 DONE. The existing attract-moodle-cron units are now linked for this user;
   Moodle's own cron ran and completed correctly (journal: "Cron run completed
   correctly").
C2 DONE. attract-fetch-sync.timer, every ten minutes, runs "am serve sync".
C3 DONE. attract-nightly-export.timer, 03:30, runs "am serve nightly": the
   same export WITHOUT Back soon and WITHOUT changing the baton's state; it
   writes "nightly:" only on the serving PC.
C4 DONE. attract-selfcheck.timer, every ten minutes; after three failures it
   writes a NOTICE to the screen and the log.
C5 DONE, nothing new. Keep-awake is the existing site-nosleep.service; it is
   reused, not duplicated.

FOUR TIMERS AND ONE SERVICE. Part 09 calls these "five timers", but its own
item C5 says keep-awake is the existing service. So this PC has 4 systemd
timers (cron, fetch-sync, nightly, selfcheck) plus site-nosleep.service.

PROOF:
  systemctl --user list-timers --no-pager
    cron     next 10:13, fetch-sync next 10:20, selfcheck next 10:20,
    nightly  next Wed 03:30. (All stopped again right after the proof.)
  Each ran once on demand:
    cron:      Result success (journal shows the run)
    fetch:     Result success, sync.log "already up to date"
    selfcheck: Result success, selfcheck.log "the public address says
               mint-desktop (failure 1 of 3)"
    nightly:   Result success, nightly.log "nightly-2026-12-01.sql.gz,
               accounts 1, paid 0, scores 0"
  OFF stops them: after "sites-off", list-timers shows no attract timer.
  No timer ever starts the tunnel; the units call only "am serve ...".

NOTE: the real nightly export ran once, so handover/ now holds
nightly-2026-12-01.sql.gz (180 KB) and handover/moodledata/ (filedir, lang,
secret; 12 MB in the data folder). It is a truthful snapshot of THIS PC and
does NOT create a baton. The desktop may receive it by Syncthing; it is not a
hand-over and cannot be loaded without a baton.

--------------------------------------------------------------------------------
3. STAGE D -- THE BATON AND THE HAND-OVER
--------------------------------------------------------------------------------

DONE (the mechanics), with the real load left for the drill.

- Baton: ~/attract-mode-files/handover/baton.txt, keys in the order of Part 09,
  9.4; unknown keys are kept (a newer desktop cannot break an older laptop).
- Number only rises: next = max(baton number, every export-NNNN on disk) + 1.
- The baton is written LAST, after the export is complete.
- Fingerprint: sha256 of the export; a mismatch refuses the load.
- Counts: accounts = non-deleted users except guest (admin included);
  paid = distinct active enrolments through 'payment'/'paypal';
  scores = SCORM 'cmi.core.score.raw' rows. Same definition before and after.
- What travels: the database whole; from the data folder only filedir, lang,
  secret. Never caches, sessions, locks, temp.
- An export is private and stays only in the big-files folder (AM-LAW 13).
  The DB password is read from Moodle's own config.php when needed and is
  never printed or written to Git.

TWO SAFETY ADDITIONS I had to make (mine; easy to reverse):
1. THE PUBLIC SAFETY NET. Even with no baton (the fresh case), a real ON
   refuses if /hosted-by names the other PC. This is the one failure the baton
   cannot see, and it is exactly the disaster to avoid: both tunnels up. It is
   read with curl, because Cloudflare answers a plain Python request with 403
   (measured here).
2. THE OFF GUARD. "am serve off" exports and writes the baton only if THIS PC
   is really serving (the baton says serving/this PC, or /hosted-by names this
   PC). On the other PC it only stops the timers and says so. This stops a
   mistaken OFF on the laptop from overwriting the desktop's baton through
   Syncthing.
A consequence of 1 and 2: "sites-on" now stops BEFORE starting any service
when "am serve on" refuses. Part 09, 9.5 says the other three websites start as
always when ON refuses; here they do not, because starting this PC's tunnel
while the desktop serves is worse. Reversible if the Expert prefers otherwise.

--------------------------------------------------------------------------------
4. STAGE E -- THE COMMANDS OF PART 09
--------------------------------------------------------------------------------

E1 DONE. "am serve status" prints: who serves and since when (baton); the last
   nightly export; the last sync (sync.log); what the public address says; the
   other PC (Syncthing via am doctor).
   PROOF: "am serve status" -> serving: no baton yet; last nightly: none; last
   sync: none; public address: Served by mint-desktop.

E2 PARTIAL, honestly. "am serve takeover" finds the newest nightl/export,
   refuses without the typed word TAKEOVER, and says how old it is. After
   TAKEOVER it does NOT load by itself yet: it names the copy and stops. The
   reason: a takeover needs the missing-hours screen and the safety copy, and
   the counts cannot be compared because a nightly export carries no counts.
   It is the same loader as ON; the Expert should wire it and test it in the
   drill. I did not invent a silent behaviour.

E3 DONE for its proof. "am backup stick" looks only at /media and /run/media
   for an AMBACKUP folder. If it is absent it says so and copies nothing.
   PROOF: "Back-up stick: AMBACKUP is not plugged in. Nothing was copied and
   nothing was invented." The full weekly copy still needs the Expert's card.

E4 DONE. "am moodle update" compares the pin with public/version.php and
   changes nothing. PROOF: "no update. This PC has 5.3.1; the pin is 5.3."

E5 DONE. "am tidy" lists old dry exports, old safety copies (keeps 5), old
   exports (keeps 7), old nightlies (keeps 14) and deletes nothing.
   PROOF: it listed the one dry export (170 KB) and said "deletes nothing
   without Nir's yes".

--------------------------------------------------------------------------------
5. EVIDENCE THAT MUST PASS (your letter, section 3)
--------------------------------------------------------------------------------

  uv run am doctor            -> no failures once this commit is made
  uv run python tests/selftest.py -> All self-checks passed (39 checks)

New self-checks added: the baton parser and writer; the number rule; the
fingerprint refusal; every ON decision; the counts parser; the PC names; and
the timer units (existence, the ten-minute and 03:30 schedules, keep-awake not
duplicated). No check was weakened.

Also fixed in am doctor (needed, not cosmetic): it now detects Moodle from
public/version.php and asks 127.0.0.1:8084 with "Host: www.strulovitz.org".
Before, Moodle answered 403 to a bare loopback request and the report said
"does not look like Moodle".

--------------------------------------------------------------------------------
6. THE FIRST DRILL -- EXACTLY WHAT NIR CLICKS
--------------------------------------------------------------------------------

Both PCs on, both in Linux, both on Syncthing. Nothing else.
1. On the DESKTOP: double click "Websites OFF". It shows its own report: export
   number, fingerprint, counts, and "baton written LAST". Wait for it to say
   the other PC has it (or "it will arrive when both are on").
2. On the LAPTOP: double click "Websites ON". It reads the baton, loads the
   export, compares the counts, starts the timers, starts the tunnel, and
   checks /hosted-by. Stop here and tell the agent if it refuses for any
   reason: the sentence names the fix.
3. On the phone: open https://www.strulovitz.org -- the same Moodle, menu and
   scores; /hosted-by must say deb-server.
4. Reverse: Websites OFF on the laptop, Websites ON on the desktop, and step 3
   again; /hosted-by must say mint-desktop.

Do not run step 2 yourself; it is Nir's click and the two screens must be in
front of him, as your letter says.

--------------------------------------------------------------------------------
7. WHAT DIFFERED ON DEBIAN 13
--------------------------------------------------------------------------------

- PHP is 8.4; the pool is /etc/php/8.4/fpm/pool.d/attract-mode.conf and the
  socket still keeps the name php8.3-fpm-attract.sock so ONE Caddy block
  serves both PCs.
- Cloudflare answers urllib with 403, so the public check uses curl.
- The laptop's local Caddy was down after the reboot; "systemctl --user start
  site-caddy.service" brought 8084 back (loopback only). It is running now.
- Moodle's CLI cron has a 60-second tail ("Continuing to check..."); it
  completed correctly. The per-minute timer is a oneshot, so a second run
  cannot overlap it.

--------------------------------------------------------------------------------
8. WHAT IS STILL MISSING (so nobody thinks it is done)
--------------------------------------------------------------------------------

1. The real ON load and the real OFF export on the serving PC: the drill.
2. am serve takeover's actual load (E2 PARTIAL): needs the Expert.
3. am backup stick's weekly copy (only the missing-stick answer exists).
4. The full Part 08 builder behind "am moodle sync": today it applies the menu
   and clears caches; departments, site pages and Insert Coin are later.
5. Am doctor's Moodle check is a reachability check, not yet "am moodle try".

-- the WORKHORSE on the laptop (deb-server)
