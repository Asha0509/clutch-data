# kotak-811: gaps and interpretations (verified 2026-12-01)

Card: **811 #DreamDifferent Credit Card** (the FD-backed credit card, still sold under that name). Its product page
`kotak.bank.in/.../811-dream-different-credit-card.html` now 301-redirects to Kotak's own 811 domain, kotak811.bank.in.

Sources used:
- Product page and FAQ: https://www.kotak811.bank.in/credit-cards/811-dream-different-credit-card-against-fd
- Cashback T&C (cashback programme from Sept 2026 billing cycles; "Changes as on 01-12-2026"): https://www.kotak811.bank.in/credit-cards/811-dream-different-credit-card-against-fd/terms-and-conditions
- KFS (version KFSDD04062026): https://www.kotak.bank.in/content/dam/Kotak/files/key-fact-statement/DreamDifferent.pdf
- Not read: the generic MITC at https://www.kotak.bank.in/content/dam/Kotak/files/english-rcas.pdf. The KFS already holds every card-level fact used here.

## Gaps (not modelled)
1. **Cycle spend threshold**: cashback is paid only if eligible spend in the billing cycle is at least ₹10,000. It was ₹15,000 until 30 Nov 2026. **Modelled** (`min_cycle_spend_inr: 10000`): below it the engine shows ₹0 and says why.
2. **Per-transaction cap of ₹100**: **Modelled** (`max_reward_inr: 100` on both rules).
3. **UPI sub-cap shares the total cap**: UPI cashback is capped at ₹200 a cycle, and that ₹200 counts towards the ₹500 total. Modelled as two separate caps ("upi" ₹200, "cycle" ₹500), so the engine allows up to ₹700 in a cycle when the true maximum is ₹500.
4. **UPI only via the Kotak811 app**: UPI made through third-party apps (GPay, PhonePe, Paytm) earns no cashback. The schema can't tell UPI apps apart, so the UPI rule assumes payment in the Kotak811 app. The label says so.
5. **Other cashback conditions**: the minimum amount due of the previous statement must be paid through Kotak digital channels, and no dues can be overdue. Cashback must be claimed in the 811 app and expires at the end of the month it becomes available. None of this is modelled.
6. **Excluded by keyword, no MCC given**: EMI transactions, gaming apps, and the bank's narration screening for rent, wallet and fund transfers. Gaming has no entry in the standard mapping table, so no code was added for it.
7. **Threshold fees left out** because the KFS doesn't say whether the fee applies to the whole total or only the excess (`basis`). Each is a 1% fee on cumulative spend per statement cycle above a limit:
   - wallet loads, over ₹10,000
   - fuel, over ₹25,000
   - online skill-based gaming, over ₹10,000
   - utilities, over ₹35,000
8. **Education fee**: 1% on education payments made through third-party apps. This depends on the channel, so it's left out.
9. **Fuel waiver cap**: ₹3,500 per anniversary year. The schema has no yearly cap, so `max_per_cycle_inr` is omitted.
10. **Railway surcharge waiver**: 1.8% online, 2.5% other bookings, up to ₹500 per anniversary year. Not modelled.
11. **Milestones**: the product page mentions "milestone vouchers" but gives no threshold or value in any official document, so none are modelled. `milestone_excluded_mcc` is omitted.
12. No minimum transaction amount and no rounding rule are stated.

## Interpretations
- **Joining fee**: the KFS reads "₹250/NIL/₹3500 for Metal … Effective 1st Sept 2026, ₹424", and the joining-fee waiver (credit limit ≥ ₹18,000) is withdrawn from the same date. The FAQ gives "₹500 (incl. GST)", which is ₹424 + 18% GST. Recorded as `joining_inr: 424`. The product page banner says "No joining fee - limited period offer". That is an offer, so it is ignored. Annual fee is nil, so `annual_inr: 0` with no waiver.
- **Forex markup**: the KFS gives "Foreign Currency Transaction Markup fee 2%", used here. The product page says "0.035%", which looks like a typo, so it is ignored. The KFS's Dynamic Currency Conversion fee is 3.5%, cut to 2% from 1 Sept 2026. DCC isn't modelled separately.
- **Network**: "RuPay" comes from the product page ("Flat 2% Cashback on UPI, Powered by RuPay"). No other network is named.
- **reward_excluded_mcc**: every code in the T&C list, copied as listed, including 6012 and the bank's own "Fuel" codes 5171, 5541 and 5981. Four codes were added by mapping words from the T&C's "Excluded Transactions" sentence through the standard table:
  - "fuel purchases": 5542 and 5983
  - "ATM withdrawals": 6011 (6010 is already listed by code)
  - "Gold purchases": 5944 (jewellery). This is an interpretation, not an exact match.
  - Wallet loads (6540) and rent (6513) were already listed by code.
- **Rent fee**: "2% fee on transaction amount" (KFS), on MCC 6513.
- **Fuel surcharge waiver**: 1% on fuel transactions of ₹500 to ₹4,000 (KFS).
- No new merchants were needed.
