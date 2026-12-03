# Gaps: yes-novio-rupay (YES BANK novio RuPay (virtual))

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-individual/cards/credit-cards/novio-rupay-credit-card

## Interpretations
- Only for existing novio Mastercard holders.
- The engine can't tell which UPI app was used, so UPI above ₹2,000 uses the other-apps rate (5 coins per ₹100), not 10 in the novio app.
- POS/e-com 5 coins per ₹100 → default rule limited to in_store/online.
- UPI ₹2,000 or less: 3 coins per ₹100 only in the novio app (travel or UPI); no rate for other apps, so nothing matches.
- Milestones: 5,000 coins on ₹1.5L a year, additional 15,000 on ₹4L a year (value_inr null).

## Not verified / left out
- **Coin ₹ value**: not on the page (engine counts coins as ₹0).
- **Fees**: Nil (page says "Zero"/"Nil", no digit), `fee` omitted.
- No lounge (FAQ says so).
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=ybl_mitc_pdf.pdf; not modelled.

## Left out as one-time or plan-based offers
- 2,500 coins on ₹25k spend in the first 30 days.
