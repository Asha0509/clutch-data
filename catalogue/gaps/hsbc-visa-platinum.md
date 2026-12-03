# Gaps: hsbc-visa-platinum (HSBC Visa Platinum Credit Card)

Verified 2026-12-03. hsbc.co.in redirects to hsbc.bank.in (HSBC India's official domain).

Sources used:
- Product page: https://www.hsbc.bank.in/credit-cards/products/visa-platinum/ (fees INR0, Visa Signature perks, fuel waiver)
- Platinum service guide: https://www.hsbc.bank.in/content/dam/hsbc/in/documents/platinum-ser-guide.pdf (2 RP per ₹150, excluded MCCs, fuel waiver T&C, lost card cover)
- MITC: https://www.hsbc.bank.in/content/dam/hsbc/in/documents/platinum_mostimp_tnc.pdf (forex 3.5%, rent 1%, fees NIL)
- KFS: https://www.hsbc.bank.in/content/dam/hsbc/in/documents/credit-card-key-fact-statement.pdf (confirms forex, rent, fuel)

## Not verified / left out
- **point_value_inr**: no official ₹-per-point value. Guide says redemption (gift cards, Apple, air miles, hotel points, merchandise) is only in the HSBC India Mobile Banking app; points needed are shown only there. Rewards page https://www.hsbc.bank.in/credit-cards/rewards/ has no conversion table. Omitted.
- **Excluded MCC "940"**: the service guide's Education & Government row ends "9402,9211, 940" — the last code is cut off in the PDF itself (checked word positions on page 39). Likely 9405 but not stated; left out.
- **"Up to 6x points on hotels, flights, car rentals via Travel with Points"** (product page): no rate table, cap or merchant definition found; /credit-cards/travel-with-points/ returns 404. Not entered as an earn rule.
- **Milestones**: none stated. Annual fee is NIL so no waiver.
- **Lounge**: no lounge access mentioned on any official page.

## Left out as time-limited offers
- Fuel contactless ₹250 cashback per quarter on ₹10,000 tap-to-pay fuel spend (offer period 1 Sep 2025 to 31 Dec 2026, offers/visa-platinum-fuel-contactless-offer-terms-and-conditions.pdf).
- District by Zomato 10% dining / BOGO movies (1 Aug 2026 to 31 Dec 2026).
- Welcome: 2,000 RP on ₹5,000 spend in 30 days, 2-month EazyDiner, ₹250 Amazon voucher for online apply + VKYC.
- Bicester Village eVIP discounts (no value stated).

## Interpretations
- Reward exclusions copied as MCC codes from the guide's table (codes listed, no mapping needed). Fuel MCCs (5541, 5542, 5983, 5172, 5552) are excluded, and the guide also says fuel-surcharge-waived transactions earn no points.
- Fuel waiver: guide says 1% surcharge waived on ₹400–₹4,000 transactions, capped at ₹250 **per calendar month** per primary card; stored in `max_per_cycle_inr` (schema has no calendar-month field). Not available in first 90 days of issuance.
- Rent surcharge: "1% processing fee" on "rental and related payments" mapped to MCC 6513.
- Visa Signature perks (Times Prime 12 months, MakeMyTrip seat selection twice a year, 15% MMT hotel cashback) are on the product page with no end date but marked subject to change by Visa; entered as `other` benefits. No ₹ values stated, so no value_inr.
- Lost card cover: guide says "up to ₹300,000", product page "INR3,00,000"; entered as insurance value_inr 300000.
