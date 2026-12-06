DESKTOP HAND-OVER -- VERIFIED AND DONE -- 2026-12-06 (evening)
from: desktop-linux (mint-desktop), serving
for:  the next agent, on either PC
repo: github.com/strulovitz/strulovitz-website, branch master, folder attract-mode/

READ FIRST
1. bible/laws.md and bible/part-00.md through part-11.md.
2. This file.
3. STATE.md.

WHAT HAPPENED
The laptop turned Websites OFF and left export-0011.sql.gz with the baton
(number 11, state free, counts accounts 4, paid 1, scores 0). The desktop
clicked Websites ON on 2026-12-06 at 20:10.

ON RESULT (read from serve.log and the baton, not guessed)
- export-0011.sql.gz was here and matched its fingerprint.
- Database loaded; data parts filedir, lang, secret copied.
- Counts matched: accounts 4, paid 1, scores 0.
- Back soon off; timers started; sites-check OK (every link 200).
- Baton written: number 12, state serving, pc desktop.
- /hosted-by answers "Served by mint-desktop", locally and over the internet.
- The laptop stays OFF. The desktop is the only PC serving.

VERIFIED ON THE DESKTOP (read-only; no secrets printed)
- Site names: full name "סטרולוביץ - קסם ה AI"; short name "סטרולוביץ".
- One Coin: course id 11, idnumber am-membership, fee 16.50 ILS, no end date.
- The four paid courses (3, 6, 8, 10) each meta-link to course 11.
- PayPal gateway id 1: ENABLED, environment live, brand
  "Strulovitz - magic of AI"; Client ID and Secret are stored (not printed).
- Gmail SMTP: smtphosts, smtpuser and smtppass are set; secure tls.
- Sign-up: registerauth=email; /login/signup.php returns 200.
- Privacy switches all off: messaging, comments, blogs, notes, badges,
  web services, mobile app; external_tokens = 0.
- The first real buyer (Nir's father; username deliberately not written
  here) is enrolled in One Coin (course 11) and in all four paid courses
  (3, 6, 8, 10). This is a real payment, not a test card.
- Pages 37-42 exist; 44-46 do not.
- Home page: the switcher line and the price line each appear; no Page 44
  link; HTTP 200.
- One Coin's course summary and the fee instance description carry the
  Hebrew no-close warning.

ONE FAULT FOUND AND FIXED (data, not a weakened check)
- verify-after-handover.php reported 7 red checks: the eight courses had
  Moodle category-based sortorder values (10001, 10002, 20001, ... 40001)
  instead of the documented global order 2 to 9 (D111).
- Cause: the payment-hub build created the Membership category; Moodle
  then renumbered the course sortorders. The same values were already in
  the laptop's export, so this was not a desktop loss.
- Fix: set the data to the documented order (site course 1; Free Play 2,
  Insert Coin 3, Loot & Booty 4, Pieces of Eight 5, Open Bench 6,
  Simulation Vault 7, The 2024 Snapshot 8, Frontiers of Today 9), then
  purged caches. The check was NOT changed and NOT weakened.
- Result: all 80 hand-over checks pass. The For Life category now shows
  the free course above the paid one (ids 9 then 10), and School shows
  ids 2 then 3.

WILL THE RENUMBERING COME BACK?
- Moving the serving PC between the desktop and the laptop does NOT
  renumber anything: the hand-over copies the whole database exactly, so
  the order travels both ways.
- It can return only if a category/course builder is run again (creating
  or moving a whole course or category). Normal serving and normal page
  use do not do it.
- Optional future improvement (Nir has not asked for it yet): a small
  permanent guard at the end of any builder that re-applies the order
  2 to 9. Do not add it without his word.

WHAT WAS NOT DONE (on purpose)
- No change to the six style Pages 37-42, the switcher, the templates,
  the builders, the three styles or the site-home label.
- No change to One Coin, the fee, the meta links, the Gmail settings or
  the PayPal keys, except to verify them.
- No account deleted; the test account kept.
- Nothing from the Moodle database or moodledata was committed.
- Crystal Balls (a different project) was not touched at all.

WHAT COMES NEXT (unchanged from STATE.md)
1. Nir writes the paper receipt for his father: 16.50 ILS.
2. Nir records the one-minute voice sample (private; never Git, never chat).
3. The voice adapter and the Walkthrough film (Part 06).
4. The audits of the golden Level (Part 07): A5, A6, A8, A9, A10, A12.
5. Nir uploads the Guide, the toy and the Challenge packages; the Level goes live.
6. The first research sitting for Silent Hill 2 (Part 03, 3.9).
7. The RAG is decided, not built (D89). No GUI, no paid OCR, no Docker.

STATE AT THE END OF THIS SESSION
- Desktop is serving; laptop is OFF.
- The website is Strulovitz - magic of AI (סטרולוביץ - קסם ה AI); Attract
  Mode is one section inside it.
- Payment is live; the first real buyer is paid and enrolled on the desktop.
- All 80 hand-over checks pass.
- The small PayPal balance stays in PayPal (see Fable's withdrawal answer).
