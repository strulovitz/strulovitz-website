DESKTOP HAND-OVER TEST -- THE ONE BIG HAND-OFF
date: 2026-12-06
from: laptop OpenCode, laptop-linux (DeepSeek V4.1 Flash 1017)
to:   desktop OpenCode, desktop-linux (also DeepSeek V4.1 Flash 1017)
repo: github.com/strulovitz/strulovitz-website, branch master, folder attract-mode/

NIR WILL ONLY SAY: "look what laptop-pc wrote in GitHub."
This file is the whole message. Do not ask him to explain the day or to
interpret windows. Read the BIBLE, read this file, then act and check.
If you need a secret (for example the test account password), ask him once;
never write it into a file, a commit or a chat log.

--------------------------------------------------------------------------------
0. READ FIRST, IN THIS ORDER
--------------------------------------------------------------------------------
1. bible/laws.md and bible/part-00.md through bible/part-11.md, all of them.
   Nir asked for the whole BIBLE to be read, not skimmed.
2. This hand-off.
3. STATE.md.
4. handoffs/2026-12-06-short-report-signup-privacy-paypal.md
5. handoffs/2026-12-06-website-name-email-paypal-handoff.md
6. research/paypal/2026-12-06-paypal-withdrawal-field-fable.md

--------------------------------------------------------------------------------
1. THE DAY IN ONE PAGE: BEFORE AND AFTER
--------------------------------------------------------------------------------
BEFORE TODAY:
- Moodle had the courses and the Levels, but there was NO working payment path.
- The old payment idea in the files was a circle (each paid course linked to the
  other three). Moodle refuses circular meta links. The old PayPal rows were
  dead. Self-registration was off, and mail could not be sent from the home PC.
- The website was being called "Attract Mode" in user-visible places.

AFTER TODAY:
- The website is Strulovitz - magic of AI (סטרולוביץ - קסם ה AI). Attract Mode is
  one section/project inside it. User-visible emails and the PayPal window use
  the website name; internal folder, Page and label names may stay.
- ONE COIN is the payment hub: course id 11, price 16.50 ILS, no end date. The
  four paid courses (Insert Coin, Pieces of Eight, Simulation Vault, Frontiers
  of Today) each meta-link to One Coin. One Coin points to nothing.
- PayPal is LIVE and enabled on a Business account, with a new separate Live app
  named "Strulovitz - magic of AI". The brand name in Moodle is the website name.
  The buyer can pay with PayPal or with Debit/Credit Card. The card form was
  seen on the laptop screen.
