# indusind-legend: gaps and interpretations (verified 2026-12-03)

Sources used (all on indusind.bank.in):
- Product page: https://www.indusind.bank.in/in/en/personal/cards/credit-card/legend-credit-card.html
- MITC (all IndusInd cards): https://www.indusind.bank.in/content/dam/indusind-corporate/credit-cards/MITC_Premium.pdf
- Reward revision (select categories): https://www.indusind.bank.in/in/en/personal/revision-indusInd-bank-credit-card-rewards-program.html
- Bonus points T&C: https://www.indusind.bank.in/in/en/personal/tnc-signature-legend-bonus-rewards-on-spends.html
- Fuel surcharge waiver T&C: https://www.indusind.bank.in/in/en/personal/tnc-petrol-surcharge-waiver.html
- Cash credit T&C: https://www.indusind.bank.in/in/en/personal/cash-credit-legend.html
- BookMyShow T&C: https://www.indusind.bank.in/in/en/personal/tnc-signatureLegend-BMS.html
- Travel insurance T&C: https://www.indusind.bank.in/in/en/personal/tnc-travelinsurance.html
- Also read: https://www.indusind.bank.in/in/en/personal/tnc-legend-red-rewards-program.html (redemption minimums only)

## Gaps (not modelled)
1. **Medical and automobile spends earn 1 point per ₹100 on every day** (product page, from 1 Jan 2022). The bank gives words only, and neither is in the allowed MCC table, so there's no rule for them. On weekends the engine will overstate these at 2 points per ₹100. Telecom from the same note is modelled (4814).
2. **Milestone exclusions are partial.** The bonus T&C excludes "Low MCC categories": fuel, transportation & tolls, utilities, insurance, educational institutions, telecommunications, security brokers, cleaning and maintenance, janitorial services and government institutions. Only the ones in the allowed mapping table are coded. Transportation & tolls, security brokers, and cleaning/janitorial are not.
3. **Milestone value**: 3,000 bonus points, no rupee value stated, so `value_inr: null`. Points are credited within 45 days after the card year ends. Add-on card spends count.
4. **Points only on spend up to the credit limit each statement cycle** (revision page). The schema can't express this.
5. **Threshold fees left out** (same as indusind-platinum-rupay): the MITC says "1% Fee + GST on the cumulative spends ... more than ₹X in a statement cycle" but doesn't say whether the fee is on the whole total or only the excess:
   - utilities over ₹25,000
   - wallet loading over ₹20,000
   - education through third-party sites/apps over ₹45,000
   - fuel over ₹30,000 for Legend (effective 15 Jun 2026)
   - transport MCCs 4111, 4112, 4784, 4131 over ₹40,000 (effective 15 Jun 2026)
6. **Dynamic currency conversion fee**: 2% for Legend (effective 15 Jun 2026). The schema has no field for it.
7. **Voucher / other redemption rates** aren't stated on any official page found. Only the cash credit rate (₹0.50/point, from 1 Mar 2024) is modelled. Cash redemption is capped at 5,000 points per calendar month, the minimum is 500 points, and the fee is ₹149 for cash or ₹100 for other redemptions. None of these are modelled.
8. **Fuel waiver limits**: none stated ("Bank reserves the right to impose a cap"), so only `pct: 1` is set.
9. **Lounge**: the product page says "Effective 7th March 2025, Lounge Access feature will be discontinued". The MITC says Priority Pass membership is "available upon request on Legend" with usage fees up to US$35 per visit. With no complimentary visits, no lounge benefit is listed.
10. **Welcome gifts** (Vouchagram, Montblanc etc.) are "only applicable on select fee plan" and no plan or value is stated, so they're left out. The Times Prime, MakeMyTrip and Alaya Stays items are under "Network Offers" and treated as offers, so they're left out too.
11. "2X rewards on UPI this festive season" is a site-wide banner offer, so it's left out. There's also no standing UPI earn rule for this Visa card.

## Interpretations
- **Network**: the user said Visa Signature. The page title reads "Signature Legend Credit Card" and the page lists "Visa offers", so `networks: ["visa"]`.
- **Fees**: the MITC table row "Legend ₹5,000 NIL NA NIL" gives joining ₹5,000, annual NIL, no waiver condition, and free add-ons. The "₹10 Lakhs" text on that line belongs to the neighbouring Celesta column. The MITC says actual fees are conveyed at application.
- **Weekend**: "Transactions made on Saturday and Sunday" maps to `days_of_week: [6, 7]`. The default rule (1 point per ₹100) covers Monday to Friday.
- **Select categories (0.7 points per ₹100, "on weekends and weekdays")**: the revision page lists utilities, insurance, government, education and real estate/rental. The rent exception doesn't apply to Legend. The bank gives words only, so these are mapped with the table: utilities 4900; insurance 6300, 5960; government 9211, 9222, 9311, 9399, 9402; education 8211, 8220, 8241, 8244, 8249, 8299; rent 6513. This rule comes first.
- **Fuel earns no points** (from 1 Apr 2018): 5541, 5542, 5983.
- **Rent fee**: the MITC charges 1% on "Rent payments through third-party merchants" and exempts only Pioneer Private, Pioneer Heritage and Solitaire. It's modelled as a 1% surcharge on 6513.
- **Forex 1.8%**: from the MITC ("Legend ... 1.8%") and the product page.
- **Movies**: the product page says "One free ticket in a month with effect from 1st June 2023", with the free ticket capped at ₹200. The ₹50 F&B add-on is left out.
- **Travel insurance**: covers are taken from the product page table. Per the T&C, cover applies only to international travel booked on the card.
- No merchants are referenced, so `merchants.json` is `[]`.
