# Gaps: yes-uni-rupay (YES BANK Uni RuPay (virtual))

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-individual/cards/credit-cards/uni-rupay-credit-card

## Interpretations
- "Unlimited 1% Reward points (issued as Uni coins) on all transactions" → rate_pct 1, assuming coins are worth 1% of spend. The RuPay page also says "1 Reward on every 1 Rupee" and "Upto 5 Rewards on every 1 Rupee on Uni Rewards Store"; the coin's ₹ value isn't stated.
- No coins on international transactions → default rule limited to `international: false`.
- Excluded MCCs copied as listed (including 5540, as written on the page).
- Fuel waiver: transactions up to ₹7,500, max ₹500 a cycle.
- Only for existing Uni cardholders. "No Annual Membership fee" / "Zero Joining fees" have no digit, so `fee` is omitted.

## Not verified / left out
- **Uni coin ₹ value / redemption**: not on the page.
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=ybl_fintech_mitc_2024.pdf; not modelled.
