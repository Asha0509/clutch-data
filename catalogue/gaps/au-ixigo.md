# au-ixigo: gaps and interpretations (verified 2026-12-03)

**Site access:** au.bank.in HTML pages sit behind a Cloudflare challenge for automated clients, so the
product page was read by a person in their browser on 2026-12-03 (text saved in `manual/au/pages.json` and
`snapshots/text/`). Everything else comes from AU PDFs.

Sources used:
- Product page (read in a browser, 2026-12-03): https://www.au.bank.in/personal-banking/credit-cards/ixigo-au-credit-card
- MITC with schedule of charges, last updated 1 Dec 2026: https://www.au.bank.in/credit-cards/mitc(with-schedule-of-charges).pdf (fees, waivers, fuel waiver, forex, fair-usage fees)
- Key Fact Statement v1.9 / Schedule of charges, updated 2 Nov 2026: https://www.au.bank.in/pdf/credit-card/Schedule-of-Charges-CC.pdf (same tables, joining-fee heading)
- Cardmember Agreement, 16 May 2026: https://www.au.bank.in/pdf/credit-card/credit-card-member-agreement.pdf (reward caps and general reward rules)
- ixigo reward revision, 22 Dec 2024: https://www.au.bank.in/pdf/credit-card/revision-of-ixigo-au-credit-card-usage-tnc.pdf
- ixigo lounge revision, 13 Apr 2026: https://www.au.bank.in/pdfs/revision-of-ixigo-au-credit-card-usage-tnc_Lounge.pdf
- Priority Pass T&C: https://www.au.bank.in/pdf/zenith-plus-credit-card/Priority%20Pass%20Lounges.pdf

## Gaps (not modelled)
- **Earn (blocks publishing)**: page says "2.5% Rewards on every ₹200 spent" but not how many points per ₹200 or what a point is worth in ₹ for ixigo (only the ₹0.20 voucher value is published). The utility/telecom and insurance rules from the 2024 revision need a default rule beside them, so `earn` stays empty.
- **Milestone**: 5,000 bonus points on ₹75,000 spend per calendar quarter (valid 2 years); `value_inr` null.
- **Welcome**: 1,000 points + 1,000 ixigo money. One-time, left out.
- **ixigo booking discounts** (10% off up to ₹3,000 on flights/hotels): promo codes on the ixigo platform; not offers in the catalogue.
- **Lounges**: page says 16 domestic airport and railway visits and 1 international a year; the revision PDF counts are kept.
- **Credit shield**: ₹1.5 lakh; not stored.
- **Cap**: 10,000 points per cycle (CMA 22.5).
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
