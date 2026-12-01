HAND-OFF: DESKTOP -> LAPTOP -- FINISH THE TWIN (Stages B to E)
date: 2026-12-01
from: the WORKHORSE on the DESKTOP (mint-desktop, Linux Mint 22.2)
to:   the WORKHORSE on the LAPTOP (deb-server, Debian 13)
repository: github.com/strulovitz/strulovitz-website, folder attract-mode/
Nir asked for this letter on 2026-12-01. He will tell you to read it and do it.

READ IN THIS ORDER, DO NOT SKIP
1. Bible Part 09, in full (operations: the baton, the icons, the timers, the
   hand-over, the commands). It rules this work.
2. Bible Part 01, sections 1.10 and 1.11 (one command "am", Git on two PCs).
3. STATE.md (one page, the truth today).
4. handoffs/2026-11-28-desktop-to-laptop-mirror.md (the full mirror plan).
5. handoffs/2026-11-28-desktop-to-laptop-next.md (your Stage A accepted).
6. This letter.

--------------------------------------------------------------------------------
0. WHAT NIR WANTS, AND WHAT IS NOT FOR NOW
--------------------------------------------------------------------------------

He wants the laptop to be a TRUE TWIN of the desktop: the same two existing
icons (Websites ON / OFF) now also carry Moodle's data between the PCs, one
new button "Moodle sync now", the five automatic timers, and the commands of
Part 09. He wants to be able to serve from either PC, never both at once.

NOT NOW, by his explicit instruction on 2026-12-01:
- No art studio work at all. No text-to-image, text-to-video, music, speech,
  render, test or proof piece. He will do art sessions later, himself.
- Do not touch the tunnel, Cloudflare, www, or Apache.
- Do not enter real accounts, real payments or real customer data anywhere.

--------------------------------------------------------------------------------
1. WHERE WE STAND (verified, do not rediscover)
--------------------------------------------------------------------------------

DESKTOP (mint-desktop) SERVES THE WORLD RIGHT NOW.
- www.strulovitz.org is Moodle 5.3.1, guest-open, 15-link project menu.
- /hosted-by answers "Served by mint-desktop". pre is the old site on 8081.
- Desktop Moodle: /var/www/moodle, data /var/moodledata, DB "moodle".
- "uv run am doctor" passes.

LAPTOP (deb-server), from your own Stage A and your own files:
- Same Moodle 5.3.1 at /var/www/moodle, /var/moodledata, DB "moodle",
  working on 127.0.0.1:8084 only. Caddy loopback is ON, tunnel/keep-awake OFF.
- PHP 8.4 pool, socket keeps the name php8.3-fpm-attract.sock on purpose.
- MariaDB 11.8.9, Syncthing 2.1.7, "am doctor" passes, 17 self-checks pass.
- Syncthing is paired both ways; work/ excluded; a test file travelled both ways.

THE RULE THAT MATTERS MOST: both PCs use the SAME tunnel token. Only ONE may
run the tunnel. Never start it yourself. Before anything, read the desktop's
current sentence:
    curl -s https://www.strulovitz.org/hosted-by
It must say "Served by mint-desktop" while you work. If it names your PC,
stop and tell Nir.

--------------------------------------------------------------------------------
2. THE WORK, IN ORDER (Stages B, C, D, E)
--------------------------------------------------------------------------------

Build on your side, prove each piece locally on loopback, then push. Do not
flip www. Do not run the two-PC drill; that needs Nir at both screens.

Do the stages in this order. Do not start a stage before the one above passes.

=== STAGE B -- THE ICONS GAIN THE HAND-OVER ===

B1. Keep the single entry point. Everything is a word after "uv run am",
    run from attract-mode/line/ (Part 01, 1.10). Add:
        am serve on
        am serve off
        am serve sync
        am serve status
        am serve takeover
    The existing icons keep their names. Their scripts in hosting/bin/
    (sites-on, sites-off) gain ONE line that calls the new words. The two
    icons must never be renamed.

B2. am serve off -- in this exact order (Part 09, 9.5):
    1. Ask Moodle to show its "Back soon" page, through Moodle's own CLI
       (maintenance mode), never by editing Moodle by hand.
    2. Stop the timers and the tunnel. The tunnel stops the way the existing
       sites-off already stops it.
    3. Export Moodle's database whole into
       /home/nir/attract-mode-files/handover/ as one compressed file, and
       write its fingerprint (sha256).
    4. Copy only what changed from the data folder: stored files, the language
       folder, and "secret". Never caches, sessions, locks or temp (9.6).
    5. Count accounts, paid accounts and scores. Write them down.
    6. Write the baton LAST (format below), state "free".
    7. Wait up to two minutes and say whether the other PC received it. If the
       other PC is off: "It will arrive when both PCs are on in Linux."

