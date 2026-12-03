# Gaps: idbi-winnings-rupay-select (IDBI Bank Winnings RuPay Select Credit Card)

Sources used (all fetched 2026-12-03):
- Product page: https://www.idbi.bank.in/winnings-credit-card.aspx (earn rate, milestones, fees, fuel waiver, lounges, insurance)
- MITC (all IDBI credit cards): https://www.idbi.bank.in/pdf/MITC-CC.PDF (Delight Points exclusion MCCs, Winnings cashback table, forex 3.50%, fuel waiver table, fee schedule)
- Credit card FAQ: https://www.idbi.bank.in/credit-card-faq.aspx (card list, earn rate, redemption)

Note: the bank's domain is now idbi.bank.in (idbibank.in redirects there).

## Card identity
- User said "IDBI select rupay". The bank's only RuPay "Select" credit card on its own range is **Winnings** (product page: "IDBI Bank Winnings RuPay Select card"; FAQ: "Winnings Select Credit Card (RuPay)").
- Alternative: the LIC co-branded **Eclat Select Credit Card** (https://www.idbi.bank.in/Eclat-credit-card.aspx) also has "Select" in its name; its page does not clearly name RuPay as the network. Not entered. If the user holds the LIC Eclat Select card, it needs its own record.

## Not verified / left out
- **point_value_inr**: the FAQ says "The conversion rate is every 1 Delight Points=0.25 paisa" for cashback redemption (min 4,000 points; MITC: ₹20 fee for redeeming 1,000–4,000 points as cashback). Read literally that is ₹0.0025 per point, which looks like a typo for ₹0.25, but I did not guess. Left out; validator warns that points count as ₹0 until fixed. IDBI Delight site (https://www.idbidelight.com/content/faq, linked from the product page) is a JS page and could not be read.
- **Does cashback stack with Delight Points?** The MITC cashback table (utility 10%, dining 5%) does not say whether Delight Points are also earned on those MCCs. Entered as cashback only (first match wins); past the monthly cap the default 2 points/₹100 applies (over_cap = base, not stated by the bank).
- **Cashback not on the product page**: the 10%/5% cashback for Winnings appears only in the MITC section 13 table (read from the rendered table: Winnings rows = Utility Bill Payment 4814/4816/4899/4900 10% max ₹100/month; Dining 5812/5814 5% max ₹50/month).
- **milestone_excluded_mcc**: not stated ("net annual spends"). Left empty.
- **Milestone values**: stated in points (1,000 at ₹1 lakh, 1,500 at ₹2 lakh), so no value_inr. Not stated whether they are cumulative or which year (card year vs calendar); entered as `year`.
- **Surcharges** (rent, wallet, utilities, education): none stated on any official page. MITC only says fuel surcharge "levied by the acquirer".
- **min_cycle_spend_inr, min_txn_inr**: not stated.
- **Welcome bonus** (500 points on activation, 500 on first ₹1,000+ transaction within 30 days): one-off, left out.
- **Concierge service**: appears only in a generic banner on the page with no detail; left out.

## Interpretations
- Reward exclusions copied as MCC codes from MITC section 12 (6010, 6011, 6211, 6300, 6381, 9211, 9222, 9311, 9399, 9405, 4112, 5960, 5541, 5542, 5172, 5983).
- Fee: joining "Nil" → 0; annual ₹899 "from second year onwards"; waiver "spends of more than Rs. 90,000/- in a year" (MITC: "minimum spends of ₹90,000 in preceding year"). Fees exclude GST (page and MITC say so).
- Fuel waiver "maximum waiver of upto Rs. 400 per month" entered as `max_per_cycle_inr: 400` (schema has no calendar-month field).
- Cashback "Maximum Monthly Cashback" → `calendar_month` caps.
- Domestic lounges: "2 per calendar quarter" but the bank defines quarters from the 15th (15 Jan–15 Apr etc.); noted in detail. International: "2 per calendar half year" has no schema period, so no count/period, only title/detail.
- Accidental death and permanent disability covers entered as two separate insurance benefits (₹10 lakh each).
