# PayPal — Osek Patur number, merchant fees, and the Moodle membership idea — answer from Claude Fable 5.2

date: 2026-12-06
topic: PayPal Israel — entering the Osek number, merchant fees, and one Moodle payment design
source: Claude Fable 5.2, pasted by Nir
note: The answer below is saved verbatim. No passwords, keys or ID numbers are included. The interface labels at the top of the paste ("Claude Fable 5.2", the fee URL, "Auto") were not part of the answer text.

## ANSWER (verbatim)

Understood: plain text only from now on, no tables, no collapsible sections, no equations.

Good news: since you already opened a file at Ma'am (מע"מ) as Osek Patur (עוסק פטור), you already have the number PayPal is asking for.

WHAT TO ENTER IN PAYPAL

    For an individual Osek, the Osek number is your Teudat Zehut number (9 digits). Copy it from the certificate Ma'am gave you (תעודת עוסק פטור) rather than from memory, so it matches their records exactly.
    Log in to PayPal, then open this address, which is the one PayPal itself gives for this field: https://www.paypal.com/businessprofile/settings/info/edit
    Find "Business registration number", click Add, type the 9 digits and save.
    If PayPal then asks for a document or an identity check, stop and tell me exactly what the screen says. PayPal does not publish a document list for this, so I will not guess.

ABOUT INCOME TAX (מס הכנסה)

That is your Roeh Cheshbon's call and I will not second-guess him. Two small things to ask him next time you talk:

    Whether you also need to register at Bituach Leumi (ביטוח לאומי) as self-employed, and when.
    What receipt (קבלה) you must issue for each 5 dollar payment. PayPal does not issue receipts to your students for you.

THE 5 DOLLAR PRICE: WHERE THE REAL COSTS ARE

With a price this small, PayPal's fees matter more than tax. These numbers are from PayPal Israel's merchant fee page dated 13 October 2026, all including 18 percent VAT.

    Charge in shekels, not dollars. PayPal only pays out to an Israeli bank in shekels, so a dollar balance must be converted, and PayPal takes 2.95 percent on the conversion. I also believe Israeli consumer law requires showing prices to Israeli customers in shekels, but I did not verify that, so ask your accountant.
    Fee per sale at the standard rate is 4.01 percent plus 1.42 ILS. Example with a price of 18 ILS (only an example, pick your own round number): 4.01 percent of 18 is 0.72 ILS, plus 1.42 ILS, so the fee is 2.14 ILS and you keep 15.86 ILS.
    If you charged 5 USD instead, the fee is about 0.55 USD, you keep about 4.45 USD, and then lose about 0.13 USD more on conversion.
    PayPal has a micropayments rate of 5.9 percent plus 0.24 ILS, which you must apply for and PayPal must approve. On 18 ILS that fee is 1.30 ILS, so you keep 16.70 ILS. It is cheaper than the standard rate for any price under about 62 ILS. Once approved it applies to all payments on the account.
    Withdrawals are the biggest trap. The fee table is hard to read in places, but as I read it, a withdrawal to your Israeli bank of less than 1000 ILS costs 9.44 ILS each time, and 1000 ILS or more is free. Do not withdraw after each sale. Let the balance build up; 1000 ILS is roughly 60 to 65 sales.
    If a buyer opens a dispute or chargeback, PayPal may charge you 35.40 ILS, which is more than two sales. If someone asks for their money back, refund them quickly yourself. On a refund you lose only the original fee, about 2.14 ILS.
    Buyers paying from outside Israel cost an extra 1.18 to 2.36 percent.

ONE MOODLE POINT FOR DEEPSEEK

Moodle's built-in payment is per course, not for the whole site. To get "pay once, access everything" with core Moodle only:

    Create one course called something like "Membership" and add the enrolment method "Enrolment on payment" to it, with your price in ILS and enrolment duration left unlimited.
    In every other course, add the enrolment method "Course meta link" pointing to the Membership course. Anyone who pays for Membership is then enrolled automatically in all linked courses.
    ILS should appear in the currency list of the PayPal gateway. If it does not, tell me.

One wording suggestion: instead of promising access "forever", write "for as long as the site operates". The site runs from home computers, and a literal "forever" is a promise you cannot guarantee.

NEXT STEP

Enter the number in PayPal (steps 1 to 3 at the top) and tell me whether the warning disappears or what it asks for next. After that we do the Client ID and Secret for Moodle, in sandbox first.

SOURCES

PayPal Israel fees for merchants: https://www.paypalobjects.com/marketing/ua/pdf/IL/en/il-en-merchant-fees-13-october-2026.pdf
PayPal Israel FAQ on the business registration number and VAT: https://www.paypal.com/il/cshelp/article/israel-legal-entity-migration---frequently-asked-questions-faqs--help1373?locale.x=en_IL
PayPal Israel User Agreement (withdrawal in shekels only): https://www.paypal.com/il/legalhub/paypal/useragreement-full
