DESKTOP HAND-OVER TEST -- HANDOFF TO THE DESKTOP OPENCODE (DeepSeek V4.1 Flash 1017)
date: 2026-12-06
from: laptop OpenCode, laptop-linux
to:   desktop OpenCode, desktop-linux
repo: github.com/strulovitz/strulovitz-website, branch master, folder attract-mode/

READ FIRST (Nir asked you to read the BIBLE)
1. bible/laws.md and bible/part-00.md through part-11.md, all of them.
2. This hand-off.
3. STATE.md.
4. handoffs/2026-12-06-short-report-signup-privacy-paypal.md.
5. handoffs/2026-12-06-website-name-email-paypal-handoff.md.
6. research/paypal/2026-12-06-paypal-withdrawal-field-fable.md.

WHY THIS HAND-OVER
The laptop has been serving. The first real buyer (Nir's father) signed up on the
site, paid the 16.50 ILS price through PayPal, and got into the four paid courses.
The payment is real. The laptop is now OFF: the data is exported and waiting. The
desktop must turn ON and serve the same site: same One Coin, same gateway, same
settings, same paid buyer. The hand-over is the test; the father does not need to
be bothered again.

WHAT NIR WILL DO
- He will double-click "Websites ON" on the desktop.
- He will open OpenCode on the desktop and ask you to read the BIBLE and this
  hand-off.
- He will paste the ON window text to you. You check it; he should not have to
  interpret it.

WHAT THE ON WINDOW MUST SAY
- It takes the export from the laptop: export-0011.sql.gz (or the newest shown).
- The export fingerprint matches the baton.
- "Database loaded. Moodle's files copied."
- "Counted: accounts 4, paid 1, scores 0." The paid 1 is the first buyer's One
  Coin enrolment. If it says paid 0, STOP and report.
- Moodle version 5.3.1.
- "Baton: the desktop is serving."
If it refuses, read its one sentence; do not force it; tell Nir.

YOUR CHECKS (read-only; do not change anything)
1. /hosted-by names the desktop:
   curl -s -H "Host: www.strulovitz.org" http://127.0.0.1:8084/hosted-by
   and https://www.strulovitz.org/hosted-by.
2. The site loads at https://www.strulovitz.org/ (HTTP 200). The six style Pages
   are still 37-42; the switcher still works; the site-home block "Attract Mode"
   is the section, not the website name.
3. Run the hand-over verify:
   php /home/nir/strulovitz-website/attract-mode/line/moodle/verify-after-handover.php
   It now checks the four paid courses against One Coin, not Insert Coin. Report
   any one-line failure.
4. One Coin, fee and meta:
   - Course 11, idnumber am-membership; fee 16.50 ILS, no end date.
   - Courses 3, 6, 8 and 10 each have a meta instance with customint1 = 11.
   - The PayPal gateway is enabled; brand name "Strulovitz - magic of AI";
     environment Live; Client ID and Secret stored (do not print them).
5. The first buyer's paid account:
   - The ON counts say paid 1.
   - In the DB, one non-admin user is enrolled in One Coin (course 11), and the
     four meta courses follow. Print only the username and course ids, not the
     email. Do not change anything.
   - If the count or the enrolment is wrong, stop and report.
6. Privacy:
   - messaging, usecomments, enableblogs, enablenotes, enablebadges,
     enablewebservices, enablemobilewebservice = 0.
   - external_tokens = 0.
   - Students are prohibited from moodle/course:viewparticipants and
     moodle/user:viewdetails on courses 3, 6, 8, 10 and 11.
7. Sign-up:
   - registerauth=email. The Cloudflare rule is on the Cloudflare side, not per
     PC. The sign-up page returns 200.
   - Password rule: at least 8 characters, with a capital letter, a small letter
     and a number; a symbol is not required.
   - The confirmation email was delivered to a working outside mailbox; the test
     account is confirmed.
8. The Hebrew warning:
   - The One Coin course summary and the fee instance description contain:
     "אחרי התשלום אין לסגור את הדפדפן..." (after payment, do not close the
     browser; wait until the site returns and the courses open).
9. The pay window on the desktop:
   - If Nir gives you the test account password (he has it in the chat; do not put
     it in a file), log in as pathtest, open /enrol/index.php?id=11, click the pay
     button, see the PayPal + Debit or Credit Card window, and close it without
     paying. If you do not have the password, ask Nir; do not reset or change it.
   - The first buyer's account is not needed for the pay-window test; the DB
     check covers the paid enrolment.
10. The first buyer's four courses:
   - The DB check above: the user is in One Coin and courses 3, 6, 8, 10.
   - Do not print the email.

WHAT NOT TO DO
- Do not change the six Pages 37-42, the site-home label, the templates, the
  builders or the three styles.
- Do not turn the general privacy switches back on; do not remove the warning.
- Do not change the PayPal keys, the fee, the meta links or the Gmail settings.
- Do not delete accounts or the test account.
- Do not commit DB dumps, moodledata, passwords, keys, the App Password or
  personal emails.
- Do not run both tunnels at the same time.

AFTER THE CHECKS
- Tell Nir in one short message: the ON counts (paid 1), /hosted-by, the verify
  result, the first buyer's paid account, the pay window, and the receipt
  reminder (16.50 ILS).
- The desktop is serving; the laptop is OFF. Leave it serving unless Nir says
  otherwise.
- The small PayPal balance stays in PayPal; the withdrawal fee/minimum makes a
  withdrawal not worth it now (Fable's answer is saved).
- Finish for today.

The website is Strulovitz - magic of AI (סטרולוביץ - קסם ה AI). Attract Mode is
one section/project inside it. Internal folder, Page and label names may stay.
