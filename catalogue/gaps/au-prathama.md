# au-prathama: gaps and interpretations (verified 2026-12-03)

**Site access:** au.bank.in HTML pages sit behind a Cloudflare challenge for automated clients, so the
product page was read by a person in their browser on 2026-12-03 (text saved in `manual/au/pages.json` and
`snapshots/text/`). Everything else comes from AU PDFs.

Sources used:
- Product page (read in a browser, 2026-12-03): https://www.au.bank.in/personal-banking/credit-cards/prathama-credit-card
- MITC with schedule of charges, last updated 1 Dec 2026: https://www.au.bank.in/credit-cards/mitc(with-schedule-of-charges).pdf (fees, waivers, fuel waiver, forex, fair-usage fees)
- Key Fact Statement v1.9 / Schedule of charges, updated 2 Nov 2026: https://www.au.bank.in/pdf/credit-card/Schedule-of-Charges-CC.pdf (same tables, joining-fee heading)
- Cardmember Agreement, 16 May 2026: https://www.au.bank.in/pdf/credit-card/credit-card-member-agreement.pdf (reward caps and general reward rules)
- Reward points revision (point value), 5 Jul 2023: https://www.au.bank.in/ausfb-reward-points-ausfb-credit-card-reward-points-usage-tnc_2ndjune23.pdf

## Gaps (not modelled)
- **Contactless**: the page says 2 points per ₹100 on contactless (Tap & Pay) even before ₹5,000; contactless can't be told apart from other in-store payments, so not modelled.
- **Recurring setup bonus**: 500 points per successful recurring transaction set-up. Not modelled.
- **Spends before ₹5,000**: CMA 22.5.2 says 2 points per ₹100 "after crossing cumulative spends criteria of Rs. 5000 in a statement cycle". Modelled as `min_cycle_spend_inr: 5000`, which means the engine may also credit the first ₹5,000; the bank likely doesn't.
- **Utility rule MCCs**: CMA gives "Utility & Telecom" in words; codes 4812, 4814, 4899, 4900 are AU's own mapping from the ixigo and AU CA reward T&Cs.
- **Press release extras** (contactless/everyday points, milestone incentives, standing-instruction bonus): no numbers. Left out.
- **Rent/education/BBPS/fuel/EMI exclusions**: category only (CMA), so no MCC exclusions.
- **Point value** (stored as `vouchers: 0.2`): AU's 2023 revision sets ₹0.20 a point for gift cards/vouchers for all AU cards (https://www.au.bank.in/ausfb-reward-points-ausfb-credit-card-reward-points-usage-tnc_2ndjune23.pdf). Other routes (flights, hotels, statement) have no stated value. Redemption fee ₹99 + GST.
- **Education fee**: 1% (min ₹99) only on education paid through third-party apps (CRED, PhonePe, Paytm...); direct school/college payments are free. The schema can't tell the channel apart, so it's left out.
- **Fuel fair-usage fee**: also triggers when a single fuel payment exceeds ₹10,000 (w.e.f. 1 Jul 2026); only the ₹25,000 monthly aggregate trigger is modelled.
- **Transport fee**: threshold is the lower of 50% of the credit limit or ₹25,000; only ₹25,000 is modelled. IRCTC and "marquee travel partners" are exempt.
- **Network**: no AU PDF names the network for this card (documents only say "Visa/RuPay" for AU cards in general). `networks` is empty.

## Interpretations
- **Page**: confirms fee ₹100, waiver ₹75,000, no welcome benefit, fuel waiver up to ₹100 a cycle.
- **Fees**: MITC table "Annual/Renewal Fee"; the KFS puts the same table under both the joining-fee and annual-fee headings, so joining = annual. Waiver spend is the MITC "2nd Year onwards" condition (retail spends only).
- **Utility fair-usage fee**: "1% charge on aggregate utility spends exceeding the condition" (over ₹50,000 a calendar month) is modelled as `basis: excess`, because the same table words the fuel and transport rules as "1% charge on entire aggregate ... spends" when the fee is on the whole amount.
- **Fuel waiver**: MITC: 1% for ₹400 to ₹5,000 transactions, capped per "statement month" (stored as `max_per_cycle_inr`). GST on the surcharge is not refunded.