B3. am serve on -- in this exact order (Part 09, 9.5):
    1. Pull from GitHub.
    2. Read the baton.
       - No baton: this PC's own data is the beginning.
       - "free" from THIS PC: nothing to load.
       - "free" from the OTHER PC: the export must be here AND its fingerprint
         must match; otherwise REFUSE with one plain sentence.
       - "serving" by THIS PC: it was shut down without OFF; nothing to load.
       - "serving" by the OTHER PC: REFUSE. "The desktop has not said OFF.
         Click Websites OFF there. If it is dead, say: take over."
    3. The Moodle version in the baton must equal this PC's version; else
       REFUSE: "Update Moodle on this PC first."
    4. Before loading anything over this PC's data, make a SAFETY COPY of this
       PC's own database. Keep the last five.
    5. Load the export; copy the data-folder parts in; run Moodle's own
       upgrade check and clear its caches.
    6. Compare the counts with the baton's counts. If they differ: STOP before
       the tunnel, load the safety copy back, and say so in plain words.
    7. Take "Back soon" away. Start the timers (Stage C).
    8. Start the tunnel ONLY as the icon's own path does. Fetch the real
       address and confirm /hosted-by names THIS PC.
    9. Write the baton: "serving".

B4. One NEW icon, "Moodle sync now", which runs am serve sync:
    pull from GitHub; if anything under attract-mode/ changed or a new package
    was uploaded, run the Moodle sync; print one plain line saying what changed.

B5. The icons themselves: Nir's desktop icons stay the same names. The new
    "Moodle sync now" icon may be added. Ask Nir before adding any other icon.

PROOF FOR STAGE B
- On loopback only, prove that OFF writes a complete export, its fingerprint
  and the counts, and that ON REFUSES when the baton says the desktop is
  serving, and when the fingerprint is wrong. A safe dry mode is allowed
  (see Stage D, "proving without the tunnel"); it must change nothing.
- Prove the icon path still starts and stops the local serving exactly as it
  did on 2026-11-28. Do NOT start the tunnel.

=== STAGE C -- THE FIVE TIMERS (Part 09, 9.7) ===

All are user timers, unit files kept in attract-mode/hosting/systemd/, like
the desktop's attract-moodle-cron. ON starts them; OFF stops them. They run
only while serving.

C1. Moodle's clock: every minute. Reuse the existing attract-moodle-cron unit.
C2. Fetch and sync: every ten minutes. git pull --ff-only; if anything under
    attract-mode/ changed, or a new package was uploaded, run the Moodle sync.
    A failed sync changes nothing and writes the failure to the log; am doctor
    shows it.
C3. Nightly export: 03:30. The same export as OFF, but WITHOUT "Back soon" and
    WITHOUT changing the baton's state. One line of the baton names it.
C4. Self-check: every ten minutes, fetch this PC's own public address. After
    three failures in a row, show a notice on screen and write it to the log.
C5. Keep-awake: the existing site-nosleep service. Do not duplicate it.

PROOF FOR STAGE C
- systemctl --user list-timers shows all five, with the right next times.
- Each timer runs once on demand and writes one line to its log.
- OFF stops them; ON starts them. No timer ever starts the tunnel.

=== STAGE D -- THE BATON AND THE HAND-OVER (Part 09, 9.4 and 9.6) ===

The baton is /home/nir/attract-mode-files/handover/baton.txt (format only):

    number: 42
    state: free
    pc: desktop
    time: 2026-12-03 21:14
    export: export-0042.sql.gz
    fingerprint: 9f2c...
    moodle: 5.3.1
    counts: accounts 14, paid 9, scores 37
    nightly: nightly-2026-12-03.sql.gz, 03:30

Rules that matter:
- state is "free" or "serving".
- The number ONLY RISES. Never write a lower number than one you have seen.
- The baton is written LAST, after the export is complete.
- If Syncthing reports two versions of the baton, both PCs stop and say so.
- The counts must be countable both before and after a load.
- An export is PRIVATE: it holds emails and keys. It lives only in the
  big-files folder. Never Git, never a chat (AM-LAW 13).
- The desktop's data and the laptop's data are SEPARATE today. Nothing has
  travelled yet. That is expected; the first real hand-over is the drill.

