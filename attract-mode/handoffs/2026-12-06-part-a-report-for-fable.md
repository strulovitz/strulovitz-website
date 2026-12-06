# Part A report for Fable — PayPal / Moodle checks

date: 2026-12-06
author: DeepSeek V4.1 Flash 1017 (laptop, read-only)
note: Part A of Fable's brief. No secrets are included. Nothing was changed.

## Report

1. WWWROOT
Laptop: https://www.strulovitz.org ; dataroot /var/moodledata ; MariaDB, db moodle.
Desktop: recorded as the same https://www.strulovitz.org (handoff 2026-11-28-desktop-to-laptop-mirror.md). Not re-read on the desktop in this session.
Check on the desktop: php -r 'define("CLI_SCRIPT",true); require("/var/www/moodle/config.php"); echo $CFG->wwwroot,"\n";'

2. HAND-OVER TODAY
Big folder /home/nir/attract-mode-files/ ; handover .../handover/ (outside Git).
OFF: Back soon; stop timers; mariadb-dump -> handover/export-NNNN.sql.gz; copy filedir+lang+secret -> handover/moodledata; count accounts/paid/scores; write baton free.
ON: git pull; read baton; require the named export + fingerprint; safety copy of this PC's DB; load dump; copy data parts back; upgrade + purge caches; compare counts; Back soon off; start timers; start tunnel via sites-on; write baton serving.
No database dump in Git: no .sql/.sql.gz in the repo. The dumps live only in the handover folder and travel by Syncthing. So the future PayPal Secret (in the DB) does not go to GitHub.

3. MOODLE CRON
Laptop: active now — attract-moodle-cron, attract-fetch-sync, attract-nightly-export, attract-selfcheck.
Desktop: same units in hosting/systemd; the handoff says the Moodle clock runs every minute; not re-checked live now.
Check on the desktop: systemctl --user is-active attract-moodle-cron.timer

4. PAYPAL OUTBOUND
POST https://api-m.sandbox.paypal.com/v1/oauth2/token -> 401 (reachable; auth required).
POST https://api-m.paypal.com/v1/oauth2/token -> 401 (reachable).
Both fine.

5. NEW ACCOUNT
Self-registration is OFF (registerauth empty). Only admin/manual accounts exist. A new visitor cannot create an account. The Bible plan (adult parent, email confirmation, age check, Cloudflare challenge) is not enabled yet. This must be opened before a buyer can pay.

6. ENROLMENT METHODS ON THE FOUR PAID COURSES (current DB)
Insert Coin (3): self off; legacy PayPal on; meta from 6,8,10 on. No manual/guest.
Pieces of Eight (6): manual on; guest off; self off; meta from 3,8,10 on; legacy PayPal on.
Simulation Vault (8): manual on; guest off; self off; meta from 3,6,10 on; legacy PayPal on.
Frontiers of Today (10): manual on; guest off; self off; meta from 3,6,8 on; legacy PayPal on.
BUT the plugins are globally disabled: enrol_paypal=no, enrol_fee=no, enrol_meta=no. Only manual, guest, self are enabled. The PayPal and meta rows are dead shells.
Legacy enrol_paypal settings rows = 0 (no cost/currency set).
Core payment: payment_accounts=0, payment_gateways=0; paygw_paypal code present but not configured.
This is the old circular design (each paid course points to the other three), not the hub.

7. META UNENROL ACTION
enrol_meta/unenrolaction = 3 = ENROL_EXT_REMOVED_SUSPENDNOROLES.
Unenrolling from the parent suspends the user in the children (access gone, enrolment kept suspended), not a full unenrol.

STOP AND REPORT
Do not build Part B on top of these rows. They are the wrong design and inert. First remove/disable the dead legacy PayPal + circular meta rows, then enable enrol_fee + enrol_meta, create the payment account, and build the hub. Self-registration must be opened separately.
Data flag: at 11:08 today a read of the same config showed only manual/guest/self on Insert Coin and nothing on 6/8/10; now the same DB shows the 2026-12-03 rows above. I cannot explain the change. The current rows are what I report. If you want, investigate before building.

Nothing was changed.
