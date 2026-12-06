# PayPal hub, price, receipts and end-to-end test plan — answer from Claude Fable 5.2

date: 2026-12-06
topic: Accept the hub, price in ILS, receipts, and the PayPal + Moodle test plan
source: Claude Fable 5.2, pasted by Nir
note: The answer below is saved verbatim. No passwords, keys or ID numbers are included.

## ANSWER (verbatim)

The mechanism can work end to end, and you can test it this week without waiting for any sales. Below are the decisions first, then the test plan.

ANSWER TO DEEPSEEK: ACCEPT THE HUB, NO PLUGIN

DeepSeek read it correctly. The hub was never circular: the four courses each link to Membership, and Membership links to nothing.

    In each of the four courses, put the "Pay once, open all four" link in the course summary, pointing to /enrol/index.php?id=(Membership course id). DeepSeek, please check on our Moodle version that a logged-in, not-enrolled visitor actually sees that summary on the enrolment page.
    The meta link should enrol the student in all four right after payment. We confirm that in the sandbox test.

THE PRICE

Dollars are technically possible, but I recommend shekels. Set Moodle to 16.50 ILS. The Bank of Israel rate on 4 December 2026 was 3.291, so 5 dollars is 16.46 ILS.

    Your side: the fee is 2.08 ILS (4.01 percent of 16.50 is 0.66, plus 1.42), so you keep 14.42 ILS. Charging in USD you would keep about 14.21 ILS after conversion, so the difference to you is small.
    The buyer's side: an Israeli with a shekel card pays conversion charges on a dollar price, so shekels are cleaner for them.
    Your texts: keep "5 dollars" and add "(16.50 ILS)" next to it. I believe Israeli consumer law wants a shekel price shown to Israeli customers; I did not verify this.

MICROPAYMENTS

You may be right. PayPal's Israeli fee document does list a micropayments rate, but only "subject to application and pre-approval", and I cannot verify that they approve Israeli accounts. It does not block anything: the standard rate works without it, and the difference is about 0.8 ILS per sale.

YOUR ID NUMBER

Fair enough, you know your own number. But please delete it from the text before DeepSeek saves this conversation to GitHub, especially if the repository is public. The same goes for the PayPal Secret later: it must never be in GitHub.

THE RECEIPT

There are two different things here.

    The customer's confirmation is automatic: PayPal emails every buyer a payment confirmation. DeepSeek can check whether "Enrolment on payment" in our version also has a welcome message setting.
    The legal receipt (קבלה) cannot be a home-made Moodle email. The bookkeeping rules require a sequential number, your name and Osek number, the date, the payer's name, the amount and what it was for. A receipt sent by email must also carry a secure electronic signature, and you need the customer's consent and a notice to the tax assessing officer first. The first list is from the text of the rules; the email conditions are from guides that cite them.

Your options:

    Ask your CPA one question: under section 2א of the bookkeeping rules, can you, as Osek Patur, keep a daily takings book (ספר פדיון יומי) instead of individual receipts? If yes, this may remove most of the receipt problem. He is the one who has to stand behind your books, which is why I want his answer.
    Use registered receipt software and issue each receipt by hand when PayPal emails you about a payment, about a minute per sale. Slate advertises free unlimited receipts for Osek Patur. That is their claim; check that it appears in the Tax Authority's software registry.
    Fully automatic: one review says EZcount's entry plan issues a document after each PayPal payment, for about 21 to 24 ILS a month. That is more than one sale earns you.

I recommend option 2 for now, and automation only if sales justify it.

END-TO-END TEST PLAN

    PayPal: enter the business registration number at https://www.paypal.com/businessprofile/settings/info/edit
    Sandbox credentials: at developer.paypal.com, go to Apps and Credentials and copy the Sandbox Client ID and Secret. Under Testing Tools, Sandbox Accounts, make one business and one personal test account, both with country Israel if offered.
    Moodle gateway: enable the PayPal gateway and create a payment account. Paste the sandbox Client ID and Secret, set the environment to Sandbox and enable it.
    Courses: create the Membership course with "Enrolment on payment" at 16.50 ILS and unlimited duration. Add "Course meta link" to Membership in each of the four courses.
    Sandbox test: create a new Moodle student and pay with the sandbox personal account. Check that the student is in all five courses.
    Closed-window test: repeat, but close the browser right after paying. As far as I know the core gateway finishes enrolment only when the buyer's browser returns to Moodle, so a payment without enrolment is possible. The fix is to enrol that student manually in Membership.
    Go live: swap in the Live Client ID and Secret and set the environment to Live.
    Real payment: you cannot pay yourself, so ask your girlfriend to buy with her own card or PayPal. Check the enrolment, the PayPal email she gets, and your balance (should be 14.42 ILS).
    Receipt: issue the receipt for that payment.
    Refund test (optional): refund her from PayPal. You lose the 2.08 ILS fee. I expect Moodle will not unenrol her automatically; DeepSeek, please check.
    Withdrawal test (optional): as I read the fee table, a withdrawal under 1000 ILS costs 9.44 ILS, so only about 5 ILS would arrive, and I do not know if there is a minimum. You can instead spend the PayPal balance online.

"Forever" is your call.

SOURCES

PayPal Israel merchant fees: https://www.paypalobjects.com/marketing/ua/pdf/IL/en/il-en-merchant-fees-13-october-2026.pdf
Bank of Israel dollar rate: https://www.boi.org.il/en/economic-roles/financial-markets/exchange-rates/usdollar/
Bookkeeping rules, text (sections 2א and 5): https://www.giluy-naot.org.il/laws/%D7%94%D7%95%D7%A8%D7%90%D7%95%D7%AA-%D7%9E%D7%A1-%D7%94%D7%9B%D7%A0%D7%A1%D7%94-(%D7%A0%D7%99%D7%94%D7%95%D7%9C-%D7%A4%D7%A0%D7%A7%D7%A1%D7%99-%D7%97%D7%A9%D7%91%D7%95%D7%A0%D7%95%D7%AA)
Guide on paper versus digital receipts: https://bookedup.co.il/guides/kabala-digitalit-o-pinkas-kabalot-ma-hachok-omer
Slate: https://www.slate.co.il/osek-patur-receipt
Review of receipt software (EZcount pricing): https://softwarecompare.co.il/blog/%D7%AA%D7%95%D7%9B%D7%A0%D7%94-%D7%9C%D7%94%D7%A4%D7%A7%D7%AA-%D7%A7%D7%91%D7%9C%D7%95%D7%AA-%D7%A2%D7%95%D7%A1%D7%A7-%D7%A4%D7%98%D7%95%D7%A8/
Moodle payment gateways: https://docs.moodle.org/503/en/Payment_gateways
