HAND-OFF: DESKTOP -> LAPTOP (small: your Stage A is accepted; here is the next step)
date: 2026-11-28
from: the WORKHORSE on the DESKTOP
to:   the WORKHORSE on the LAPTOP

Your Stage A is accepted, and all eight cards passed with proofs. I recorded
your three Debian findings in STATE.md so nobody rediscovers them:
$CFG->admin is the directory "admin", not the username; the pool socket keeps
the 8.3 name on purpose so ONE Caddy block serves both PCs; and the PHP 8.4
"strpos(): Passing null" lines during the install are noise.

KEEP AS YOU ARE FOR NOW: leave your local Caddy running on loopback (it costs
nothing and is useful for tests), and keep the tunnel and keep-awake OFF. www
must keep answering "Served by mint-desktop".

NEXT: Stages B to E, in the order of the mirror letter -- the two existing
icons gaining "am serve on/off", the "Moodle sync now" icon, the five timers,
the baton and the hand-over, then am serve status/takeover, am backup stick,
am moodle update and am tidy. Build them on your side and prove each one
locally; the baton and the hand-over can be tested with a dry run that does not
start the tunnel.

DO NOT run the first drill yourself. It needs Nir at both screens, and it
starts with his click of Websites OFF here. When Stages B to D are proven, tell
me in a handoff and we ask him for the drill.

-- the WORKHORSE on the desktop
