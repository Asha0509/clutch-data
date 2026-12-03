# Gaps: yes-first-preferred (YES BANK YES FIRST Preferred)

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-first/cards/credit-card/yes-first-preferred-credit-card

## Interpretations
- 40 points per ₹200 online (cap 1 lakh points a cycle) → online rule; 16 per ₹200 "Other spends" → default.
- Exclusions copied by code, including the page's "Utilities & Services" list. The list contains "823" (3 digits, a typo on the page, probably 0823); left out.
- Domestic lounge unlimited, needs ₹1L spend in the previous calendar quarter → `unlock_spend_inr` 100000.
- Joining fee waived on ₹50,000 spend within three months of set-up (not modelled; `waiver_spend_inr` = renewal ₹2,50,000).

## Not verified / left out
- **point_value_inr**: not on the page (the engine counts these points as ₹0 until filled). Redemption values are in https://www.yes.bank.in/pdf?name=redemption_rules.pdf.
- **Networks**: page mentions both Mastercard SecureCode and Verified by VISA.
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=ybl_mitc_pdf.pdf; not modelled.
- 2026-12-03: ₹ per point from redemption_rules.pdf (statement credit used for scoring); published.
