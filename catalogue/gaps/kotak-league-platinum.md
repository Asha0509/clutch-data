# kotak-league-platinum: gaps and interpretations (verified 2026-12-01)

Sources used (all kotak.bank.in, which kotak.com now redirects to):
- Product page: https://www.kotak.bank.in/en/personal-banking/cards/credit-cards/league-platinum-card.html
- FAQs: https://www.kotak.bank.in/en/personal-banking/cards/credit-cards/league-platinum-card/league-platinum-card-faqs.html
- KFS (version KFSLP04062026): https://www.kotak.bank.in/content/dam/Kotak/files/key-fact-statement/key-fact-statement-kfs-league-platinum.pdf
- MCC list (w.e.f. 1 Jun 2025, all Kotak cards): https://www.kotak.bank.in/content/dam/Kotak/gsfcfiles/credit-cards/list-of-mccs-with-respect-to-revised-fees-and-rewards_june_01_2025.pdf

## Gaps (not modelled)
1. **Networks**: no official page names the network(s) for this card. `networks: []`.
2. **Milestone**: "Spend ₹1,25,000 every 6 months, get 4 PVR tickets or 10,000 reward points". The schema has no half-year period, so it's left out. No rupee value is stated (PVR tickets capped at ₹400 each).
3. **8 points per ₹150 on all eligible spends once you pass ₹2 lakh in a card anniversary year**: the schema can't express an annual spend threshold, so it's left out. The engine will under-count (4 instead of 8) past ₹2 lakh.
4. **Special categories "Electric Sales" and "Durable Goods"**: the bank gives no MCCs for them. "Durable Goods" is MCC 5099, which is on Kotak's own B2B exclusion list, so it isn't added. "Electric Sales" has no exact MCC title, so it isn't added either. Spends there will show 4 points instead of 8.
5. **Fuel waiver cap**: ₹3,500 per anniversary year. The schema only has a per-cycle cap, so `max_per_cycle_inr` is omitted.
6. **Threshold fees left out**: the KFS says "1% fee on cumulative ... spends exceeding ₹X per statement cycle" but doesn't say whether the fee applies to the whole total or only the excess (`basis`):
   - wallet loads (6540) over ₹10,000
   - fuel (5172, 5541, 5542, 5983) over ₹25,000
   - online skill-based gaming (5816) over ₹10,000
   - utilities (4900, 4814, 4899) over ₹35,000. The rate is also unreadable here: the KFS text shows "% fee" with no digit.
7. **Education fee**: 1% on education payments made through third-party apps. This depends on the channel, not just the MCC, so it's left out.
8. **Railway surcharge waiver** (1.8% IRCTC / 2.5% counters, ₹500 a year) isn't modelled. Railway spends earn no points (4011, 4112 excluded).
9. **Joining fee**: shown as "₹499/Nil" because there's a lifetime-free variant. The record uses ₹499, from the KFS.
10. No minimum transaction amount is stated, so `min_txn_inr` is omitted.

## Interpretations
- **Utility/telecom (4812, 4814, 4899, 4900)**: these earn points only on the first ₹35,000 of utility spend per statement cycle. Modelled exactly as a spend cap (`limit_spend_inr: 35000`); spend above it earns the base rate.
- **reward_excluded_mcc**: the union of the card's FAQ list and section 2 of the Kotak MCC PDF (including the B2B, agricultural and contractor codes, 4111 and 4784, and 9211). Codes are copied as listed. Utility codes are left out because they're threshold-based (see above).
- **milestone_excluded_mcc**: section 2 of the MCC PDF, minus utility. The record has no milestone (see gap 2), but the list is kept for when one is added.
- **Special-category MCCs**: 4722 (Travel Agencies and Tour Operators), 4723 (Package Tour Operators), 4511 (Airlines, Air Carriers) and 5311 (Department Stores). These are standard network MCC titles that match the bank's wording. The bank doesn't list codes. Individual airline MCCs (3000–3350) aren't added.
- **point_value_inr**: the FAQ gives ₹0.10 per point for flights, hotels, vouchers, merchandise and recharge (stored as `vouchers`) and ₹0.07 for cashback against the statement (stored as `statement_credit`, minimum 2,000 points).
- **Rent fee**: "1% fee on transaction amount" (KFS), on MCC 6513.
- The forex markup (3.5%) comes from the KFS. The fuel surcharge waiver (1% on ₹500–4,000) comes from the FAQ and KFS.

## Re-check, networks and benefits, 2026-12-03
- **Re-checked; nothing changed.** These still match: the KFS (still version KFSLP04062026), the FAQ and the product page (earn rates, special categories, the ₹35,000 utility cap, exclusions, ₹499 fee and ₹50,000 waiver, 3.5% forex, fuel waiver ₹500–4,000 capped at ₹3,500 a year, ₹0.10 and ₹0.07 point values). Existing `verified_at` dates are unchanged.
- **Networks set to `["rupay"]`, replacing gap 1.** The product page, FAQ and KFS still don't name a network. The only official mention is Kotak's own article "Best Credit Cards in India 2025" (`/en/stories-in-focus/...`), which names the "Kotak League Platinum RuPay Credit Card", so it's added to `sources`. That article lists the annual fee as "₹1,499 + GST", which contradicts the KFS and product page (₹499), so it isn't used for any number. No official page confirms a Visa variant: a search snippet claimed the FAQ says "VISA Platinum", but today's FAQ text doesn't contain that, so Visa is not added.
- **Benefits added (3):**
  - movies: up to 8 PVR tickets a year (product page). The bank's wording is "Spend ₹1,25,000 every 6 months, get 4 free PVR tickets or 10,000 points; maximum 8 free PVR tickets every year". The schema has no half-year period, so it's stored as `count: 8, period: year`, with the spend condition in `detail` and no `unlock_spend_inr`, because the spend falls in the same half-year, not the previous period. Whether "year" means calendar or anniversary year isn't stated. No ticket value is stated (the ₹400 per ticket in gap 2 isn't on today's pages), so `value_inr` is omitted.
  - insurance: "lost or stolen fraud cover" (product page). No amount is stated, so `value_inr` is omitted.
  - other: railway surcharge waiver up to ₹500 per card anniversary year (FAQ). Stored as `period: fee_year`, on the assumption that anniversary year = fee year.
- **Not added:** lounge (the FAQ says "there is no complimentary lounge access benefit"); dining and golf (not mentioned); the 5,000-point joining gift (one-time); free add-on cards and "priority assistance" (no detail).
