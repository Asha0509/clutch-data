# au-ixigo: gaps and interpretations (verified 2026-12-03)

**Site access:** every HTML page on au.bank.in (credit-card listing, product pages, LIT terms page,
documents page, sitemap) returns a Cloudflare "Just a moment..." challenge (HTTP 403) to plain requests.
Per the no-bypass rule nothing was done to get past it. PDFs on the same domain download normally, so
this record uses only AU PDFs. Anything that lives only on the product page is a gap below.

Sources used:
- MITC with schedule of charges, last updated 1 Dec 2026: https://www.au.bank.in/credit-cards/mitc(with-schedule-of-charges).pdf (fees, waivers, fuel waiver, forex, fair-usage fees)
- Key Fact Statement v1.9 / Schedule of charges, updated 2 Nov 2026: https://www.au.bank.in/pdf/credit-card/Schedule-of-Charges-CC.pdf (same tables, joining-fee heading)
- Cardmember Agreement, 16 May 2026: https://www.au.bank.in/pdf/credit-card/credit-card-member-agreement.pdf (reward caps and general reward rules)
- ixigo reward revision, 22 Dec 2024: https://www.au.bank.in/pdf/credit-card/revision-of-ixigo-au-credit-card-usage-tnc.pdf
- ixigo lounge revision, 13 Apr 2026: https://www.au.bank.in/pdfs/revision-of-ixigo-au-credit-card-usage-tnc_Lounge.pdf
- Priority Pass T&C: https://www.au.bank.in/pdf/zenith-plus-credit-card/Priority%20Pass%20Lounges.pdf

## Gaps (not modelled)
- **Earn rates**: the base and ixigo-booking rates are only on the product page (blocked). The 2024 revision gives only side rules: 1 point per ₹100 on utility & telecom (4812, 4814, 4899, 4900) and insurance (5960, 6300, max 100 points a payment), and nil on international spends. With no base rate there can be no default rule, so `earn` is empty. `reward_excluded_mcc` (rent 6513, education & government codes incl. 9950) is stored from the revision for when the base rate is added.
- **More exclusions** (category only, CMA 22.27): fuel, jewellery, insurance, wallet earn no points. Insurance conflicts with the 2024 revision (1 point per ₹100); CMA is newer.
- **Welcome**: 1,000 points on first transaction within 30 days (CMA 22.28). One-time, left out.
- **Cap**: 10,000 points per cycle (CMA 22.5).
- **Transport fair-usage fee** does not apply to ixigo AU (MITC), so it's left out of `surcharges`.
- **Point value**: AU's 2023 revision sets ₹0.20 a point for gift cards/vouchers for all AU cards (https://www.au.bank.in/ausfb-reward-points-ausfb-credit-card-reward-points-usage-tnc_2ndjune23.pdf). Other routes (flights, hotels, statement) have no stated value. Redemption fee ₹99 + GST.
- **Education fee**: 1% (min ₹99) only on education paid through third-party apps (CRED, PhonePe, Paytm...); direct school/college payments are free. The schema can't tell the channel apart, so it's left out.
- **Fuel fair-usage fee**: also triggers when a single fuel payment exceeds ₹10,000 (w.e.f. 1 Jul 2026); only the ₹25,000 monthly aggregate trigger is modelled.
- **Network**: no AU PDF names the network for this card (documents only say "Visa/RuPay" for AU cards in general). `networks` is empty.

## Interpretations
- **Fees**: MITC table "Annual/Renewal Fee"; the KFS puts the same table under both the joining-fee and annual-fee headings, so joining = annual. Waiver spend is the MITC "2nd Year onwards" condition (retail spends only).
- **Utility fair-usage fee**: "1% charge on aggregate utility spends exceeding the condition" (over ₹50,000 a calendar month) is modelled as `basis: excess`, because the same table words the fuel and transport rules as "1% charge on entire aggregate ... spends" when the fee is on the whole amount.
- **Fuel waiver**: MITC: 1% for ₹400 to ₹5,000 transactions, capped per "statement month" (stored as `max_per_cycle_inr`). GST on the surcharge is not refunded.
- **Forex**: 0% (MITC "ixigo AU, Zenith+ (Effective 1st Dec 26) 0%").
- **Lounge**: 2 domestic visits next quarter after ₹50,000 spend in a quarter (13 Apr 2026); 1 international Priority Pass visit a year, primary only, on request.
