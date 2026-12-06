ATTRACT MODE / WEBSITE NAME — HANDOFF — 2026-12-06
from: laptop-linux (deb-server), serving now
to:   desktop-linux (the other PC)
repo: github.com/strulovitz/strulovitz-website, branch master
folder: attract-mode/

READ FIRST
1. This file.
2. attract-mode/STATE.md.
3. attract-mode/DECISIONS.md, D136.
4. attract-mode/bible/part-00.md, the marked CORRECTION FROM NIR block at the
   top, before 0.1.

ONE-LINE SITUATION
The website is Strulovitz - magic of AI (סטרולוביץ - קסם ה AI). Attract Mode is
only one section/project inside it (the game-studio courses). User-visible names
must be the website name. The only visible wrong name found was the PayPal brand
name; it is changed. The six style Pages 37-42 and all site content are untouched.

THE RULE
- Visible to a parent or child: website heading, sign-up page, email sender,
  subject, body, receipts, PayPal window -> Strulovitz - magic of AI /
  סטרולוביץ. Never Attract Mode.
- Internal, not visible: the folder attract-mode, Moodle Page names, label names
  -> may stay as they are.
- The section called Attract Mode (the game-studio courses) may keep its name; it
  is one project inside the website.
- Never call the whole website Attract Mode.

WHAT WAS CHANGED ON THE LAPTOP (minimal)
1. DECISIONS.md: D136 added.
2. bible/part-00.md: marked CORRECTION FROM NIR block at the top, before 0.1.
3. Moodle PayPal gateway id 1: the config brand name changed from "Attract Mode"
   to "Strulovitz - magic of AI". The gateway is still disabled until Nir pastes
   the Live keys; the Client ID, Secret and environment were not touched. This
   brand name is what the buyer sees in the PayPal window.

NOTHING ELSE CHANGED. In particular:
- The six style Pages 37-42, their names and their content are unchanged.
- The site-home label name "Attract Mode 🎮" is unchanged. It is the section title,
  not the website name; the section may keep it.
- The templates, the generated files and the three builders are unchanged.
- One Coin course 11, fee 16.50 ILS, the four meta links, the Gmail SMTP settings,
  the privacy overrides and the hand-over paid count are unchanged.

THE TEST EMAIL
The test email subject "Moodle SMTP test from Attract Mode" was a one-off custom
subject, not a Moodle setting. The real sign-up email subject is built from the
site full name ({$a}: account confirmation), so it is the website name. The From
display name is built from the site short name (emailfromvia=1 gives
"Do not reply to this email (via סטרולוביץ)"). This is not Attract Mode. Verify it
with a real confirmation email before anyone pays. Use "Strulovitz - magic of AI"
in any future test email, never "Attract Mode".

WHAT THE DESKTOP MUST DO
1. Pull Git:
   cd /home/nir/strulovitz-website && git pull
   Expect D136, the Bible block and this file.
2. Do the normal hand-over: Websites OFF on the laptop, Websites ON on the
   desktop. The database travels, so the PayPal brand name change travels too.
3. After ON, verify the site names:
   php -r 'define("CLI_SCRIPT",true); require("/var/www/moodle/config.php"); $s=get_site(); echo $s->fullname," | ",$s->shortname,"\n";'
   Expected: סטרולוביץ - קסם ה AI | סטרולוביץ
4. Verify the PayPal brand name:
   php -r 'define("CLI_SCRIPT",true); require("/var/www/moodle/config.php"); global $DB; $g=$DB->get_record("payment_gateways",["id"=>1]); $c=json_decode($g->config,true); echo ($c["brandname"]??"(none)"),"\n";'
   Expected: Strulovitz - magic of AI
   If not, set it in Moodle: Site administration > Plugins > Payment accounts >
   the PayPal gateway > Brand name = "Strulovitz - magic of AI" > Save.
   Do not touch Client ID, Secret or Environment.
5. Verify the six style Pages are still 37-42 and no 44-46:
   php -r 'define("CLI_SCRIPT",true); require("/var/www/moodle/config.php"); global $DB; foreach([37,38,39,40,41,42,44,45,46] as $id){ $cm=$DB->get_record("course_modules",["id"=>$id]); echo $id.": ".($cm?"exists":"no")."\n"; }'
   Expected: 37-42 exist; 44-46 no.
