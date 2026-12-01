# indusind-platinum-rupay: gaps and interpretations (verified 2026-12-01)

Sources used (all on indusind.bank.in, the bank's current domain):
- Product page: https://www.indusind.bank.in/in/en/personal/cards/credit-card/platinum-rupay-credit-card.html
- MITC (all IndusInd cards): https://www.indusind.bank.in/content/dam/indusind-corporate/credit-cards/MITC_Premium.pdf
- Reward revision (select categories): https://www.indusind.bank.in/in/en/personal/revision-indusInd-bank-credit-card-rewards-program.html
- Fuel surcharge waiver T&C: https://www.indusind.bank.in/in/en/personal/tnc-platinum-rupay-fuel-surcharge-waiver.html
- Cash credit redemption T&C: https://www.indusind.bank.in/in/en/personal/tnc-rupay-cc-cash-credit.html
- Also read: https://www.indusind.bank.in/in/en/personal/tnc-platinum-rewards-program.html (redemption minimums only)

## Gaps (not modelled)
1. **Joining fee conflict**: the MITC fee table lists "Platinum RuPay Credit Card: Joining ₹10,000, Annual NIL" ("actual fees will be conveyed at the time of application"). The product page says "Lifetime Free" / "No Annual Fees". Because the sources disagree, `joining_inr` is left out. `annual_inr: 0` is in both. There's no waiver spend, since the annual fee is nil.
2. **Points only on spend up to the credit limit each statement cycle**: the schema can't express this. It only matters if spend goes over the limit.
3. **Threshold fees left out**: the MITC says "1% Fee + GST on the cumulative spends ... more than ₹X in a statement cycle" but doesn't say whether the fee is on the whole total or only the excess (`basis`):
   - utilities over ₹25,000
   - wallet loading over ₹20,000
   - education through third-party websites/apps over ₹45,000. This one also depends on the channel.
   - fuel over ₹30,000 for Platinum RuPay (effective 15 Jun 2026)
   - transport MCCs 4111, 4112, 4784, 4131 over ₹40,000 (effective 15 Jun 2026)
4. **Dynamic currency conversion fee**: 2% on INR transactions at international or overseas-registered merchants (effective 15 Jun 2026). The schema has no field for it.
5. **Fuel waiver limits**: no minimum or maximum transaction and no monthly cap are stated ("Bank reserves the right to impose a cap"), so only `pct: 1` is set.
6. **Redemption limits and fees**: cash redemption is capped at 2,500 points per calendar month. Redemption fee is ₹149 for cash and ₹100 for other redemptions. The minimum for cash credit/airmiles is 500 points. None of these are modelled.
7. No minimum transaction amount is stated, so `min_txn_inr` is omitted. No milestones or caps are stated.
8. **"2X rewards on UPI this festive season"** banner: this is an offer with no stated terms, so it's left out. The base UPI rate (2 points per ₹100) is on the product page as a standing feature.

## Interpretations
- **Select merchant categories (0.7 points per ₹100, "applicable for both UPI & Non-UPI")**: the revision page lists Utility Bill Payments, Insurance Premium, Government Services and Education Institute Fees. It says the rent change "does not apply" to Platinum RuPay, so rent stays at the normal rate. The bank gives words only, so these are mapped with the standard table: utilities 4900; insurance 6300, 5960; government 9211, 9222, 9311, 9399, 9402; education 8211, 8220, 8241, 8244, 8249, 8299. This rule comes first so it wins over the UPI rule.
- **Fuel earns no points**: mapped to 5541, 5542, 5983 in `reward_excluded_mcc`.
- **Rent surcharge**: the MITC rent fee (1% via third-party merchants) explicitly isn't levied on Platinum RuPay, so there's no surcharge.
- **forex_markup_pct 3.5**: Platinum RuPay isn't named in the MITC forex row, so it falls under "All other Credit Cards (not specified above) - 3.5%".
- **point_value_inr**: the product page says "non-cash redemption (excluding airmiles) 1 RP = Rs.0.60" (stored as `vouchers`). The cash credit T&C gives 1 RP = ₹0.35 (stored as `statement_credit`).
- No new merchants are referenced, so `catalogue/new_merchants/indusind-platinum-rupay.json` is `[]`.
