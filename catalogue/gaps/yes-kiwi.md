# yes-kiwi: gaps and interpretations (verified 2026-12-01)

Sources used:
- Kiwi rewards policy: https://gokiwi.in/rewards-policy-v2/ (Kiwi earn rates, Kiwi value, MCC exclusions, monthly cap)
- Kiwi card page: https://gokiwi.in/cards/yesbank/ (names the card "YES Bank Klick Card", issuer YES Bank; 1.5% UPI scan & pay, 0.5% online)
- YES BANK MITC CMITC_V18_25112026: .../CONTAA57595B2EF245259C4C623B1F7D33B3/native/ybl_mitc_pdf.pdf (fees Nil/Nil for Klick, forex 3.5%, surcharges, fuel waiver)
- YES BANK Klick user guide: .../CONTD761E1D607794FB484485C383950BC34/native/ybl_yes_bank_user_guide_klick_rupay_credit_card.pdf (2 RP per ₹200 on non-UPI)
- YES BANK redemption rules: .../CONT0D7487AE860E45A6A28CEF0199C9AC63/native/redemption_rules.pdf
- YES BANK KFS: .../CONT07A77C257C7A4BDD85DB97E51D2B5B8F/native/yesbank_key_fact_statement.pdf

## Interpretations
1. "Kiwi YES Bank RuPay" = YES BANK Klick RuPay Credit Card (virtual-only). Kiwi's card page and T&C page
   (gokiwi.in/terms-and-conditions/yes-klick-card/) both call the Kiwi YES Bank card "Klick". YES Bank's MITC
   never mentions Kiwi.
2. Kiwi "Scan & pay Transactions" mapped to channel `upi`; "Online Transactions" mapped to channel `online`.
   Kiwi doesn't define either term. Online UPI payments (collect/intent) probably earn 0.5%, not 1.5%, but the
   schema can't tell scan-and-pay UPI from online UPI, so all UPI is modelled at 6 Kiwis per ₹100.
   Kiwis count only on payments "via the Kiwi platform" (paying through GPay/PhonePe may earn nothing).
3. Rates are for cards issued via Kiwi on or after 4 July 2024, for users without Kiwi Neon. Cards issued before
   then earn 4 Kiwis per ₹100 on scan & pay. Neon (paid ₹999/yr membership: 2% UPI, 5% above ₹1.5L) not modelled;
   its section wasn't on the rewards page.
4. Two reward currencies, one `point_value_inr`. Kiwis = ₹0.25 each (redeemed to bank via UPI) → `cashback: 0.25`.
   The default rule's YES reward points (2 per ₹200 on non-UPI) get valued at the same ₹0.25. That matches YES
   Bank's flights & hotels rate (₹0.25), but statement credit and vouchers are only ₹0.10, plus a ₹100 + GST
   redemption fee and a 2,000 RP minimum. So non-UPI rewards are overstated for anyone who doesn't redeem on travel.
5. Whether online card (non-UPI) spends earn both 0.5% Kiwis and the bank's 2 RP per ₹200 is not stated.
   Only the Kiwi rule is modelled for `online` (first match wins).
6. `reward_excluded_mcc` = Kiwi's exclusion list, copied by code (0820–0825 expanded; duplicates 9311, 8241, 5960
   removed). Kiwi applies it to Kiwis. YES Bank publishes no exclusion list for Klick RP, but the card-level field
   also excludes the bank RP on these codes.
7. Surcharges from the MITC "All other cards" or "Other Credit Cards" rows. Klick isn't named in those rows.
   "exceeds ₹X" is modelled as min_txn_inr X.
8. The MITC lists forex at 3.50% for "Virtual RuPay Credit Card / Klick". The KFS table shows 2.75% / 3.50% in two
   columns (the header is garbled, one column says "Effective 15th June 2026"). The newer MITC (V18, Nov 2026) says 3.50%.

## Not modelled (gaps)
- Kiwi monthly reward cap = 1% of the card's credit limit. It depends on the user's limit, so it can't be a fixed cap.
  If Kiwi flags misuse, it becomes the lower of 1% of the limit or ₹500.
- Rent: fee is max(1%, ₹1) up to ₹1,000 and max(1%, ₹199) above. Only the 1% is modelled, so small rent fees are understated.
- Education via third-party apps: 1% (capped ₹5,000/month). Not modelled because the MCC can't tell app payments from direct ones.
- Utility fee: 1% on all utility payments if the PREVIOUS calendar month's utility spend passed ₹25,000.
  The schema can't express a previous-month threshold.
- Fuel, transport, railways: the second trigger (fee on all spends once the calendar month passes ₹25,000 for fuel,
  ₹50,000 for tolls/transport, ₹80,000 for railways) is left out. Adding it next to the per-payment rule would
  double count in the engine.
- Fuel surcharge waiver: Klick gets 1% on ₹500–₹3,000, max ₹250/cycle, but the MITC says no waiver on fuel paid
  through UPI for these variants. On a virtual-only card UPI is the only way to pay at a pump, so `fuel_waiver` is
  omitted rather than shown wrongly.
- Bank's utility RP cap (150 RP/cycle for "RuPay Virtual Credit Card"): not clear whether it covers Klick, and utilities already earn no Kiwis.
- Fees: no waiver_spend (lifetime free). YES Bank's JS-only product page
  (yes.bank.in/.../rupay-credit-card) couldn't be read with curl/WebFetch (timeout / JS shell).

- **2026-12-01:** YES Bank points (non-UPI) now valued at ₹0.10 (statement credit / vouchers, from the redemption rules) with the per-rule `point_value_inr`; Kiwis stay ₹0.25. Redeeming on flights or hotels gets ₹0.25, which Clutch doesn't assume.
- **2026-12-03:** Re-check not possible. Every yes.bank.in / yesbank.in URL (listing page, MITC, KFS, even robots.txt) got no response from this machine: Akamai accepts the TLS connection, then sends nothing (curl: HTTP/2 INTERNAL_ERROR or 30 s timeout; WebFetch: timeout). Treated as bot protection and not worked around. Record left as verified on 2026-12-01.