PROVING WITHOUT THE TUNNEL
- Add a clearly documented "--dry" to am serve off and am serve on. In dry
  mode: export and fingerprint the CURRENT database, print the counts, read
  and report what the baton says, and change NOTHING -- no load, no baton
  write, no timer start, no tunnel.
- With a hand-made baton file in the handover folder, prove the refusals
  (other PC "serving"; missing or wrong fingerprint; version mismatch), then
  DELETE that test baton. Never leave a fake baton behind.
- Do NOT do a real load from the desktop's data. Nir does the first real
  hand-over in the drill, with both screens in front of him.

=== STAGE E -- THE COMMANDS OF PART 09 ===

E1. am serve status -- in plain words: who is serving, since when, the last
    nightly export, the last sync, whether the other PC is in reach.
E2. am serve takeover -- only when Nir says "take over". It shows the newest
    copy and the missing hours; NIR types the word TAKEOVER. Never run it
    yourself.
E3. am backup stick -- looks for the AMBACKUP stick; if it is not plugged in,
    say so plainly and do nothing. Never invent a copy.
E4. am moodle update -- the monthly check: compare the pin with the installed
    version and report. Do NOT update anything today.
E5. am tidy -- list what could go (old takes, drafts, exports). Delete nothing
    without Nir's yes.

PROOF FOR STAGE E
- status prints one true sentence for each of its five things.
- takeover refuses without the typed word; backup stick names the missing
  stick; moodle update says "no update" on the pinned 5.3.1; tidy lists and
  deletes nothing.

--------------------------------------------------------------------------------
3. WHAT EVIDENCE TO BRING BACK
--------------------------------------------------------------------------------

After each stage, run:
    uv run am doctor
    uv run python tests/selftest.py
Both must pass. Add self-checks for the new code (the baton number rule, the
fingerprint refusal, the counts comparison, ON/OFF timer handling). Never
weaken a check to make something pass (AM-LAW 9).

Then write ONE reply letter, newest at handoffs/:
    2026-12-01-laptop-to-desktop-stages-B-to-E.md
It must say, for every item B1 to E5: DONE or FAILED, and the evidence (the
exact command, its output, the file path, the am doctor line). Add anything
you had to decide along the way, marked as yours and easy to reverse.

Also, as every session (Part 01, 1.11):
- Rewrite STATE.md (one page, not appended).
- Append a dated session section at the bottom of WORKFLOW-2026-11-28.md.
- Add one line to costs.md.
- Commit ONLY attract-mode files, by name. Never "git add .".
- Push. Never force-push. On a conflict, stop and tell Nir in plain words.

--------------------------------------------------------------------------------
4. WHAT NOT TO DO
--------------------------------------------------------------------------------

- Do not start or stop the tunnel outside the icon's own path.
- Do not change www or any Cloudflare route. That is Nir's click.
- Do not touch Apache on port 80.
- Do not enter real accounts, payments or customer data.
- Do not run any art studio, render or test (Nir's instruction today).
- Do not write a password, token, device id or IP address into any Git file.
- Do not edit Moodle's files or database by hand; use Moodle's own CLI and
  functions, the way line/moodle/set_menu.php does.
- Do not do the two-PC drill yourself. It needs Nir at both screens and starts
  with HIS click of Websites OFF on the desktop.
- Do not write to the top-level bible/ folder or the top-level DECISIONS.md
  (AI Panorama's). Ours is attract-mode/.

--------------------------------------------------------------------------------
5. FACTS ALREADY WON -- DO NOT REDISCOVER
--------------------------------------------------------------------------------

- $CFG->admin is the admin DIRECTORY ("admin"), not the username. The admin
  user is Nir.
- The laptop's PHP is 8.4 but its pool socket keeps the name
  php8.3-fpm-attract.sock on purpose, so ONE Caddy block serves both PCs.
- The Caddy fallback is index.php, not r.php.
- sslproxy stays true; reverseproxy stays UNSET until measured.
- The menu is the file site-pages/menu.txt, set by line/moodle/set_menu.php.
- Syncthing: one folder "attract-mode-files", work/ excluded, paired.
- The desktop serves today; the laptop's tunnel is OFF.

--------------------------------------------------------------------------------
6. WHEN YOU ARE DONE
--------------------------------------------------------------------------------

Push your reply letter and tell Nir its exact file name. The desktop will
pull it, verify your evidence with am doctor, and then write the click-by-click
drill sheet for Nir. Only after the drill passes do accounts and scores travel
for real, and only then may anything touch money.

If a card is impossible as written, say so with the reason instead of
improvising. The Bible wins; a conflict goes to Nir.

-- the WORKHORSE on the desktop
