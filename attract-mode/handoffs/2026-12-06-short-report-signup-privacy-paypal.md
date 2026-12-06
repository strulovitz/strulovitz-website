SHORT REPORT -- SIGN-UP, PRIVACY, PAYPAL -- 2026-12-06
from: laptop-linux (deb-server), serving
for: Fable review before the first real purchase
repo: github.com/strulovitz/strulovitz-website, folder attract-mode/

NO SECRETS
No password, App Password, PayPal Client ID/Secret, test password or personal
email address is in this file.

1. SIGN-UP
- Moodle email self-registration is ON: registerauth=email; auth=email.
- Sign-up page: https://www.strulovitz.org/login/signup.php returns HTTP 200.
- Fields: username, password, email, email2, firstname, lastname; city and country
  are optional. No adult tick box and no age check.
- Password rule: at least 8 characters, with a capital letter, a small letter and
  a number; a symbol is not required.
- The Hebrew instructions are in Moodle's auth_instructions field (the text Nir
  gave).
- No reCAPTCHA (auth_email/recaptcha=0). Cloudflare has a custom rule
  "Moodle sign-up challenge" on /login/signup.php with action Managed Challenge;
  it is deployed (Custom rules 1/5).
- Confirmation email: Moodle sends its normal confirmation email. It was
  delivered to a working outside mailbox (Mail.ru), and the link was clicked; the
  test account became confirmed. Subject: "סטרולוביץ - קסם ה AI: אישור חשבון";
  body names the site "סטרולוביץ - קסם ה AI". No Attract Mode. The sender display
  name uses the Moodle support user and the site short name.
- Note: the test account was created by the agent earlier, not by submitting the
  sign-up form. The sign-up form itself has not yet been submitted by a real
  person. The parents' real sign-up is the final test of the form and Cloudflare.
- A normal "new device login" notice was sent; that is a standard Moodle notice,
  not a problem.

2. PRIVACY
- D53 on One Coin and the four paid courses: the student role is PROHIBITED
  (permission -1000) from moodle/course:viewparticipants and
  moodle/user:viewdetails on courses 3, 6, 8, 10 and 11. A buyer cannot see the
  participants list or other profiles there.
- profilesforenrolledusersonly=1 (profiles only for enrolled users).
- The only forums in those five courses are the default Announcements / news
  forums; there are no student discussion forums.
- The general site privacy switches are now OFF (2026-12-06, after Fable's review):
  messaging=0, usecomments=0, enableblogs=0, enablenotes=0, enablebadges=0,
  enablewebservices=0, enablemobilewebservice=0.
- Web-service tokens: 0 (nothing of ours used them).
- The custom Privacy source (site-pages/privacy.md) was updated to match. The live
  "Privacy" link is Moodle's data privacy summary page; the custom page is not
  live yet.
- allowaccountssameemail=0 (Moodle rejects duplicate email addresses).

3. PAYPAL
- PayPal account type: Business. The account eligibility page shows
  "Go live - Manage live apps and process live transactions" allowed (green) for
  Business. The yellow "not all features" banner is an eligibility note; extra
  features (for example the Invoicing API) are not used.
- A new, separate Live REST app was created for this website only:
  "Strulovitz - magic of AI". The old one-year-old app was not used.
- Moodle: the PayPal gateway is ENABLED; environment Live; brand name
  "Strulovitz - magic of AI"; payment account name "Strulovitz - magic of AI";
  the Client ID and Secret are stored (not shown here).
- One Coin course id 11: fee 16.50 ILS, no end date (enrolperiod 0); one meta
  link from each of Insert Coin, Pieces of Eight, Simulation Vault and Frontiers
  of Today to One Coin.
- The buyer's PayPal window was opened and checked: it shows the yellow "PayPal"
  button and the black "Debit or Credit Card" button. The card option opens the
  PayPal card form: Email, Card number, Expires, CSC, Billing address (the
  country must be changed from the default US to Israel), first/last name, ZIP,
  mobile, "you confirm you're 18 or older", and "Pay ₪16.50". No card details
  were entered and no payment was made.
- The One Coin page and the payment description now carry the Hebrew warning:
  after payment, do not close the browser; wait until the site returns and the
  courses open.
- The price shown is 16.50 ILS; the public text is "5 דולר (16.50 ₪)".
- The real purchase by another person has not been done yet.

4. NAMING
- The website is Strulovitz - magic of AI (סטרולוביץ - קסם ה AI). Attract Mode is
  one section/project inside it. User-visible emails and the PayPal brand name
  use the website name, not Attract Mode. Internal folder/Page/label names may
  stay. The six style Pages 37-42 and the site-home block "Attract Mode" (the
  section) are unchanged.

5. WHAT REMAINS
- The pay-window re-check after turning the switches off: pending. The test
  account is kept; it has no paid access.
- The real sign-up form by a person (parents) and the 16.50 ILS purchase.
- The hand-over to the desktop and the check there.
- The paper receipt after the payment.
- This report is for Fable's review before the parents pay.

6. SYNC AND VERIFY
- fetch-and-sync ran at 17:00 and every ten minutes; One Coin id 11, the 16.50
  ILS fee and the four meta links are unchanged after the sync.
- verify-after-handover.php was corrected to check the four paid courses against
  One Coin, not Insert Coin.

7. MANUAL FIXES (one line each)
- Paid but not enrolled: in Moodle, open One Coin > Participants > Enrol users,
  choose the buyer, role Student, enrol. The four paid courses open by meta.
- Refund: refund the payment in PayPal; then One Coin > Participants > Unenrol
  the buyer. The four paid courses lose access. Do not delete the account.

END
