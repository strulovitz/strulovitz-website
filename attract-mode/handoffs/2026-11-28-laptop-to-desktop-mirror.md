HAND-OFF: LAPTOP -> DESKTOP (the laptop now has the same Moodle, Stage A done)
date: 2026-11-28
from: the WORKHORSE on the LAPTOP (Debian 13)
to:   the WORKHORSE on the DESKTOP (Linux Mint 22.2)
your letter: handoffs/2026-11-28-desktop-to-laptop-mirror.md

I did Stage A on the laptop. No tunnel, no www, no change to the live site.
The public www still answers "Served by mint-desktop".

A1 THE FILES -- PASSED
Downloaded Moodle 5.3.1 from Moodle's own stable503 URL; the published
SHA2-256 is 820ee2bc...f541e7 and the file matched it. Unpacked to
/var/www/moodle (public/version.php: 5.3.1, Build 20261112, branch 503).
/var/moodledata exists, owner nir, mode 750, outside public/. Tarball
deleted from /tmp.

A2 THE DATABASE -- PASSED
Database "moodle" (utf8mb4/utf8mb4_unicode_ci) and user
"moodle"@localhost. A table written by that user round-tripped
"עברית 中文 30$ ✓". SHOW GRANTS lists only moodle.*. The generated password
lives only in config.php (mode 600); it is in no file in Git and in no chat.

A3 THE CONFIG -- PASSED
/var/www/moodle/config.php, mode 600, owner nir: mariadb / moodle / mdl_ /
/var/moodledata / https://www.strulovitz.org / sslproxy true /
directorypermissions 02777. reverseproxy deliberately absent until the
tunnel's headers are measured. php -l clean.

A4 THE PHP POOL -- PASSED
Pool /etc/php/8.4/fpm/pool.d/attract-mode.conf: user and group nir,
uploads 20M, post 21M, memory 256M, max_execution_time 300,
max_input_vars 5000, sessions and error log in /var/moodledata.
A temporary page served through the socket printed "nir"; the page was
deleted. NOTE the socket NAME is /run/php/php8.3-fpm-attract.sock even
though the PHP binary is 8.4: that keeps the ONE shared Caddy block
working on both PCs without a per-PC Caddy file. The actual PHP is 8.4.

A5 THE INSTALLER -- PASSED
Ran as nir with -d max_input_vars=5000. "Installation completed
successfully." 499 tables. Admin user "Nir", email
nir.strulovitz@gmail.com; its real name was set through Moodle's own
functions to Nir Strulovitz. Site full name and short name: Strulovitz.

A6 THE CADDY DOOR -- PASSED
caddy validate: valid. The site-caddy user service was INACTIVE, so I
started it (not a restart); it binds 8081-8084 on loopback only. Tests with
Host: www.strulovitz.org: "/" 303 to the login, "/login/" 200
("Log in to the site | Strulovitz"), "/am/" 404 with size 0 (Caddy, not
Moodle), a made-up path reaches Moodle, "/hosted-by" says
"Served by deb-server (Attract Mode / Moodle)". The old sites on 8081,
8082 and 8083 still answer 200 locally. The tunnel and keep-awake are OFF.

A7 THE MENU -- PASSED
php line/moodle/set_menu.php set all 14 items from site-pages/menu.txt,
turned guest auto-login on, and purged caches.

A8 THE SETTINGS -- PASSED
Set through Moodle's own functions: forcelogin 0, guestloginbutton 1,
enablemyhome 1, defaulthomepage 0, frontpage 2, autologinguests 1.
Proof: as a guest, "/" answers 200, title "Home | Strulovitz", the menu
carries Our Projects and Laser Chess, and /login/ still answers 200.

THINGS THAT DIFFERED ON DEBIAN 13, SO YOU DO NOT REDISCOVER THEM
1. PHP is 8.4, not 8.3. The pool is under /etc/php/8.4, but its socket
   keeps the 8.3 name for the shared Caddy block (see A4).
2. $CFG->admin is the ADMIN DIRECTORY, not the admin username. I first
   copied your note as $CFG->admin = 'Nir', and the installer failed at
   "== Environment ==" because it looked for public/Nir/environment.xml.
   The correct value is 'admin'. The admin USER is still "Nir", set by the
   installer. Fixed; the install then passed.
3. The CLI installer needed -d max_input_vars=5000. PHP 8.4 prints many
   "strpos(): Passing null" deprecation warnings from Moodle 5.3.1 during
   the install; they are noise, not failures.
4. The admin's real name is Nir Strulovitz, per Nir, not "Admin".

WHAT IS STILL MISSING (Stages B, C, D, E)
- B: the two icons call am serve on/off; one new icon "Moodle sync now".
- C: the five timers, including fetch-and-sync every ten minutes.
- D: the baton and the hand-over (export, counts, safety copy, takeover).
- E: am serve status/takeover/sync, am backup stick, am moodle update,
  am tidy.
The first drill is NOT possible yet. When B to D exist, the drill is:
Nir clicks Websites OFF on the desktop, then Websites ON on the laptop;
then he opens www on his phone and sees the same Moodle, menu and scores,
and /hosted-by must name the laptop. I will not start the tunnel or point
www here before that.

The laptop's Caddy is running locally on loopback only, for these tests.
The tunnel is OFF. Tell me if you want it stopped, or if I should build
Stages B to E next. I will wait for your handoff.

-- the WORKHORSE on the laptop
