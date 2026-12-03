# au-ananta: gaps and interpretations (verified 2026-12-03)

**Site access:** every HTML page on au.bank.in (credit-card listing, product pages, LIT terms page,
documents page, sitemap) returns a Cloudflare "Just a moment..." challenge (HTTP 403) to plain requests.
Per the no-bypass rule nothing was done to get past it. PDFs on the same domain download normally, so
this record uses only AU PDFs. Anything that lives only on the product page is a gap below.

Sources used:
- MITC with schedule of charges, last updated 1 Dec 2026: https://www.au.bank.in/credit-cards/mitc(with-schedule-of-charges).pdf (fees, waivers, fuel waiver, forex, fair-usage fees)
- Key Fact Statement v1.9 / Schedule of charges, updated 2 Nov 2026: https://www.au.bank.in/pdf/credit-card/Schedule-of-Charges-CC.pdf (same tables, joining-fee heading)
- Cardmember Agreement, 16 May 2026: https://www.au.bank.in/pdf/credit-card/credit-card-member-agreement.pdf (reward caps and general reward rules)
- Launch press release, 6 May 2026: https://www.au.bank.in/pdfs/press-release/2026/AU-Small-Finance-Bank-unveils-a-curated-Credit-Cards-portfolio-aligned-with-Indias-evolving-aspirations.pdf

## Gaps (not modelled)
- **Earn**: the press release gives only "5 Reward Points per ₹100 on shopping, dining, and travel spends" (capped at 5,000 points a cycle by CMA 22.5). No base rate and no MCC list, so no rule is stored; `earn` is empty.
- **Milestone**: "up to 50,000 Reward Points on annual spends of ₹10 lakh" — stored with `value_inr: null`; tiers below ₹10 lakh not stated.
- **Lounge**: 16 domestic visits a year "using AU Rewardz" (when you book flights on the portal); exact mechanics not in a T&C.
- **Welcome**: 8,000 points (press release). One-time, left out.
- **Insurance**: travel insurance, card liability and purchase protection mentioned without amounts.
- **Reward exclusions by category**: the Cardmember Agreement (22.5.1, 22.6, 22.21) says rent, education & government, BBPS, EMI, fuel, cash and quasi-cash earn no points and utility & telecom earn 1 point per ₹100 (max 100 a payment). It gives no MCC codes, so no `reward_excluded_mcc`.
- **Point value**: AU's 2023 revision sets ₹0.20 a point for gift cards/vouchers for all AU cards (https://www.au.bank.in/ausfb-reward-points-ausfb-credit-card-reward-points-usage-tnc_2ndjune23.pdf). Other routes (flights, hotels, statement) have no stated value. Redemption fee ₹99 + GST.
- **Education fee**: 1% (min ₹99) only on education paid through third-party apps (CRED, PhonePe, Paytm...); direct school/college payments are free. The schema can't tell the channel apart, so it's left out.
- **Fuel fair-usage fee**: also triggers when a single fuel payment exceeds ₹10,000 (w.e.f. 1 Jul 2026); only the ₹25,000 monthly aggregate trigger is modelled.
- **Transport fee**: threshold is the lower of 50% of the credit limit or ₹25,000; only ₹25,000 is modelled. IRCTC and "marquee travel partners" are exempt.
- **Network**: no AU PDF names the network for this card (documents only say "Visa/RuPay" for AU cards in general). `networks` is empty.

## Interpretations
- **Fees**: MITC table "Annual/Renewal Fee"; the KFS puts the same table under both the joining-fee and annual-fee headings, so joining = annual. Waiver spend is the MITC "2nd Year onwards" condition (retail spends only).
- **Utility fair-usage fee**: "1% charge on aggregate utility spends exceeding the condition" (over ₹50,000 a calendar month) is modelled as `basis: excess`, because the same table words the fuel and transport rules as "1% charge on entire aggregate ... spends" when the fee is on the whole amount.
- **Fuel waiver**: MITC: 1% for ₹400 to ₹5,000 transactions, capped per "statement month" (stored as `max_per_cycle_inr`). GST on the surcharge is not refunded.
