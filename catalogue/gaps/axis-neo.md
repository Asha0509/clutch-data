# Gaps: axis-neo (Axis Bank Neo Credit Card)

Verified 2026-12-01. Sources used:
- Product page (earn rate, fee table, rent/education/fuel fees, forex, DCC, cumulative fees): https://www.axis.bank.in/cards/credit-card/axis-bank-neo-credit-card
  (`/cards/credit-card/neo-credit-card` returns 404)
- MITC (joining/annual fee 250/250, forex 3.5% "all other cards", no fuel surcharge refund for NEO): https://www.axis.bank.in/docs/default-source/default-document-library/mitc-credit-cards.pdf
- EDGE REWARD exclusions: https://www.axis.bank.in/docs/default-source/default-document-library/credit-cards/neo-edge-rewards-mcc-exclusions.pdf
- Revision notice eff. 20 Jun 2025 / 1 Jul 2025 (excluded categories, Zomato offer, mentions "NEO RuPay Credit Card"): https://www.axis.bank.in/docs/default-source/default-document-library/credit-cards/terms-and-conditions-for-neo-credit-card.pdf
- Revision notice eff. 28 Aug 2026 / 1 Nov 2026 (DCC 3.5%, gift cards and tolls earn nothing, BookMyShow spend condition): https://campaign.axis.bank.in/generic/terms-and-conditions-neo.pdf
- Blinkit / BookMyShow ("Power of 10") T&C: https://www.axis.bank.in/docs/default-source/default-document-library/axis-bank-neo-power-of-10.pdf
- EDGE REWARD point value: https://www.axis.bank.in/cards/credit-card/rewards-credit-card
- RuPay variant: https://www.axis.bank.in/cards/credit-card/rupay-credit-card (lists "Neo Credit Card")

## Not verified / not modelled
1. **Networks**: only RuPay is confirmed (RuPay listing page and the T&C "UPI linked NEO RuPay Credit Card"). No official page I found names Visa or Mastercard for NEO, so they are left out.
2. **Point value**: ₹0.20 per EDGE REWARD point comes from the Axis REWARDS Credit Card page, not the NEO page. It's the same EDGE REWARDS programme, and the NEO value chart agrees (₹120/year from EDGE points). The route isn't named, so it's stored as `vouchers`.
3. **Fees**: the product page says 1st-year annual fee Nil and "Lifetime Free for select channels". Both depend on the channel or year, so they're left out. The MITC gives 250/250. No renewal-fee waiver spend is stated, so `waiver_spend_inr` is omitted.
4. **Blinkit 10% (modelled)**: the bank lists it under Features & Benefits with no end date. The T&C says "valid once per card per month". The engine can't count uses, so it's modelled as a ₹250 cap per calendar month with ₹750 minimum. A second Blinkit order in the same month would wrongly show the discount if cap room is left. EDGE points earned on top of the discount aren't added (first matching rule wins). Excluded carts (milk, tobacco, baby needs) aren't modelled.
5. **Zomato flat ₹120 off** (min ₹499, twice per month, not via UPI on RuPay) is not modelled. It's a flat amount, and earn rules only take % or points.
6. **Paytm 5% off mobile/broadband/DTH recharges** (min ₹299, max ₹150, once a month, not via UPI on RuPay) is not modelled. It applies only to some Paytm payment types, which can't be matched without overstating it for all Paytm spends. Those categories are also reward-excluded.
7. **BookMyShow 10% up to ₹100/month** is not modelled. Since 1 Nov 2026 it needs ₹25,000 spend in the preceding 3 calendar months (waived for new cards), and the engine can't check that.
8. **Cleartrip 7%/18%** has an end date (11-05-2026 till 30-11-2027), so it's an offer: https://www.axis.bank.in/docs/default-source/default-document-library/axis-bank-cleartrip-offer-myzone-and-neo.pdf
9. Activation benefit (100% cashback up to ₹300 on the first utility bill), Wednesday Delight and Dining Delights (valid till 30 Jul 2026) are left out. They're one-time benefits or offers.
10. **Gift cards, bridge/road fees and tolls, repayments** earn no points. They have no standard-table MCC, so they aren't modelled.
11. **Rent exclusion wording**: the 20 Jun 2025 notice says "Rent (capped at INR 50,000 per month)". The meaning is unclear, so rent (6513) is excluded from rewards outright, as on the NEO exclusions PDF.
12. **Cumulative surcharges aren't modelled** (the bank doesn't say whether the fee is on the whole total or only the excess): 1% on wallet loads ≥₹10,000/cycle, fuel ≥₹50,000/cycle, utilities ≥₹25,000/cycle, online skill-based gaming ≥₹10,000/cycle.
13. **Education surcharge applies only to payments via third-party apps**. It's modelled on all education MCCs, so the fee is overstated.
14. **Fuel**: there's a 1% fuel surcharge (product page fee table, MITC). The MITC says the refund doesn't apply to NEO, so `fuel_waiver` is null and a 1% surcharge sits on 5541/5542/5983.
15. Milestones: none are stated for NEO. The excluded categories also apply to the "spend based fee waiver calculation", but no waiver threshold is published, so `milestone_excluded_mcc` is omitted.

## Interpretation / MCC mapping (bank lists words, mapped with the standard table)
- Reward exclusions (NEO exclusions PDF + 20 Jun 2025 notice): utilities 4900; telecom 4814 ("Utility & Telecom"); education 8211/8220/8241/8244/8249/8299; insurance 6300/5960; government 9211/9222/9311/9399/9402; wallet 6540; rent 6513; fuel 5541/5542/5983; gold & jewellery 5944; cash advances 6010/6011/6051.
