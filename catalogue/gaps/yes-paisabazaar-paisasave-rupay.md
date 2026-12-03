# Gaps: yes-paisabazaar-paisasave-rupay (YES BANK Paisabazaar PaisaSave RuPay (virtual))

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-individual/cards/credit-cards/paisabazaar-rupay-credit-card

## Interpretations
- Cashback is credited as points: 12 points per ₹200 (6%) on the page's dining/travel MCCs, 2 per ₹200 (1%) otherwise; 1 RP = INR 1 (statement credit, no fee).
- "Rewards are capped at 3000 per statement cycle, beyond which base reward points will continue" → 3,000-point cap on the 6% rule, over_cap `base`.
- Excluded MCCs copied from footnote (c).
- 6% only on non-UPI dining/travel (channels in_store/online); UPI above ₹2,000 earns 1%; UPI below ₹2,000 earns nothing (default rule is limited to in_store/online so UPI under ₹2,000 matches no rule).
- Only for existing PaisaSave cardholders. Fees: "No Joining Fee, No Renewal Fee" (no digit 0 on the page, so `fee` omitted).

## Not verified / left out
- **Fuel waiver range/cap**: only "1% Waiver on Fuel Surcharge" on the page.
- **Forex, lounge**: not on the page.
- **Networks**: RuPay (virtual).
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=ybl_fintech_mitc_2024.pdf (co-brand MITC); not modelled.
