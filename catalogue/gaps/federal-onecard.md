# Gaps: federal-onecard (Federal Bank OneCard, "Federal Bank One Co-Branded Credit Card")

Verified 2026-12-03. Issued by Federal Bank, managed by FPL Technologies (OneCard).
federalbank.co.in redirects to federal.bank.in and returned a Radware bot-block page
(validate.perfdrive.com); not bypassed. All facts below come from getonecard.app.

Sources used:
- MITC (w.e.f. 5 Dec 2024): https://www.getonecard.app/legal/fed_mitc/ (rewards, fuel waiver, death-dues waiver)
- T&C: https://www.getonecard.app/legal/fed_tncs/ (1 point per ₹50, 5X rules, Visa network)
- KFS (w.e.f. 5 Dec 2024): https://www.getonecard.app/legal/kfs_fed/ (billing, due date +18 days, MAD)
- Fees page: https://www.getonecard.app/metal-credit-card/fees-and-charges/ (₹0 joining/annual, 1% forex, rent & wallet 1%, fuel waiver up to ₹400/month)
- Product page: https://www.getonecard.app/metal-credit-card/

## Not modelled: 5X on top 2 categories (the card's main earn feature)
T&C/MITC: purchases in your **top 2 categories in a month** earn 5X (5 points per ₹50).
To qualify you must spend in at least 3 categories that month, and from 6 Jan 2025 at least
Rs. 750 in each of the 3. Bonus points are credited on the 10th of the next month. Categories
come from the MCC as mapped by the network/bank (examples: Food & Dining, Shopping, Travel,
Entertainment, Groceries, Bills & Utilities, Fuel); the full MCC→category map is not published.
For Education, Bills & Utilities and Insurance, total rewards with 5X may not exceed 25,000 points
(period not stated). The schema has no "user's top-N categories this month" match, so only the
1X base rule is entered. An engine extension would need: monthly per-category eligible spend,
the 3-categories-≥₹750 gate, and OneCard's category map.

## Not verified / left out
- **point_value_inr**: no ₹-per-point value in MITC, T&C, KFS, fees or rewards pages (or OneCard's
  own rewards blog). Points are redeemed via "Pay with points" against transactions < 2 months old;
  the conversion rate is shown only in the app. Omitted, so the validator warns points count as ₹0.
- **Reward exclusions**: T&C/MITC exclude money transfers, rent, fuel (from 15-Dec-2023), cash
  withdrawals and wallet loading/top-ups, but list **no MCC codes**. reward_excluded_mcc left empty.
- **Wallet load fee**: fees page text says "Rent & wallet transfer 1%", but the MITC Schedule of
  Charges (an image only, images/legal/fed_april_2025.png) says "Wallet Upload/Transfers fee on
  cumulative spends of ₹10,000 or more — 1%" with no period stated. Conflict + unknown period, so no
  wallet surcharge entered.
- **Rent fee conflict**: the MITC image lists "Rent Transaction Fee: Third-Party Merchants 1%,
  OneCard In-App rent payment 0%" and separately "Rent Convenience Fee 2%". Entered 1% on MCC 6513
  (matches the fees page text); the 2% line is unexplained.
- **Forex**: 1% (fees page FAQ; MITC image also 1%). Fees page says it can be cut to 0% with a
  "Forex Pass" activated in the app; pass price/terms not found. INR transactions at merchants based
  outside India also attract the markup (MITC).
- **Fuel waiver**: 1% (or actual surcharge, lower) capped ₹400 per **calendar month** per account,
  stored in max_per_cycle_inr. No min/max transaction amount stated. Fuel earns no points.
- **Milestones, lounge, other insurance**: none on any official page.
- **Card networks**: Federal T&C says Visa only. OneCard's generic FAQ says Visa/Mastercard/RuPay
  across all its issuer banks; not applied to the Federal card.
- **Image-only facts (not machine-checkable text)**: add-on metal card issuance ₹3,000; metal card
  replacement ₹3,000; primary metal card cancellation within 6 months ₹3,000; cash advance "NA";
  interest 3.75%/month (45% p.a., also in MITC text); late fee grid ₹0–₹1,250. Not catalogue fields.

## Left out as non-earn / promotional
- Referral bonus 2,500 points per activated referral (max 25/month, 100/year).
- No minimum spend; free family add-on cards (fees page).

## Note (parent review)
- reward_excluded_mcc holds fuel (5541, 5542, 5983: Clutch's engine-wide fuel codes) and rent (6513), mapped
  from the category exclusions above. Money transfers, cash withdrawals and wallet loads stay unmapped until
  OneCard publishes codes.
- 2026-12-03: 5X on the top 2 categories is now modelled (`top_categories`, engine ranks projected month-end spend (this month + last month scaled to days left) per
  Clutch's categories). Still open: OneCard's own MCC → category list (unpublished), and the 25,000-point limit on
  bonus points in Education, Bills & Utilities and Insurance.