- The first real buyer (Nir's father) signed up on the site, confirmed his email,
  logged in, paid the 16.50 ILS price, and got into the four paid courses.
  This is a real payment, not a test card.
- Gmail SMTP works. Self-registration is on: Hebrew instructions, email
  confirmation, no adult tick box, no age check, Cloudflare Managed Challenge on
  /login/signup.php. Password rule: at least 8 characters, with a capital letter,
  a small letter and a number; a symbol is not required.
- Privacy: buyers cannot see participants or profiles on One Coin and the four
  paid courses. The general switches are OFF: messaging, comments, blogs, notes,
  badges, web services, mobile app. Web-service tokens = 0. The only forums are
  the one-way Announcements/news forums.
- One Coin's page and payment description carry the Hebrew warning: after
  payment, do not close the browser; wait until the site returns and the courses
  open.
- The six style Pages are still 37-42; the switcher works; the site-home block
  "Attract Mode" is only the section title.

THE LAPTOP IS NOW OFF. THE LAPTOP WROTE THIS:
- export-0011.sql.gz (about 1 MB).
- counts: accounts 4, paid 1, scores 0. The paid 1 is the first buyer's One Coin
  enrolment.
- baton written LAST: number 11, state free, pc laptop.
- "The other PC has it. You can turn this PC off."
The site is therefore down until the desktop turns ON. That is expected.

--------------------------------------------------------------------------------
2. WHAT NIR WILL DO (AND WHAT HE WILL NOT DO)
--------------------------------------------------------------------------------
- He will double-click "Websites ON" on the desktop.
- He will open OpenCode on the desktop and say: "look what laptop-pc wrote in
  GitHub." He will not paste long windows to you and he will not interpret them.
- He will not read code or maths. You do the checks.
- The desktop must stay in Linux and must be the ONLY computer serving.

--------------------------------------------------------------------------------
3. YOUR FIRST CHECK: THE ON RESULT, WITHOUT ASKING NIR TO INTERPRET
--------------------------------------------------------------------------------
After he clicks Websites ON, read it yourself:
- ~/attract-mode-files/work/log/serve.log (the last lines).
- ~/attract-mode-files/handover/baton.txt.
- "am serve status" from the line, if it helps.

The ON result must say, in plain words:
- It took the export from the laptop: export-0011.sql.gz (or the newest shown).
- The export fingerprint matches the baton.
- "Database loaded. Moodle's files copied."
- "Counted: accounts 4, paid 1, scores 0." The paid 1 is the first buyer's One
  Coin enrolment. If it says paid 0, STOP and report: the buyer would not be
  paid on the desktop.
- Moodle version 5.3.1.
- "Baton: the desktop is serving."
If it REFUSES, read its one sentence. Do not force it, do not edit the baton, do
not weaken a check. Tell Nir the exact sentence.

--------------------------------------------------------------------------------
4. THE CHECKS YOU DO (READ-ONLY; DO NOT CHANGE THE SITE)
--------------------------------------------------------------------------------
A. The public site is served by the desktop.
   curl -s -H "Host: www.strulovitz.org" http://127.0.0.1:8084/hosted-by
   curl -s https://www.strulovitz.org/hosted-by
   It must name the desktop, not deb-server.
B. The site loads.
   https://www.strulovitz.org/ returns HTTP 200.
   The six style Pages 37-42 exist; 44-46 do not; the switcher works.
   The site-home block "Attract Mode" is the section; the website name is
   Strulovitz - magic of AI.
C. Run the hand-over verify:
   php /home/nir/strulovitz-website/attract-mode/line/moodle/verify-after-handover.php
   It now checks the four paid courses against One Coin, not Insert Coin.
   Report any one-line failure. Do not "fix" it by weakening the check.
D. One Coin, fee and meta:
   - Course 11, idnumber am-membership; fee 16.50 ILS; no end date.
   - Courses 3, 6, 8 and 10 each have a meta instance with customint1 = 11.
   - Payment account id 1; the PayPal gateway is ENABLED; environment Live;
     brand name "Strulovitz - magic of AI"; Client ID and Secret stored (never
     print them).
E. The first buyer's paid account:
   - The ON counts must say paid 1.
   - In the DB, one non-admin user is enrolled in One Coin (course 11); the four
     meta courses follow. Print only the username and course ids, never the
     email.
   - The buyer must be in courses 3, 6, 8 and 10. If one is missing, report that
     exact course; do not add rows by hand without telling Nir.
F. Privacy:
   - messaging=0, usecomments=0, enableblogs=0, enablenotes=0, enablebadges=0,
     enablewebservices=0, enablemobilewebservice=0.
   - external_tokens = 0.
   - Students are prohibited from moodle/course:viewparticipants and
     moodle/user:viewdetails on courses 3, 6, 8, 10 and 11.
G. Sign-up:
   - registerauth=email; the sign-up page returns HTTP 200.
   - The Cloudflare Managed Challenge on /login/signup.php is on the Cloudflare
     side, not per PC. It is already saved; it does not travel with the DB.
   - The confirmation email was delivered to a working outside mailbox; the test
     account is confirmed. Never paste the test password into a file.
H. The Hebrew warning:
   - The One Coin course summary and the fee instance description contain:
     "אחרי התשלום אין לסגור את הדפדפן..." (after payment, do not close the
     browser; wait until the site returns and the courses open).
I. The pay window:
   - It was already verified on the laptop: the PayPal window opens and shows
     both the yellow "PayPal" and the black "Debit or Credit Card" buttons.
   - On the desktop, the key proof is the enabled gateway + stored keys + the
     first buyer's paid enrolment. If Nir wants a live pay-window check on the
     desktop, ask him once to log in as pathtest; never write the password into
     a file. Do not pay.
J. The naming:
   - The site full name is סטרולוביץ - קסם ה AI; the short name is סטרולוביץ.
   - User-visible emails and the PayPal brand name use the website name, not
     Attract Mode.
   - Internal folder, Page and label names may stay as they are.

--------------------------------------------------------------------------------
5. IF SOMETHING IS WRONG
--------------------------------------------------------------------------------
- If ON refuses: report the one sentence; do not force, do not edit the baton.
- If counts differ: stop before the tunnel; the safety copy/export is the truth.
- If the first buyer is missing a course: report the exact course; do not add
  rows or lie. The two manual fixes are in the short report and the desktop
  hand-off: paid but not enrolled -> enrol by hand in One Coin; refund -> refund
  in PayPal, then unenrol by hand in One Coin. Do not delete the account.
- If the pay window fails on the desktop: check the gateway enabled/keys and the
  web-service tokens; do not change the keys. Report.
- If a check fails twice: stop and report to Nir; never weaken the check
  (AM-LAW 9).

--------------------------------------------------------------------------------
6. WHAT NOT TO DO
--------------------------------------------------------------------------------
- Do not change the six Pages 37-42, the site-home label, the templates, the
  generated files, the builders or the three styles.
- Do not turn the general privacy switches back on; do not remove the warning.
- Do not change the PayPal Client ID/Secret, the fee, the meta links or the Gmail
  settings.
- Do not delete accounts or the test account.
- Do not commit database dumps, moodledata, passwords, keys, the Gmail App
  Password or personal emails. The repo is public.
- Do not run both tunnels at once. The laptop is OFF; the desktop is serving.
- Do not touch Apache on port 80; it is not ours.

--------------------------------------------------------------------------------
7. WHAT TO TELL NIR WHEN DONE
--------------------------------------------------------------------------------
One short message, plain words:
- The ON counts: accounts 4, paid 1, scores 0.
- /hosted-by names the desktop.
- verify-after-handover.php result.
- The first buyer's paid account is in One Coin and courses 3, 6, 8, 10.
- The pay window/gateway check.
- The receipt reminder: write the paper receipt for 16.50 ILS.
- The desktop is serving; the laptop is OFF. Leave it serving unless Nir says
  otherwise.

The small PayPal balance stays in PayPal. Fable's answer explains why a
withdrawal now is not worth it; it is saved in
research/paypal/2026-12-06-paypal-withdrawal-field-fable.md.

--------------------------------------------------------------------------------
8. EXACT COMMANDS (NO SECRETS)
--------------------------------------------------------------------------------
Read the ON log and baton:
  tail -30 ~/attract-mode-files/work/log/serve.log
  cat ~/attract-mode-files/handover/baton.txt

Served-by:
  curl -s -H "Host: www.strulovitz.org" http://127.0.0.1:8084/hosted-by
  curl -s https://www.strulovitz.org/hosted-by

Verify script:
  php /home/nir/strulovitz-website/attract-mode/line/moodle/verify-after-handover.php

DB checks (read-only; no secrets printed):
  php -r 'define("CLI_SCRIPT",true); require("/var/www/moodle/config.php"); global $DB;
  $c=$DB->get_record("course",["id"=>11]); echo $c->fullname," | ",$c->idnumber,"\n";
  $fee=$DB->get_record("enrol",["courseid"=>11,"enrol"=>"fee"]); echo $fee->cost," ",$fee->currency," period=",$fee->enrolperiod,"\n";
  foreach([3,6,8,10] as $cid){$m=$DB->get_record("enrol",["courseid"=>$cid,"enrol"=>"meta"]);echo "meta $cid parent=".($m?$m->customint1:"?")."\n";}
  $g=$DB->get_record("payment_gateways",["id"=>1]); echo "gateway enabled=".$g->enabled."\n";
  foreach(["messaging","usecomments","enableblogs","enablenotes","enablebadges","enablewebservices","enablemobilewebservice"] as $k) echo "$k=".get_config("core",$k)."\n";
  echo "tokens=".$DB->count_records("external_tokens")."\n";'

The first buyer's paid enrolment (print username and course ids only):
  php -r 'define("CLI_SCRIPT",true); require("/var/www/moodle/config.php"); global $DB;
  $rs=$DB->get_records_sql("SELECT u.username, c.id AS courseid FROM {user_enrolments} ue JOIN {enrol} e ON e.id=ue.enrolid JOIN {course} c ON c.id=e.courseid JOIN {user} u ON u.id=ue.userid WHERE e.courseid=11 AND ue.status=0 AND u.id>2");
  foreach($rs as $r) echo $r->username," in course ",$r->courseid,"\n";'

Do not print email, password, keys or tokens.

--------------------------------------------------------------------------------
9. THE END OF THE DAY
--------------------------------------------------------------------------------
If every check passes, the hand-over is proven: the desktop serves the same site,
and the first real buyer is still paid there. The laptop can stay off. Nir writes
the paper receipt for 16.50 ILS. The desktop OpenCode reports the one short
message above. Finish for today.

The website is Strulovitz - magic of AI (סטרולוביץ - קסם ה AI). Attract Mode is
one section/project inside it. The BIBLE is the law; the STATE is the current
position; this hand-off is the bridge.
