# Gaps: hdfc-regalia-gold (verified 2026-12-01)

Sources used:
- Product page: https://www.hdfc.bank.in/credit-cards/regalia-gold-credit-card
- Reward points T&C (card-specific, includes 15-May-2026 changes): https://www.hdfc.bank.in/content/dam/hdfcbankpws/in/en/personal-banking/discover-products/cards/credit-cards/regalia-gold-credit-card/pdfs/regalia-gold-credit-card-reward-points-t-and-cs.pdf
- Milestone benefits T&C: https://www.hdfc.bank.in/content/dam/hdfcbankpws/in/en/personal-banking/discover-products/cards/credit-cards/regalia-gold-credit-card/terms-and-conditions.pdf
- Redemption values: https://www.hdfc.bank.in/content/dam/hdfcbankpws/in/en/personal-banking/discover-products/cards/credit-cards/regalia-gold-credit-card/reward-points-redemption-through-smartbuy.pdf
- Feature change letter (eff. 15-May-2026, 5 RP per ₹200): https://www.hdfc.bank.in/content/dam/hdfcbankpws/in/en/pdf/common/Credit-Cards/Regalia-Gold-Product-feature-change.pdf
- MITC v4.20 (updated 26-Nov-2026): https://www.hdfc.bank.in/content/dam/hdfcbankpws/in/en/personal-banking/discover-products/cards/credit-cards/personal-mitc/mitc-in-english.pdf
- Also read (older, superseded): .../regalia-gold-credit-card/rewards-points-program-terms-and-conditions.pdf

## Not captured
1. **Networks**: no official page found names Visa/Mastercard for this card. Left `[]`.
2. **Statement-cycle cap of 50,000 RP across all spends** (product page, RP T&C, MITC). The schema
   lets a rule have only one cap, so it isn't modelled. Only matters above ~₹20 lakh/cycle.
3. **Rent fee "from the second rental transaction of the calendar month"** (RP T&C, third-party
   merchants) can't be expressed. Used the MITC rule instead (1% on rent, max ₹4,999/txn), which
   over-charges the first rent payment of a month if the RP T&C applies.
4. **Online skill-based gaming fee** (1% once month total > ₹10,000, MITC): no MCC in the standard
   table; left out.
5. **Education via third-party apps (CRED, NoBroker, Cheq…)**: 1% fee max ₹4,999/txn (MITC). Not
   expressible by MCC (direct school payments are free); left out.
6. **No points on EasyEMI, SmartEMI conversions, property-management services (maintenance,
   packers & movers)**: no MCC in the standard table; not in `reward_excluded_mcc`.
7. **SmartBuy accelerated rewards (up to 10X on hotels/flights, 5X on vouchers)**: earned only via the
   SmartBuy portal, not at the merchant; left out.
8. **Global Value Program** (opt-in, ₹199 fee; 500 bonus RP, ₹2,000 travel voucher on ₹1.5 lakh
   international spend): opt-in programme, left out. Welcome benefits (Swiggy One / MMT Black on
   ₹1 lakh in first 90 days) are one-time, left out.
9. **Products & vouchers redemption ("up to ₹0.35")** and airmiles ("up to 0.5 airmiles"): "up to"
   values, not stored.
10. **Fuel surcharge waiver**: MITC fee table puts Regalia Gold inside the merged cell "Fuel Surcharge
    waiver Not Applicable" (checked on the rendered page 2). `fuel_waiver: null`.

## Interpretations
- Base rate 5 RP per ₹200 (feature-change letter eff. 15-May-2026, product page, RP T&C). The product-page
  savings calculator still says "4RPs on daily and retail spends"; treated as stale.
- 5X merchants (Myntra, Nykaa, Reliance Digital, Marks & Spencer) = 25 RP per ₹200. The T&C caps
  "5X Reward points" at 5,000 RP/month with base points uncapped; it's unclear whether 5,000 counts
  only the bonus or all 5X points. Modelled conservatively: the whole 25/₹200 rule capped at 5,000
  points/calendar month, then the default 5/₹200 applies (may slightly under-count).
- Grocery cap 2,000 RP/calendar month (RP T&C). Insurance cap: the card-specific RP T&C says
  2,000 per **month**; the older programme T&C says 2,000 per day. Used the newer per-month value.
- `min_txn_inr` 200: "Minimum transaction value to be eligible for offer or reward points is Rs. 200"
  (current RP T&C; older doc said ₹150).
- Reward exclusions (words → standard table): fuel 5541/5542/5983; e-wallet loading 6540; rent 6513;
  government 9211/9222/9311/9399/9402; "only valid retail purchases" → cash 6010/6011/6051.
- Milestone exclusions: milestones count "net retail spends" and the fee-waiver footnote excludes
  cash withdrawal → 6010/6011/6051. EMI transactions are also excluded (no MCC).
- `point_value_inr.statement_credit` = 0.15: redemption PDF, product page "Redemption Value" table and
  MITC (15 paise for Regalia Gold w.e.f. 1-Nov-2025) agree. One product-page block still says
  "up to Rs 0.20"; treated as stale. travel 0.5 (flights/hotels on SmartBuy), gold_catalogue 0.65.
- Annual milestones: product page says "₹5,000 flight vouchers on spends of ₹5 lakh and ₹7.5 lakh"
  (FAQ: "up to Rs 10000 annually"). The milestone T&C only describes the ₹7.5 lakh one (card
  anniversary year). Modelled as two ₹5,000 milestones, both `fee_year`; the ₹5 lakh one's period
  is assumed to match.
- Quarterly milestone: ₹1,500 voucher (Myntra/Nykaa/Reliance Digital/Marriott) on ₹1.5 lakh per
  calendar quarter.
- Fees (MITC table): joining/annual ₹2,500, waived on ₹4 lakh annual spend. Forex 2% (MITC merged
  cell from Infinia down to Tata Neu Infinity, and product page "2% on all your foreign currency spends").
- Surcharges from MITC (all consumer cards): fuel 1% above ₹15,000/txn; utilities 1% on the month's
  total once > ₹50,000 (basis all, cap ₹4,999/month); wallet loads 1% on the month's total once
  > ₹10,000 (basis all, cap ₹4,999/month); rent 1% max ₹4,999/txn. Monthly fee caps stored as `max_inr`.
- Lounge access (3 domestic visits/quarter on ₹60,000 previous-quarter spend) and Boarding Edge are
  perks with no ₹ value stated; left out.
- Merchant categories (Nykaa, Marks & Spencer → fashion) are our labels.
