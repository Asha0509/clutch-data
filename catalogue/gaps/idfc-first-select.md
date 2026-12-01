# Gaps: IDFC FIRST Select (`idfc-first-select`)

Verified 2026-12-01. idfcfirstbank.com redirects to **idfcfirst.bank.in**, so every source is on that domain.

Sources used:
- Product page: https://www.idfcfirst.bank.in/credit-card/select
- MITC + Schedule of Charges (all IDFC cards): https://www.idfcfirst.bank.in/content/dam/idfcfirstbank/pdf/credit-card/MITC-Document-Customer.pdf
- Cardholder letter, rewards update effective 18 Jun 2026 (dining/travel MCC lists, UPI tiers): https://www.idfcfirst.bank.in/content/dam/idfcfirstbank/pdf/credit-card/FIRST-Select-Credit-Card-Communication-May-26.pdf
- Looked at but not used (dated 28 Mar 2024, older than the 2026 rules): https://www.idfcfirst.bank.in/content/dam/idfcfirstbank/pdf/credit-card/Select-Product-Guide-28-03-24.pdf

## Unverified / left out
1. **Network.** Set to `mastercard` only: the MITC mentions a "FIRST Select Mastercard Variant", which suggests there's another variant too (probably Visa), but no official page names it. A person should check whether Visa also needs adding.
2. **Forex markup conflict.** The May-26 cardholder letter says "Low 1.99% Forex Markup". The product page ("now comes with Zero Forex Markup", fees table 0%) and the MITC ("Markup Charges on Foreign currency transactions: NIL") are newer or say the same thing, so `forex_markup_pct` = 0. Re-check if the letter is re-issued.
3. **10X on your birthday.** It depends on the date, so it isn't modelled.
4. **Bonus on travel booked in the app's "FIRST Rewards Gallery":** +20% points on hotels, +10% on flights. There's no app-channel match, so it isn't modelled.
5. **Reward cap tied to the credit limit:** points accrue only on spends up to the credit limit per billing cycle. The cap depends on the user, so there's no fixed cap.
6. **Minimum ₹249 fee** on rent and on third-party-app education payments. There's no minimum-fee field, so only 1% is stored (the label says "min ₹249"). The rent fee is "applicable only on domestic transactions", which isn't modelled.
7. **Pay the minimum due:** points are posted only if the Minimum Amount Due is paid by the due date. Not modelled.
8. **Redemption fee** ₹99 + GST per redemption. It isn't netted out of `point_value_inr`.
9. **EMI transactions earn no points.** EMI isn't an MCC, so this can't be expressed.
10. **UPI runs on the separate FIRST Digital RuPay add-on** (₹199 + GST joining and annual fee). The UPI earn rules are stored as the bank states them, but `networks` has no `rupay`, so the engine won't use them until the add-on is modelled as its own payment method.

## Interpretations
- **Earn rates** follow the rules effective 18 Jun 2026. 1X = 1 point per ₹200 (product page), so 10X = 10/₹200, 3X = 3/₹200 and 1X = 1/₹200.
- **Dining** = MCC 5812/5813/5814. **Travel** = MCC 3000–3350, 3501–3853, 7011, 4511, 4722, 4723 (from the letter, listed one by one, the same list as `idfc-first-millennia`). **International** = `match.international: true` ("transactions made at international merchants").
- **1X categories:** utilities = the MITC Utility MCCs 4814/4816/4899/4900. Railways = MITC 4111/4112. FASTag = MITC tolls MCC 4784. Insurance is given in words only and mapped with the standard table to 6300/5960.
- **10X exclusions:** the product-page FAQ excludes rent, government, education, wallet loads, utilities, insurance, railways and FASTag from 10X. The 1X rules come before the international rule. Rent (6513), wallet load (6540), government (standard table 9211/9222/9311/9399/9402) and education (MITC 8211/8220/8241/8244/8249/8299) get their own 3X rule ahead of the international rule, because the page says "All spend categories earn 3X except insurance, utilities, railways, FASTag, Dining, Travel and International".
- **UPI rule order:** the letter says UPI earns 1X up to ₹2,000 and 3X above, and that insurance, utilities, railways and FASTag via UPI stay at 1X. So the 1X category rules come first, then UPI (1X with `max_txn_inr` 2000, then 3X), and only then the 10X rules. That means dining or travel paid by UPI gets 1X/3X, not 10X.
- **Reward exclusions:** fuel = 5172/5541/5542/5983 (MITC list). Cash withdrawals mapped with the standard table to 6010/6011/6051.
- **Threshold fees** (MITC): "A 1% fee will be applied to total … Spends only if total … in a statement cycle exceed" → `basis: all`. Utilities over ₹20,000, fuel over ₹30,000, railways over ₹25,000, tolls over ₹10,000.
- **Education fee** is "through third-party apps" only. MCCs can't tell those apart, so it's applied to all education MCCs, which may overstate it.
- **Fuel waiver:** 1% on transactions of ₹200–₹5,000, up to ₹300 per statement cycle (MITC; the product page says the same).
- **`point_value_inr`:** ₹0.25 per point (product page: "1 Reward point = ₹0.25"), redeemable against any online purchase. The route key is `pay_with_points`, the same as Millennia.
- **Fees:** joining and annual fee are Nil (MITC, and the page says lifetime free). There's no waiver condition, so `waiver_spend_inr` is omitted.
- **Left out as offers or non-₹ benefits:** the ₹500 welcome voucher, 5% cashback up to ₹1,000 on the first EMI, the UPI-activation cashback, Buy-1-Get-1 movies (needs ₹20,000 spend in the previous month), and lounge access (₹20,000 a month). None has a stated ₹ value, so no milestones.
- **Merchants file** is `[]`: no earn rule references a merchant.
