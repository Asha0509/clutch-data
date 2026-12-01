# sbi-bpcl-octane: gaps and interpretations (verified 2026-12-01)

Sources used (all sbicard.com):
- Product page: https://www.sbicard.com/en/personal/credit-cards/bpcl-sbi-card-octane.html (HTTP 200, JS-rendered).
  Content read from its data file
  https://www.sbicard.com/json/templatedata/product/card/data/en/personal/bpcl-sbi-card-octane.json
  (fee ₹1,499 + taxes joining and renewal, reversed at ₹2 lakh annual spend; 25 RP / ₹100 at BPCL fuel, lubricants,
  Bharat Gas; 10 RP / ₹100 dining, departmental, grocery, movies up to 7,500 RP a month; 1 RP / ₹100 other retail
  except wallet loads and non-BPCL fuel; Bharat Gas capped at 500 RP per billing cycle; 4 RP = Re 1; ₹2,000 e-gift
  voucher at ₹3 lakh annual spend; 1% fuel surcharge waiver at BPCL up to ₹4,000, max ₹100 per cycle).
- Card T&C / membership kit (linked from the product page):
  https://www.sbicard.com/sbi-card-en/assets/docs/pdf/ekit-tncs/BPCLOctanetnc.pdf, clause 11 (Reward Point Program).
  The PDF is a flipbook whose text layer is a multi-column spread; read by slicing characters by x-position.
- MITC: https://www.sbicard.com/en/most-important-terms-and-conditions.page (fee row "BPCL SBI Card Octane 1499 /
  1,499 (Waived off on annual spends of 2 Lakh or more in the preceding year)"; forex 3.5% (Octane is not in the
  1.99% / 2.5% / 3% lists); rent, wallet, transport, utility, fuel and education fees).

## Interpretations
- BPCL modelled as merchant `bpcl` (BPCL, Bharat Petroleum) and Bharat Gas as `bharat-gas` (new merchants, our category
  labels). The 25X rate applies only when the payee resolves to one of these ids; the app cannot tell a BPCL pump
  apart from another fuel station by MCC alone, so an unresolved BPCL payment falls to the fuel exclusion (0 points).
- 25X = 25 RP per ₹100 (T&C 1.1 / 1.2). Both rules carry `ignores_exclusions` because the general list excludes
  "any purchases at petrol pumps/service stations" while the bank explicitly pays 25X at BPCL and Bharat Gas.
- BPCL cap: 2,500 RP per statement cycle, `over_cap: none` because the base rate excludes fuel (T&C 4: "1 Reward
  Point on all other retail spends, except fuel"). Bharat Gas cap: 500 RP per billing cycle; what happens past it
  is not stated, so the default (base rate) is left.
- UPI at BPCL: T&C excludes fuel spends via UPI on the RuPay credit card at BPCL pumps from earning. Modelled as a
  0% rule on `bpcl` + channel `upi` ahead of the 25X rule.
- 10X rule matched by the MCCs the T&C lists: 5411, 5311, 7832, 7922, 5812, 5813, 5814; cap 7,500 RP per month
  (calendar_month, as in "per month").
- Metro Cash & Carry / Walmart: T&C excludes accelerated points on MCC 5311/5411 for these merchants. Modelled as a
  1 RP / ₹100 rule for both (existing merchant ids) ahead of the 10X rule. The garbled sentence also names Dining and
  Movies MCCs; read as "no accelerated points at these merchants", since the product page and T&C clause 2 still
  advertise 10X on dining and movies. Re-check against a cleaner copy.
- `reward_excluded_mcc`: fuel "petrol pumps/service stations" mapped by the standard table to 5541, 5542, 5983
  (5172 not added: listed by code only in the MITC fuel-fee clause, not the reward exclusions); wallet 6540, 6541
  (by code); rent 6513 (by code, accrual discontinued w.e.f. 15 Apr 2024).
- `point_value_inr.vouchers: 0.25`: "4 Reward Points = Re. 1" (product page) and "4 Reward Point gives you ₹1 of free
  fuel" (T&C). Redemption is BPCL e-vouchers / instant PoS fuel / Shop & Smile; T&C says points cannot be used
  against charges on the card, so no statement-credit route.
- Milestone: "annual spend of Rs. 3 Lakhs" read as `fee_year`; value ₹2,000 as stated (voucher).
- Fee waiver: ₹2 lakh annual spend in the preceding year (MITC / product page).
- Networks: T&C says Visa/RuPay throughout; the product page FAQ says "Visa or MasterCard" (generic SBI text).
  Entered visa, rupay.
- Surcharges copied from the MITC general fee schedule (same as other SBI cards): ₹199 rent, 1% wallet load
  > ₹1,000, 1% transport > ₹30,000, 1% on all utilities / all fuel once the cycle total passes ₹50,000.
- Left out as offers/benefits: 6,000 welcome points on fee payment, lounge visits, fraud cover.

## Gaps (not in record)
1. Fuel surcharge waiver (1% at BPCL only, up to ₹4,000 per txn, max ₹100 per cycle, POS swipe only): the schema's
   `fuel_waiver` has no merchant restriction, so entering it would credit 1% at every fuel station. Left out; BPCL
   value is under-counted by up to 1% (≤ ₹40 per fill). Needs `fuel_waiver.merchants`.
2. T&C clause 6: "Reward Points can be earned for a maximum spend of ₹10000/- per month". Unclear whether this is the
   BPCL 25X limit (2,500 RP ≈ ₹10,000 spend, already modelled as the cycle cap) or a card-wide limit. Not modelled.
3. `min_txn_inr`: no minimum for earning found ("No Minimum Threshold" refers to the fuel waiver).
4. `milestone_excluded_mcc`: no official list of spends excluded from the milestone / fee reversal.
5. Education fee (1% via third-party apps only) can't be told apart by MCC; left out.
6. Other non-MCC exclusions (Flexipay / merchant EMI, cash, balance transfer, fees, disputed txns) not modelled.

- **2026-12-01:** BPCL-only fuel surcharge waiver now modelled with `fuel_waiver.merchants: ["bpcl"]` (schema addition).
