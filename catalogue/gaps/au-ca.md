# au-ca: gaps and interpretations (verified 2026-12-03)

**Site access:** au.bank.in HTML pages sit behind a Cloudflare challenge for automated clients, so the
product page was read by a person in their browser on 2026-12-03 (text saved in `manual/au/pages.json` and
`snapshots/text/`). Everything else comes from AU PDFs.

Sources used:
- Product page (read in a browser, 2026-12-03): https://www.au.bank.in/personal-banking/credit-cards/ca-credit-card
- MITC with schedule of charges, last updated 1 Dec 2026: https://www.au.bank.in/credit-cards/mitc(with-schedule-of-charges).pdf (fees, waivers, fuel waiver, forex, fair-usage fees)
- Key Fact Statement v1.9 / Schedule of charges, updated 2 Nov 2026: https://www.au.bank.in/pdf/credit-card/Schedule-of-Charges-CC.pdf (same tables, joining-fee heading)
- Cardmember Agreement, 16 May 2026: https://www.au.bank.in/pdf/credit-card/credit-card-member-agreement.pdf (reward caps and general reward rules)
- AU CA reward points T&C, 6 Mar 2026: https://www.au.bank.in/pdf/ca-credit-card/AU-CA-Credit-Card-Reward-Points-Terms-and-Conditions.pdf
- Reward points revision (point value): https://www.au.bank.in/ausfb-reward-points-ausfb-credit-card-reward-points-usage-tnc_2ndjune23.pdf

## Gaps (not modelled)
- **OTA bookings**: 4722/4723 earn 8x only for airline and hotel bookings, not bus/train/cab. The engine can't tell these apart.
- **9311 conflict**: the T&C lists 9311 both under "Tax Payments" (8 points per ₹100) and in the Education & Govt exclusion list. The specific tax line was followed: 9311 is in the 8x rule and left out of `reward_excluded_mcc`.
- **BBPS on AU 0101** earns nothing; not an MCC.
- **Lounge**: the lounge T&C says spend-based domestic access applies to CA & CS from 1 Oct 2026, but no visit count is published in a PDF.
- **Zero processing fee** on Xpress EMI; 1.99% a month interest. Not modelled.
- **Network**: not named in any AU PDF; `networks` empty.
- **Education fee / fuel single-txn trigger / transport limit-based threshold**: see the general notes in the other AU gap files; same simplifications.

## Interpretations
- **Lounge**: 2 domestic airport visits a quarter (page); stored without a spend condition.
- **Air accident cover**: up to ₹50 lakh (page).
- **Fees**: MITC table "Annual/Renewal Fee"; the KFS puts the same table under both the joining-fee and annual-fee headings, so joining = annual. Waiver spend is the MITC "2nd Year onwards" condition (retail spends only).
- **Utility fair-usage fee**: "1% charge on aggregate utility spends exceeding the condition" (over ₹50,000 a calendar month) is modelled as `basis: excess`, because the same table words the fuel and transport rules as "1% charge on entire aggregate ... spends" when the fee is on the whole amount.
- **Fuel waiver**: MITC: 1% for ₹400 to ₹5,000 transactions, capped per "statement month" (stored as `max_per_cycle_inr`). GST on the surcharge is not refunded.
- **Airline MCC ranges** ("3010-18", "3020-32", "3047-52", "3075-79", "3180-84") were expanded to every code in the range.
- **Caps**: 25,000 points per statement cycle (CMA 22.5, "AU CA Cards"), applied to all rules except utility/telecom, which has the 100-points-a-payment cap (CMA 22.5.1).
- **Point value**: ₹0.20 for vouchers (2023 revision, all AU variants).
