# Gaps: yes-anq-phi (YES BANK Anq Phi (closed to new applicants))

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-individual/cards/credit-cards/anq-phi-credit-card

## Interpretations
- No longer accepting applications; existing cards stay.
- Travel MCC range 3000–3350 and hotel range 3501–3999 expanded into individual codes.
- "Uncapped Rewards": no caps.
- Excluded MCCs copied from footnote (d). Rent (6513) is listed there with "Maximum of 5 transactions in rolling 30 days"; treated as excluded.
- 4 points per ₹200 "on other Select categories" → default rule.
- No joining fee; renewal ₹499 waived on ₹1,20,000 spend in the year before renewal.

## Not verified / left out
- **point_value_inr**: not on the page. One-pager https://www.yes.bank.in/pdf?name=yb_yes_bank_anq_phi_credit_card_one_pager.pdf.
- **Networks**: "MCCs defined by Mastercard" hints at Mastercard, not stated outright.
- **Forex**: not on the page.
- Utility/telecom bills and EMI are excluded by name; only 4900 has a code.
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=ybl_fintech_mitc_2024.pdf; not modelled.
- 2026-12-03: ₹ per point from redemption_rules.pdf (statement credit used for scoring); published.
