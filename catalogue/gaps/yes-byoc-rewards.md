# Gaps: yes-byoc-rewards (YES BANK BYOC (Rewards perk))

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-individual/cards/credit-cards/byoc-credit-card

## Interpretations
- BYOC lets the user pick a Cashback perk (1% on all transactions, max ₹1,000 a cycle) or a Rewards perk (8 points per ₹200, utility cap 600 points a cycle). One record each.
- Cashback perk exclusions: table under footnote (a) (rent, wallet, fuel, government, marketing). The text also names Utility, with no code; not excluded.
- Rewards perk exclusions: the effective-15-June-2026 list (adds insurance, education, railways, toll, ferry, jewellery).

## Not verified / left out
- **Fees**: monthly, not annual. Perk fee ₹99 + taxes a month (Cashback; ₹49 for cards on-boarded before 1 Oct 2023) or ₹49 (Rewards); one-time card material fee (eco ₹249, metal ₹3,499). The schema only has annual/joining, so `fee` is omitted.
- **10% merchant plans** (Silver ₹99, Gold ₹149, Platinum ₹249 a month; max ₹100 per merchant per cycle): the merchants per plan are in https://www.yes.bank.in/pdf?name=byoc_subscription_plan_pdf.pdf; user-specific, not modelled.
- **Rewards point value**: not on the page; the engine counts points as ₹0.
- **Golf**: footnote mentions golf courses but no golf benefit is listed.
- **Networks, forex**: not stated. MITC https://www.yes.bank.in/pdf?name=ybl_mitc_pdf.pdf.

## Left out as one-time or plan-based offers
- Amazon voucher ₹500 on ₹1,000 spend in the first 30 days; ETPrime membership on 1st anniversary.
- 2026-12-03: ₹ per point from redemption_rules.pdf (statement credit used for scoring); published.
