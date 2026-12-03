# Gaps: yes-rupay (YES BANK RuPay Credit Card (virtual))

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-individual/cards/credit-cards/rupay-credit-card

## Interpretations
- Rules shown are the ones **effective 15 June 2026** (the page also lists the earlier version).
- Virtual-only card for existing YES Visa/Mastercard holders. Default rule = 2 points per ₹200 on online spends (channels `online`).
- UPI payments of ₹2,000 or less: the page states no rate, so nothing matches and they earn ₹0 (conservative).
- 5,000-point monthly cap is footnote (a) on the UPI rate; modelled as a calendar-month cap on the UPI rule.
- Excluded MCCs copied from the page's table, including 6011 (cash).

## Not verified / left out
- **point_value_inr**: not on the page (the engine counts these points as ₹0 until filled). Redemption values are in https://www.yes.bank.in/pdf?name=redemption_rules.pdf.
- **Utility points**: capped at 150 points a cycle (MCC 4900), but the page gives no utility earn rate; not modelled.
- **Forex markup**: page only gives the pre-15 June 2026 rate (2.75%); current rate is in the MITC https://www.yes.bank.in/pdf?name=ybl_mitc_pdf.pdf.
- **Fees**: page says "Zero First Year / Renewal Membership Fee" (lifetime free) but no digit 0, so `fee` is omitted (validator). Add `fee.annual_inr`/`fee.joining_inr` = 0 via catalogue/reviewed_numbers.json if wanted.
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=ybl_mitc_pdf.pdf; not modelled.
- User guide https://www.yes.bank.in/pdf?name=ybl_rupay_credit_card_usage_guide.pdf not read.
- 2026-12-03: ₹ per point from redemption_rules.pdf (statement credit used for scoring); published.
