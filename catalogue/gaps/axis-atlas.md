# Gaps: axis-atlas (Axis Bank Atlas Credit Card)

Verified 2026-12-01. Sources used:
- Product page (fees table, fuel waiver, surcharges, forex, DCC, 1 EDGE Mile = ₹1, milestones, tiers): https://www.axis.bank.in/cards/credit-card/axis-bank-atlas-credit-card
- Features T&C PDF (earn rates, ₹2 lakh/month travel cap, exclusions, milestones, miles transfer): https://www.axis.bank.in/docs/default-source/default-document-library/credit-cards/terms-and-conditions-of-features-of-axis-bank-atlas-credit-card.pdf
- MITC (joining/annual fee ₹5,000/₹5,000, no waiver listed): https://www.axis.bank.in/docs/default-source/default-document-library/mitc-credit-cards.pdf
- Revision notice eff. 20 Jun 2025 (excluded categories): https://www.axis.bank.in/docs/default-source/default-document-library/credit-cards/terms-and-conditions-atlas-credit-card.pdf

## Not verified / not modelled
1. **Revision effective 1 Jan 2027 is unreadable.** The product page links to https://www.axis.bank.in/docs/default-source/default-document-library/terms-and-conditions-for-revision-of-axis-atlas-credit-card.pdf (created 30 Nov 2026). I tried pdfplumber, PyMuPDF and WebFetch. All three return only the title, "Revision of Axis Atlas Credit Card Terms and Conditions", with no body text. **Re-check this before 1 Jan 2027.** Earn rates, caps, fees or milestones may change.
2. **Travel 5x is matched by named merchants**: Travel EDGE plus direct airlines (Air India, Air India Express, IndiGo, Akasa, SpiceJet) and direct hotels (IHCL). The T&C says airlines and hotels are identified by Visa MCCs, but it lists no codes. Airline and hotel MCCs aren't in the standard mapping table, so other direct airline or hotel brands fall to the 2x base rate (understated). OTAs and travel agents earn only the base rate per the T&C, so `travel` category matching isn't used.
3. **Travel cap**: "5 EDGE Miles per INR 100 … capped at 2 lakh spends per month". After that, 2 Miles per ₹100. Modelled as `calendar_month` with `limit_spend_inr` 200000 and `over_cap: base`. The T&C says "per month", not "statement cycle".
4. **Point value**: "1 EDGE Mile is equal to ₹1" (product page, features T&C, FAQ). Redemption is via Travel EDGE for flights, hotels and experiences, so it's stored as `travel: 1`. Miles transfer is 1 EDGE Mile = 2 partner points (2 Miles = 1 Marriott point), capped at 1.5 lakh Miles a year (Group A 30k, Group B 1.2 lakh). No ₹ value is stated for partner points, so that route isn't stored. Redemption fee: ₹99 per Travel EDGE redemption, ₹199 per partner transfer. Not modelled.
5. **Tier annual benefit not modelled**: 2,500 (Gold) or 5,000 (Platinum) Miles are credited on paying the next annual fee, based on the previous anniversary year's spend (≥₹7.5 lakh or ≥₹15 lakh). The tier also sets lounge visits. The schema can't express a reward paid in the following year that depends on a tier. The base and travel earn rates are the same for every tier.
6. **Milestone period**: the milestone table doesn't name a period. The product page's value table shows milestones against "Annual spends", and tiers are evaluated per anniversary year, so the milestones are stored as `fee_year`. That's an interpretation. Primary and add-on spends both count.
7. **Welcome benefit** (2,500 Miles on the first transaction within 37 days) isn't modelled. It's a one-time joining perk.
8. **Fees**: ₹5,000 joining and annual (MITC and product page). The MITC and product page state no spend-based renewal waiver, so `waiver_spend_inr` is omitted.
9. **Network**: Visa is inferred from the product page's card images (`atlas/png/visa-card1.png`) and the T&C ("MCC allotted by Visa"). No page explicitly says "Visa variant".
10. **Gift cards, bridge/road fees and tolls** earn no miles and don't count toward milestones (milestone toll exclusion from 21 Aug 2026). The standard table has no MCC for them, so they aren't modelled.
11. **Cumulative surcharges aren't modelled** (the bank doesn't say whether the fee is on the whole total or only the excess): 1% on wallet loads ≥₹10,000/cycle, fuel ≥₹50,000/cycle, utilities ≥₹25,000/cycle, online skill-based gaming ≥₹10,000/cycle. DCC markup of 3.5% (from 21 Aug 2026) isn't modelled: no MCC.
12. **Education surcharge applies only to payments via third-party apps**. It's modelled on all education MCCs, so the fee is overstated.
13. **Cash advances**: Atlas documents don't list cash/quasi-cash as reward-excluded, so 6010/6011/6051 aren't added.
14. **min_txn_inr**: not stated. Omitted.
15. Lounge access, Miles transfer partners and offers are perks or offers, not earn rules. Left out.

## Interpretation / MCC mapping (bank lists words, mapped with the standard table)
- Reward and milestone exclusions (features T&C, 20 Jun 2025 notice): gold/jewellery 5944; rent 6513; insurance 6300/5960; wallet 6540; government institutions 9211/9222/9311/9399/9402; "Utilities and Telecom" 4900 + 4814; fuel 5541/5542/5983. The 20 Jun 2025 notice lists "Utilities" without telecom, but the features T&C says "Utilities and Telecom", so telecom 4814 is kept. Cable/streaming 4899 isn't added.
