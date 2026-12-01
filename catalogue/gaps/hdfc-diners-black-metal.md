# Gaps: hdfc-diners-black-metal (verified 2026-12-01)

Sources used:
- Product page: https://www.hdfc.bank.in/credit-cards/diners-club-black-metal-edition-credit-card
- Fees & charges page: https://www.hdfc.bank.in/credit-cards/diners-club-black-metal-edition-credit-card/fees-and-charges
- Card T&C (dated 1-Jun-2026): https://www.hdfc.bank.in/content/dam/hdfcbankpws/in/en/personal-banking/discover-products/cards/credit-cards/diners-club-black-metal-edition-credit-card/diners-club-metal-tandc.pdf
- MITC (updated 26-Nov-2026): https://www.hdfc.bank.in/content/dam/hdfcbankpws/in/en/personal-banking/discover-products/cards/credit-cards/personal-mitc/mitc-in-english.pdf
- Also read: older card T&C (3-Jul-2024, same content) .../diners-club-black-metal-edition-credit-card/diners4.pdf;
  https://www.hdfc.bank.in/credit-cards/services/reward-points and /claim-rewards (no card rates).

## Not captured
1. **Base earn rate is not stated outright anywhere official.** No page says "5 RP per ₹150". Derived from the
   card T&C: "2X Reward Points i.e. 10 Reward points per Rs. 150" at weekend restaurants, with "5 Reward points
   ... credited on the same day ... Additional 5 Reward Points within 2 days" → 1X = 5 RP per ₹150. MITC confirms
   points accrue in multiples of ₹150 for Diners Black Metal. Re-check if HDFC publishes the base rate.
2. **2X on weekend dining** (10 RP per ₹150, Sat/Sun only, standalone restaurants MCC 5812/5813/5814, min ₹150):
   the schema has no day-of-week condition, so not modelled (would overstate weekday dining).
3. **SmartBuy accelerated rewards** (up to 10X hotels, 5X flights via SmartBuy): portal-only, left out.
4. **Statement-cycle cap of 75,000 RP across all spends** (MITC Fair Usage Policy). Schema allows one cap per
   rule; not modelled (only matters above ~₹22 lakh/cycle).
5. **UPI cap 500 RP/calendar month** (MITC, all cards): not applicable in practice (Diners card can't be used for
   credit-on-UPI); not modelled.
6. **No points on**: SmartEMI/Dial-an-EMI, EasyEMI, online skill-based gaming, education via third-party apps
   (CRED, Cheq, MobiKwik…), card fees, outstanding-balance payments: no MCC in the standard table; not in
   `reward_excluded_mcc`.
7. **Statement credit value**: product page says cashback "up to ₹0.30" per point; MITC's 1-Nov-2025 paise list
   doesn't include this card. "Up to" value not stored. Products/vouchers "up to ₹0.50" and airmiles
   "up to 1.0" also not stored. Only `travel: 1` (SmartBuy flights/hotels, ₹1 per point, max 70% of booking).
8. **Quarterly milestone rupee value**: 10,000 RP on ₹4 lakh/calendar quarter; bank states no ₹ value, so
   `value_inr: null` (worth ₹10,000 at the SmartBuy travel rate).
9. **Surcharges not modelled**: education via third-party apps (1%, max ₹4,999/txn; not MCC-expressible),
   online skill-based gaming (1% once month > ₹10,000; no MCC in table), railway ticket fee 1% (merchant fee).
10. **Global Value Program** (opt-in, ₹199: 1% cashback on international up to ₹1,000/cycle, 500 bonus RP,
    ₹2,000 travel voucher on ₹1.5 lakh intl spend/year), welcome memberships (Club Marriott, Amazon Prime,
    Swiggy One on ₹1.5 lakh in 90 days), unlimited lounge, 6 golf games/quarter: opt-in/one-time/perks, left out.

## Interpretations
- Network: card is a Diners Club card by name; MITC lists Diners among HDFC card networks → `["diners"]`.
- Fees: ₹10,000 joining + renewal, waived on ₹8 lakh spend in the year before renewal (fees page, product page,
  MITC table row "Diners Black Metal Edition ₹8 Lakh / Annum"; the ₹10,000 fee cell is merged with Infinia).
- Forex 2% (product page, fees FAQ; MITC merged cell). Fuel surcharge waiver: MITC row says "Fuel Surcharge waiver
  Not Applicable" → `fuel_waiver: null`.
- `min_txn_inr` 150: MITC "transactions below ₹150 will not earn Reward Points" for Diners Black Metal.
- Category caps (MITC, all modelled at 5 RP/₹150 then nothing above cap via the cap): insurance 5,000 RP/month
  for Diners Black Metal (w.e.f. 1-Jul-2025); grocery 2,000 RP/month (Diners Black Metal named); utilities and
  telecom 2,000 RP/month each (w.e.f. 1-Sep-2024, all cards).
- Reward exclusions (words → standard table): fuel 5541/5542/5983 (card T&C + MITC fee-table footnote); cash
  advances 6010/6011/6051; e-wallet loading 6540; rent 6513; government 9211/9222/9311/9399/9402 (MITC).
- Milestone exclusions: card T&C "Wallet Loading transactions will not contribute" → 6540; welcome milestone counts
  "net retail spends" → cash 6010/6011/6051 also excluded. EMI principal/interest excluded too (no MCC).
- Surcharges (MITC, all consumer cards): rent 1% max ₹4,999/txn; fuel 1% on txns above ₹15,000 (fee on whole
  amount, max ₹4,999); utilities 1% on the month's total once > ₹50,000 (max ₹4,999/month); wallet loads 1% on
  the month's total once > ₹10,000 (max ₹4,999/month). Monthly caps stored as `max_inr`.

- **2026-12-01:** Weekend-dining 2X now modelled (`match.days_of_week: [6, 7]`, MCC 5812/5813/5814, min ₹150).
