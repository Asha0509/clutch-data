# Gaps: yes-prosperity-cashback-plus (YES BANK Prosperity Cashback Plus)

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-individual/cards/credit-cards/yes-prosperity-cashback-plus-credit-card

## Interpretations
- Closed to new customers; existing cards are reissued, so the record stays.
- 5% on movies and grocery (MCC lists from the page) for payments "greater than INR 500" → `min_txn_inr` 500 (a ₹500 payment exactly gets 5% here). Below ₹500 the page gives 0.75%, which the default rule already pays.
- The ₹100/cycle cap on 5% → over_cap `base` (the page's own sub-₹500 rate).
- Utilities (4900): 0.75%, capped ₹750 a cycle.
- Excluded MCCs = the table under footnote (b) (rent, wallet, fuel, government, marketing).

## Not verified / left out
- **5% on utility bills with Auto Pay** (cap ₹100/cycle): needs a standing instruction; the engine can't see it, so utilities earn the base rate.
- **No cashback once utility spend passes ₹15,000 in a cycle**: not expressible.
- **Footnote (a) MCC list** (4111, 4121, 4131, 4900, 5411, 6300, education, 4784, 5499): the page doesn't show which feature it belongs to; not used.
- **Fee waiver**: fee ₹1,499 + taxes; no waiver stated on the page.
- **Networks**: not stated.
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=ybl_mitc_pdf.pdf; not modelled.

## Left out as one-time or plan-based offers
- Welcome cashback ₹250 on ₹2,500 spend in the first 30 days.
