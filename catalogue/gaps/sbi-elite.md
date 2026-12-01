# sbi-elite: gaps and interpretations (verified 2026-12-01)

Sources used (all sbicard.com):
- Product page: https://www.sbicard.com/en/personal/credit-cards/lifestyle/sbi-card-elite.page (HTTP 200, but
  the body is JS-rendered). Content read from its data file
  https://www.sbicard.com/json/templatedata/product/card/data/en/personal/sbi-card-elite.json
  (fee ₹4,999 + taxes joining and renewal, 5X on dining/departmental/grocery, 2 RP per ₹100 elsewhere except fuel,
  4 RP = Re 1 against the card bill, milestones, 1.99% forex, fuel waiver ₹500 to ₹4,000, max ₹250 per cycle).
- MITC: https://www.sbicard.com/en/most-important-terms-and-conditions.page (fee row "SBI Card ELITE 4,999 / 4,999
  (Waived off on annual spends of 10 Lakh or more in the preceding year)", forex 1.99% for Elite, rent/utility/
  education/wallet/transport/fuel fees).
- Card T&C (linked from the product page): https://www.sbicard.com/sbi-card-en/assets/docs/pdf/personal/credit-cards/lifestyle/sbi-card-elite/elite-terms-and-conditions-2016.pdf
  (clause 11: accelerated MCCs 5311, 5411, 5812, 5813, 5814; 2 RP / ₹100 base, 10 RP / ₹100 accelerated; fuel MCCs
  5172/5541/5542/5983 excluded; 10,000 accelerated RP cap per calendar month; milestone slabs; annual period from card opening).
- Shop & Smile Rewards T&C: https://www.sbicard.com/sbi-card-en/assets/docs/pdf/Shop-Smile-TC-updated.pdf
  (Table 2: Elite 5X per ₹100, 10,000 cap/month; exclusions; redemption rules w.e.f. 1 Apr 2026).
- Looked at but not used: https://www.sbicard.com/sbi-card-en/assets/docs/pdf/personal/credit-cards/lifestyle/sbi-card-elite/ELITE-Terms-and-Conditions.pdf
  (older booklet, mentions SpiceJet/VMM vouchers and a different departmental MCC list; superseded by the 2016 file the
  product page links to). https://www.sbicard.com/en/tnc.page: its "Shop-and-Smile Rewards Program" section is empty.

## Interpretations
- 5X = 10 RP per ₹100 (2016 T&C: "total of 10 Reward Points for every ₹100"; base is 2). Matched by the MCCs the T&C
  lists (5311 departmental, 5411 grocery, 5812/5813/5814 dining), not by our broader categories.
- Accelerated cap: 10,000 RP per calendar month on the 5X rule (`limit_points`), after which base 2 RP/₹100 applies
  (T&C and Shop & Smile both say so; matches the engine's over-cap behaviour).
- Shop & Smile IV(d): no accelerated points on MCC 5311/5411 at Metro Cash & Carry, Flipkart Wholesale and Walmart.
  Modelled as a 2 RP/₹100 rule for those three merchants ahead of the 5X rule (new merchant ids in
  `new_merchants/sbi-elite.json`; categories are our labels).
- International spends: product page says 2 RP per ₹100, same as base, so no separate rule.
- `reward_excluded_mcc`: fuel 5172/5541/5542/5983 (card T&C, by code) + wallet 6540/6541 (Shop & Smile IV(e), applies to
  all cards except Apollo SBI Card).
- `point_value_inr.statement_credit: 0.25` from the product page "Pay your outstanding card bill using Reward Points.
  4 Reward Points = Re. 1". Note: from 1 Apr 2026 statement credit is in multiples of 4,000 points, capped at 60,000
  points per calendar month, and a ₹99 + tax redemption fee applies (MITC / Shop & Smile). Not modelled.
- Milestones: "Annual Period ... from the date of card/account opening" -> `fee_year`. The bank gives only the total
  "50,000 Bonus Reward Points worth Rs. 12,500", not a rupee value per slab, so `value_inr` is null.
- Fee waiver: ₹10 lakh annual spend in the preceding year (MITC); T&C says "Net Retail Spends" in the 365 days before
  the fee date.
- Networks: product page lists Mastercard, Visa and American Express network privileges, and the FAQ mentions Visa,
  Mastercard and American Express ATMs.
- Fees: wallet load "exceeding ₹1,000" and transport "exceeding ₹30,000" stored as `min_txn_inr` (an amount exactly
  at the boundary should not be charged). Utility (MCC 4900) and fuel (MCC 5172/5541/5542/5983, w.e.f. 1 Dec 2026)
  fees: MITC says 1% "on the total amount" once the cycle total exceeds ₹50,000 -> `basis: all`.
- Left out as offers: welcome e-voucher ₹5,000, movie tickets ₹6,000/yr, Club ITC membership, lounge, network offers.

## Gaps (not in record)
1. Rent (6513), government (9399, 9311) and digital gaming (5816, 7993, 7994) reward exclusions: Shop & Smile says these
   apply to a "list of cards attached respectively", but no card list appears in the PDF's text (page 1 is a graphic
   table that could not be read). Not confirmed for Elite, so not added to `reward_excluded_mcc`.
2. Education fee: 1% only when paid via third-party apps (CRED, Cheq, MobiKwik). Can't be told apart by MCC; left out.
3. `min_txn_inr`: no minimum transaction for earning found.
4. `milestone_excluded_mcc`: no official list of spends that don't count toward the milestones or the fee waiver.
5. Other non-MCC exclusions (cash advance, balance transfer, EMI conversions, fees, points forfeited on offer-linked
   transactions) are not modelled.
