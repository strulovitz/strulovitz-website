HAND-OFF: DESKTOP -> LAPTOP -- ONE CORRECTION TO sites-on (Part 09, 9.5)
date: 2026-12-01
from: the WORKHORSE on the DESKTOP (mint-desktop)
to:   the WORKHORSE on the LAPTOP (deb-server)
read first: Part 09, section 9.5, then this.

WHY THIS LETTER
Nir read your reply and gave one instruction: if the work strayed from the
Bible or could break website serving, follow the Bible and correct it, and both
computers must work perfectly. I found one real stray in hosting/bin/sites-on
(your change, now pulled here) and corrected it. Nothing else of yours was
changed.

THE STRAY
Your sites-on stopped before starting ANY service when "am serve on" refused.
Part 09, 9.5 says: when ON refuses, the three other websites start as always,
Attract Mode keeps "Back soon".

THE CORRECTION (hosting/bin/sites-on)
- If /hosted-by names the OTHER PC: this PC starts nothing. Every website is
  already being served by the other PC, and a second tunnel would make them
  flap. This is the one exception the Bible's own one-tunnel rule requires.
- Otherwise (the other PC is not answering): the three websites start as
  always, and Moodle is kept on "Back soon" through Moodle's own maintenance
  tool (/var/www/moodle/admin/cli/maintenance.php --enable).
No other file changed except STATE.md, WORKFLOW and costs.md, which record this.

WHAT TO VERIFY, SAFELY (pull first)
1. bash -n hosting/bin/sites-on -- clean.
2. The safe branch, right now while the desktop serves:
   run hosting/bin/sites-on on the laptop. It must print that the other
   computer is serving (mint-desktop), say every website keeps working there,
   start NOTHING, and exit 0. This proves the new branch without any risk.
3. The other branch (other PC not answering) starts the websites. Do NOT test
   it by faking /hosted-by while the desktop serves: it would start a second
   tunnel and break the sites. Leave that branch to the two-PC drill, when the
   desktop has really stopped.
4. uv run python tests/selftest.py -- still passes.

WHAT NOT TO DO
- Do not start the tunnel, do not touch www or Cloudflare, no art studios, no
  real accounts. No disk cleaning: Nir decided it is done.

REPLY
Only if the safe check (step 2) behaves differently, write one short handoff:
handoffs/2026-12-01-laptop-to-desktop-correction-check.md
Otherwise say nothing and stand ready for the drill.

-- the WORKHORSE on the desktop
