# au-zenith-plus: gaps and interpretations (verified 2026-12-03)

**Site access:** au.bank.in HTML pages sit behind a Cloudflare challenge for automated clients, so the
product page was read by a person in their browser on 2026-12-03 (text saved in `manual/au/pages.json` and
`snapshots/text/`). Everything else comes from AU PDFs.

Sources used:
- Product page (read in a browser, 2026-12-03): https://www.au.bank.in/premium-banking/credit-cards/zenith-plus-credit-card
- MITC with schedule of charges, last updated 1 Dec 2026: https://www.au.bank.in/credit-cards/mitc(with-schedule-of-charges).pdf (fees, waivers, fuel waiver, forex, fair-usage fees)
- Key Fact Statement v1.9 / Schedule of charges, updated 2 Nov 2026: https://www.au.bank.in/pdf/credit-card/Schedule-of-Charges-CC.pdf (same tables, joining-fee heading)
- Cardmember Agreement, 16 May 2026: https://www.au.bank.in/pdf/credit-card/credit-card-member-agreement.pdf (reward caps and general reward rules)
- Priority Pass T&C: https://www.au.bank.in/pdf/zenith-plus-credit-card/Priority%20Pass%20Lounges.pdf
- Golf T&C: https://www.au.bank.in/pdf/zenith-plus-credit-card/au-zenith-plus-credit-card-golf-booking-terms-and-conditions.pdf
- Meet & Assist T&C: https://www.au.bank.in/pdf/zenith-plus-credit-card/AUBank%20Meet%20Assist%20Terms%20and%20Conditions.pdf
- Lounge revision, 10 Apr 2026: https://www.au.bank.in/pdf/zenith-credit-card/revision-of-usage-terms-and-conditions_jan_25-4.pdf

## Gaps (not modelled)
- **Earn (blocks publishing)**: page says "Up to 2 Reward Points per Rs.100" on dining, travel and international spends; no base rate.
- **Monthly milestones**: named, no numbers. Taj Epicure Preferred membership: no ₹ value on the page.
- **Welcome**: ₹5,000 brand voucher or 5,000 points. One-time, left out.
- **Fuel waiver**: page confirms ₹1,000 a statement cycle.
- **Domestic lounge**: Zenith+ is excluded from the spend-based domestic program and has its own lounge list (lms.hoi.in), but no AU PDF states how many visits. Not stored.
- **Category caps** (not stored): 25,000 points per cycle on rent, education & govt, insurance, utility and telecom; 1,000 each on rent, education & govt, insurance, utility & telecom (CMA 22.5).
- **Welcome benefit**: luxury vouchers or points worth ₹5,000 on activation (paid cards; 1 Sep 2023 T&C). One-time, left out.
- **Zero cash-withdrawal fee** and 1.99% a month interest: not in the schema.
- **Network**: no AU PDF names the network for this card (documents only say "Visa/RuPay" for AU cards in general). `networks` is empty.
- **Reward exclusions by category**: the Cardmember Agreement (22.5.1, 22.6, 22.21) says rent, education & government, BBPS, EMI, fuel, cash and quasi-cash earn no points and utility & telecom earn 1 point per ₹100 (max 100 a payment). It gives no MCC codes, so no `reward_excluded_mcc`.
- **Point value**: AU's 2023 revision sets ₹0.20 a point for gift cards/vouchers for all AU cards (https://www.au.bank.in/ausfb-reward-points-ausfb-credit-card-reward-points-usage-tnc_2ndjune23.pdf). Other routes (flights, hotels, statement) have no stated value. Redemption fee ₹99 + GST.
- **Education fee**: 1% (min ₹99) only on education paid through third-party apps (CRED, PhonePe, Paytm...); direct school/college payments are free. The schema can't tell the channel apart, so it's left out.
- **Fuel fair-usage fee**: also triggers when a single fuel payment exceeds ₹10,000 (w.e.f. 1 Jul 2026); only the ₹25,000 monthly aggregate trigger is modelled.
- **Transport fee**: threshold is the lower of 50% of the credit limit or ₹25,000; only ₹25,000 is modelled. IRCTC and "marquee travel partners" are exempt.

## Interpretations
- **BookMyShow**: 24 tickets a year (page).
- **Fees**: MITC table "Annual/Renewal Fee"; the KFS puts the same table under both the joining-fee and annual-fee headings, so joining = annual. Waiver spend is the MITC "2nd Year onwards" condition (retail spends only).
- **Utility fair-usage fee**: "1% charge on aggregate utility spends exceeding the condition" (over ₹50,000 a calendar month) is modelled as `basis: excess`, because the same table words the fuel and transport rules as "1% charge on entire aggregate ... spends" when the fee is on the whole amount.
- **Fuel waiver**: MITC: 1% for ₹400 to ₹5,000 transactions, capped per "statement month" (stored as `max_per_cycle_inr`). GST on the surcharge is not refunded.
- **Forex**: MITC lists Zenith+ at 0.99% and also "ixigo AU, Zenith+ (Effective 1st Dec 26) 0%". Today is after 1 Dec 2026, so 0%.
