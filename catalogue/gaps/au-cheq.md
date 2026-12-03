# au-cheq: gaps and interpretations (verified 2026-12-03)

**Site access:** every HTML page on au.bank.in (credit-card listing, product pages, LIT terms page,
documents page, sitemap) returns a Cloudflare "Just a moment..." challenge (HTTP 403) to plain requests.
Per the no-bypass rule nothing was done to get past it. PDFs on the same domain download normally, so
this record uses only AU PDFs. Anything that lives only on the product page is a gap below.

Sources used:
- MITC with schedule of charges, last updated 1 Dec 2026: https://www.au.bank.in/credit-cards/mitc(with-schedule-of-charges).pdf (fees, waivers, fuel waiver, forex, fair-usage fees)
- Key Fact Statement v1.9 / Schedule of charges, updated 2 Nov 2026: https://www.au.bank.in/pdf/credit-card/Schedule-of-Charges-CC.pdf (same tables, joining-fee heading)
- Cardmember Agreement, 16 May 2026: https://www.au.bank.in/pdf/credit-card/credit-card-member-agreement.pdf (reward caps and general reward rules)
- CheQ AU reward T&C: https://www.au.bank.in/pdf/credit-card/CheQ-Rewards-TnC.pdf
- CheQ launch press release, 15 Apr 2026: https://www.au.bank.in/pdfs/press-release/2026/Press-Release-CheQ-and-AU-Small-Finance-Bank-launch-Indias-First-Co-branded-LED-Credit-Card.pdf

## Gaps (not modelled)
- **Two variants**: rates differ between the Visa card and the RuPay card. On the RuPay card the 12% and 5% rates apply only to UPI through the CheQ app (POS/online at partners earn 1%), and UPI through other apps earns nothing. The schema can't tell variant or UPI app apart; rules assume the Visa variant, and the UPI rule assumes the CheQ app.
- **Partner brands**: the T&C says they're listed on AU's site and the CheQ app (blocked/app). Only those named in the press release and present in merchants.json are matched: Amazon, Flipkart, Zomato, BigBasket. Apple (Unicorn), CheQ Travel and CheQ bill payments also earn 12% but aren't modelled.
- **CheQ point value**: points are redeemed only in the CheQ app; no ₹ value per point is published. Rules use the bank's own % figures (12% = 24 points per ₹200), which implies ₹1 a point.
- **Cap**: accelerated rewards capped at 12,000 CheQ points per statement cycle (CMA 22.29); base 1% / 2.5% uncapped. Stored as `limit_points` on the accelerated rules.
- **Fee conflict**: the press release (Apr 2026) says ₹499 a year, reversed on ₹3 lakh annual spend; the newer MITC (Dec 2026) and KFS (Nov 2026) say lifetime free, with a ₹999 + GST one-time fee for the LED card only. Used lifetime free; LED fee not stored.
- **Welcome**: EazyDiner membership worth ₹695. One-time, left out.
- **Exclusions**: copied from the CheQ T&C and CMA 22.29 (CMA adds 5983). EMI conversions also earn nothing.
- **Education fee / fuel single-txn trigger / transport limit-based threshold**: same simplifications as other AU cards.

## Interpretations
- **Fees**: MITC table "Annual/Renewal Fee"; the KFS puts the same table under both the joining-fee and annual-fee headings, so joining = annual. Waiver spend is the MITC "2nd Year onwards" condition (retail spends only).
- **Utility fair-usage fee**: "1% charge on aggregate utility spends exceeding the condition" (over ₹50,000 a calendar month) is modelled as `basis: excess`, because the same table words the fuel and transport rules as "1% charge on entire aggregate ... spends" when the fee is on the whole amount.
- **Fuel waiver**: MITC: 1% for ₹400 to ₹5,000 transactions, capped per "statement month" (stored as `max_per_cycle_inr`). GST on the surcharge is not refunded.
- **Fuel waiver**: MITC: CheQ waiver applies to ₹500 to ₹5,000 transactions, up to ₹150 a statement month.
- **Minimum transaction**: ₹200 per payment to earn CheQ points.
