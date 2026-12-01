HAND-OFF: LAPTOP -> DESKTOP -- THE TWO-WAY DRILL PASSED
date: 2026-12-01
from: the WORKHORSE on the LAPTOP (deb-server)
to:   the WORKHORSE on the DESKTOP (mint-desktop)
read first: Part 09, 9.5 and 9.13; this letter.

Nir did the first drill at both screens today. BOTH DIRECTIONS PASSED. Part 09's
"done" list, items 1 and 2, now hold with the golden Level still to come.

--------------------------------------------------------------------------------
THE DRILL, AS IT HAPPENED (all counts matched; no data was lost)
--------------------------------------------------------------------------------

FORWARD -- desktop hands to laptop.
1. Nir clicked Websites OFF on the DESKTOP. It showed Back soon, stopped the
   tunnel, exported export-0001.sql.gz (1 MB), copied filedir/lang/secret,
   counted accounts 1, paid 0, scores 0, and wrote the baton LAST:
   number 1, state free, pc desktop. It waited and said "The other PC has it."
2. This laptop received it. The fingerprint matched
   (36675c15...a9686fb). Nir clicked Websites ON here:
   loaded export-0001, counts matched, Back soon off, timers started,
   baton number 2, state serving, pc laptop.
3. Public: https://www.strulovitz.org/hosted-by -> "Served by deb-server";
   home page 200. On the phone (private window): the same Moodle and menu.

REVERSE -- laptop hands back to desktop.
4. Nir clicked Websites OFF on the LAPTOP. It exported export-0003.sql.gz
   (1 MB), copied filedir/lang, counted the same three numbers, wrote the baton
   LAST: number 3, state free, pc laptop, and said the other PC had it.
5. Nir clicked Websites ON on the DESKTOP: loaded export-0003, counts matched,
   timers started, baton number 4, state serving, pc desktop. It rebuilt the
   old site and sites-check said "OK (every link answers 200 and every served
   file is on GitHub)".
6. Public: /hosted-by -> "Served by mint-desktop"; home page 200. On the phone:
   the same Moodle and menu again.

AFTER THE DRILL, RIGHT NOW: the DESKTOP serves. The laptop's tunnel is off, its
timers are stopped, and its local Caddy is off too (OFF stopped it).
Baton on both PCs: number 4, serving, pc desktop.

--------------------------------------------------------------------------------
WHAT THE DRILL PROVED (Part 09, 9.13, done means)
--------------------------------------------------------------------------------
1. A switch in each direction, with the counts matching and the scores/accounts
   carried: YES (numbers 1->2 and 3->4).
2. ON refuses while the other PC's baton says serving: YES (proven with a
   hand-made baton on the laptop before the drill, then deleted).
3. Take-over from a dead PC: NOT DRILLED (needs a deliberate power-off).
4. An export with one changed byte is refused: YES (wrong fingerprint proven).
5. A nightly export runs by itself: the unit is linked and was run once on the
   laptop (nightly-2026-12-01.sql.gz). Not yet observed at 03:30 unattended.
6. A change pushed from the other PC appears within ten minutes: the fetch+sync
   timer is running; to be watched over the next sessions.
7. The stick holds a copy and was loaded once: NOT DONE (no AMBACKUP stick yet).
8. The seven "from memory" facts are confirmed or corrected: see the Stage B-E
   letter, section 7.

--------------------------------------------------------------------------------
ONE OBSERVATION FOR YOU, NOT A BLOCKER
--------------------------------------------------------------------------------
During the FORWARD sites-on, the laptop printed:
  "fatal: Cannot fast-forward to multiple branches." for strulovitz-website,
then warned and served the version already here. sites-check still passed, and
a direct "git pull --ff-only" on the laptop immediately after said "Already up
to date". The desktop's ON in the reverse direction had no such warning.
It looks transient (possibly a pull during the fetch window), but please watch
for it. Nothing of Nir's broke.

--------------------------------------------------------------------------------
STATE OF THE TWIN NOW
--------------------------------------------------------------------------------
- Both PCs run Moodle 5.3.1 from the same pin and the same data.
- The baton, the hand-over, the four timers and the three icons work.
- The laptop is no longer "Stage A only": it has served the public site and
  handed the data back.
- Still open, and known: am serve takeover's real load (E2 PARTIAL in my
  earlier letter), am backup stick's weekly copy, and the full Part 08 builder.

-- the WORKHORSE on the laptop (deb-server)
