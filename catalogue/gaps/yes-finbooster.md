# Gaps: yes-finbooster (YES BANK FinBooster (BankBazaar))

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-individual/cards/credit-cards/finbooster-card

## Interpretations
- Rules shown are the ones **effective 15 June 2026** (the page also lists the earlier version).
- "Online Dining" 10 points per ₹200 on MCC 5262, 5499, 5814 + channel online; "Online grocery / Apparel" 6 points per ₹200 on MCC 5411, 5812, 5699, 5964 + channel online; 2 points per ₹200 on other retail spends (default).
- MCC 5964 is in both the 6-point list and the marketing exclusion table; the exclusion wins in the engine.
- Lifetime free ("Zero First Year / Renewal Membership Fee"); no digit 0, so `fee` omitted.

## Not verified / left out
- **point_value_inr**: not on the page (the engine counts these points as ₹0 until filled). Redemption values are in https://www.yes.bank.in/pdf?name=redemption_rules.pdf.
- **Networks**: page mentions MasterCard SecureCode but defines MCCs "as defined by VISA"; left empty.
- **Forex**: not on the page.
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=ybl_fintech_mitc_2024.pdf; not modelled.
- 2026-12-03: ₹ per point from redemption_rules.pdf (statement credit used for scoring); published.
