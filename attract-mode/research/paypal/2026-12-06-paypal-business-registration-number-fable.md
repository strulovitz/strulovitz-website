# PayPal — Business Registration Number — answer from Claude Fable 5.2

date: 2026-12-06
topic: PayPal Israel — business registration number, and Moodle course payments
source: Claude Fable 5.2, pasted by Nir
note: The answer below is saved verbatim. No passwords, keys or other secrets are included.

## ANSWER (verbatim)

Good morning! I checked PayPal's and the Tax Authority's official pages. The short version: don't type anything into that field yet. The number PayPal wants only exists once you are registered as a business (עוסק) with the Israel Tax Authority, and you need that registration anyway before you sell courses.
Answers to the five questions

    What the number is. PayPal calls it "Business Registration Number (BRN or ID, as the case may be)". For a company it is the ח.פ. For a sole proprietor it is your עוסק number, which is the same as your ת.ז number, but it only counts once you are registered as עוסק פטור or עוסק מורשה. PayPal's page does not spell out the sole-proprietor case in those words; that reading comes from a forum copy of PayPal's email to business accounts.

    Is it mandatory. PayPal says merchants "should make sure" the number is in their profile, and your warning says "to avoid account interruptions". PayPal does not publish a deadline or say exactly what gets interrupted, so I can't tell you more than that. The reason they ask is that since 6 July 2026 PayPal operates as a licensed Israeli company and charges 18% VAT on its fees. If you have no registration yet, leave the field empty and never invent a number.

    How to add it. Log in, then open this link, which PayPal itself gives and which gets you back to the screen you couldn't recreate: https://www.paypal.com/businessprofile/settings/info/edit. PayPal does not publish a list of documents for this field. It only says it may ask for digital identity verification and details about your business activity.

    Switching to a personal account. This would not get you to your goal, for three reasons:
        PayPal's developer page says you need a Business account to go live with integrations, and Moodle needs exactly that (a Client ID and Secret).
        PayPal says most business accounts cannot be downgraded; you would have to open a new personal account or ask support. That is from the US help page; I did not find the Israeli version.
        A personal account does not remove the tax registration duty in Israel.

    Sources are in the last section below.

The safe order of steps

    Register as עוסק first. It is free and online at the Tax Authority, and it opens your מע"מ and מס הכנסה files together (ביטוח לאומי is notified automatically if needed). You need your ת.ז and a bank account confirmation (אישור ניהול חשבון), plus a rental contract if the business runs from a rented property. Registration should happen no later than the day you start selling.
    Talk to a יועץ מס once before you submit. Ask these three things:
        Whether selling courses can be עוסק פטור (the 2026 ceiling is ₪122,833 turnover a year), since some occupations must be מורשה regardless of turnover.
        How registering affects any salary or benefits you receive.
        What receipts you must issue to students, because PayPal does not issue them for you.
    Enter your number in PayPal at the link above, and complete any identity check it asks for.
    Connect Moodle (details below), test in sandbox, then make one small real payment and refund it.
    Withdraw to your bank. PayPal only pays out to Israeli bank accounts or cards in shekels.

What it will cost

PayPal's fee for a payment from an Israeli buyer is 4.01% + ₪1.42 including VAT. On a ₪200 course that is about ₪9.44, so you receive about ₪190.56. Check PayPal's fee page for withdrawal fees; I did not verify those.

PayPal is built into Moodle, and buyers enter their card details on PayPal's site, not yours.

    At developer.paypal.com, log in with your business account, go to Apps & Credentials, and copy the Client ID and Secret (sandbox first, live later). Keep the secret private.
    In Moodle: Site administration > Plugins > Payment gateways, enable PayPal.
    Click Payment accounts > Create payment account, then click PayPal next to it, paste the Client ID and Secret, tick Enable and save.
    Site administration > Plugins > Enrolments > Manage enrol plugins: enable Enrolment on payment.
    In the course: Participants > Enrolment methods > Add > Enrolment on payment, then choose the payment account, the price and the currency (ILS).

Students need a Moodle account before they can buy.

Two things I could not verify, so test them:

    Whether an Israeli buyer can pay by credit card without having a PayPal account.
    Your two-computer setup. Both computers must use the same Moodle database, otherwise a payment recorded on one will not exist on the other. Moodle's wwwroot must also be your public Cloudflare https address.

    PayPal Israel FAQ on the new Israeli entity, the BRN and VAT: https://www.paypal.com/il/cshelp/article/israel-legal-entity-migration---frequently-asked-questions-faqs--help1373?locale.x=en_IL
    PayPal Israel User Agreement (account types, shekel-only withdrawal): https://www.paypal.com/il/legalhub/paypal/useragreement-full
    PayPal Israel merchant fees: https://www.paypalobjects.com/marketing/ua/pdf/IL/en/il-en-merchant-fees-13-october-2026.pdf
    PayPal on upgrading and downgrading accounts (US page): https://www.paypal.com/us/cshelp/article/how-do-i-upgrade-or-downgrade-my-paypal-account-help339
    PayPal Developer (Business account needed to go live): https://developer.paypal.com/api/get-started
    Tax Authority, opening an עוסק פטור file online: https://www.gov.il/he/service/request-open-exempt-dealer-via-internet
    Moodle payment gateways: https://docs.moodle.org/503/en/Payment_gateways

My one question: have you already opened a file with the Tax Authority (עוסק פטור or עוסק מורשה), or not yet? If you have, step 3 takes two minutes; if not, we start at step 1.