6. Check the home page and switcher as a guest:
   curl -sL https://www.strulovitz.org/ | grep -c "אותו אתר, שלושה סגנונות ציור"
   -> 2
   curl -sL https://www.strulovitz.org/ | grep -c "5 דולר 💵 (16.50 ₪)"
   -> 2
   curl -sL https://www.strulovitz.org/ | grep -c "mod/page/view.php?id=44"
   -> 0
7. Email test (no secrets):
   - Send a Moodle test email with the subject
     "Strulovitz - magic of AI — SMTP test" to nir.strulovitz@gmail.com and to a
     second provider.
   - Check the From display name, the subject and the body. Expected: the website
     name, not Attract Mode.
   - After sign-up is opened, send the real confirmation email to two providers
     and check all three. If the From display name is not the website name, report
     it; do not guess.
8. PayPal window (after the Live keys): open a real test purchase and check the
   brand name in the PayPal window is "Strulovitz - magic of AI". Nir should also
   check his PayPal business profile (name and logo); if it says "Attract Mode",
   change it there, because the buyer may see it.
9. Do NOT run build-three-styles.php, build-categories.php or build-front-page.php
   for this naming work. They rebuild Pages/labels and can create duplicates; that
   happened once (Pages 44-46 were created and deleted). The six Pages 37-42 and
   the label "Attract Mode 🎮" stay.
10. Never commit the Gmail App Password, the PayPal Client ID or Secret, database
    dumps or moodledata. The hand-over carries the database; Git carries the text
    files.

WHAT NOT TO CHANGE
- Do not rename the six Pages or the site-home label "Attract Mode 🎮".
- Do not change the templates or generated files for naming.
- Do not rebuild the three styles.
- Do not turn the general privacy switches back ON; they are OFF by decision:
  messaging, usecomments, enableblogs, enablenotes, enablebadges,
  enablewebservices, enablemobilewebservice.
- Do not remove the Hebrew "do not close the browser" warning from One Coin or
  its payment description.
- Do not touch One Coin, the fee, the meta links, the Gmail settings or the paid
  count except to verify them; they are the payment build and are working.

CURRENT PAYMENT STATE (2026-12-06, after Fable's review)
- One Coin 🔑 course id 11, fee 16.50 ILS, no end date; four meta links (Insert
  Coin, Pieces of Eight, Simulation Vault, Frontiers of Today).
- Payment account id 1; PayPal gateway id 1 ENABLED; environment Live; brand
  name "Strulovitz - magic of AI"; Client ID and Secret stored (not shown).
- Gmail SMTP: smtp.gmail.com:587, TLS; App Password set by Nir; the confirmation
  email was delivered to a working outside mailbox.
- Sign-up is ON: registerauth=email; Cloudflare Managed Challenge on
  /login/signup.php. Password rule: at least 8 characters, with a capital letter,
  a small letter and a number; a symbol is not required.
- Privacy: students cannot see participants or profiles on One Coin and the four
  paid courses. The general switches are OFF (messaging, comments, blogs, notes,
  badges, web services, mobile app); web-service tokens = 0.
- One Coin's page and payment description carry the Hebrew warning: after
  payment, do not close the browser; wait until the site returns and the courses
  open.
- Hand-over "paid" counts One Coin enrolments.
- The test account is kept; the pay-window re-check after the switches is pending.
- The custom Privacy source (site-pages/privacy.md) was updated. The live
  "Privacy" link is Moodle's data privacy summary; the custom page is not live.
- fetch-and-sync ran at 17:00 and every ten minutes; One Coin, the fee and the
  four meta links are unchanged. verify-after-handover.php now checks One Coin,
  not Insert Coin.

MANUAL FIXES
- Paid but not enrolled: in Moodle, open One Coin > Participants > Enrol users,
  choose the buyer, role Student, enrol. The four paid courses open by meta.
- Refund: refund the payment in PayPal; then One Coin > Participants > Unenrol
  the buyer. The four paid courses lose access. Do not delete the account.

REPORT BACK
One short message: the site names, the brand name, the Page IDs 37-42, the
home/switcher checks, the privacy switches, and the email From/subject/body
result. No secrets.
