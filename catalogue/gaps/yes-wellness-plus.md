# Gaps: yes-wellness-plus (YES BANK Wellness Plus)

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-individual/cards/credit-cards/wellness-plus-cards

## Interpretations
- Rules shown are the ones **effective 15 June 2026** (the page also lists the earlier version).
- Pharmacy rate on MCC 5912 (the page's own code). Utilities (4900) earn the other-category rate, capped at 300 points a cycle.
- 2 domestic lounge visits a quarter (primary); 12 fitness sessions a month; annual health check-up (31 parameters).

## Not verified / left out
- **point_value_inr**: not on the page (the engine counts these points as ₹0 until filled). Redemption values are in https://www.yes.bank.in/pdf?name=redemption_rules.pdf.
- **Networks**: not stated ("as defined by Mastercard under Pharmacy" hints at Mastercard).
- **Forex**: not on the page.
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=ybl_mitc_pdf.pdf; not modelled.

## Left out as one-time or plan-based offers
- Amazon voucher ₹500 on ₹1,000 spend in the first 30 days (apply-link offer).
- 2026-12-03: ₹ per point from redemption_rules.pdf (statement credit used for scoring); published.
