# sc-rewards: gaps and interpretations

Sources (all fetched 2026-12-03). `https://www.sc.com/in/credit-cards/rewards-credit-card/` now redirects to the bank's new domain `sc.bank.in`:
- Product page: https://www.sc.bank.in/credit-cards/rewards-credit-card/ (earn, bonus, fee, lounge, fuel waiver, point values in FAQ, rent MCC 6513)
- Product T&C: https://av.sc.bank.in/content/docs/in-rewardscard-product-terms-and-conditions.pdf (earn rules 9.1/9.2, exclusions 10, redemption values 12.1/12.2, fuel waiver 16, Visa and Mastercard lounge programmes)
- MITC: https://av.sc.bank.in/content/docs/in-rewards-most-important-terms-and-conditions.pdf (fees, waiver, 4,000 renewal points, forex 3.5%, rent fee, surcharges)
- Tariffs: https://www.sc.bank.in/credit-cards/tariffs-and-charges/ (same charges; fee table "Rewards Credit card Nil 1000 1000(Year 2)")

## Interpretations
- **Network**: the product page says "offered on Mastercard Network", but the product T&C carries both a Visa Domestic Lounge programme (lists "Visa Rewards" and "Platinum" cards) and a Mastercard one ("Rewards Mastercard variant"). The user holds a Visa Platinum Rewards card, so networks = visa, mastercard. Older Visa cards may be the earlier "Platinum Rewards" product (the FAQ mentions it); the bank states the same rules for the Rewards card on both networks.
- "Government payments" → MCC 9211, 9222, 9311, 9399, 9402; "insurance" → 6300, 5960 (brief's mapping). Bank says categories follow network MCCs but lists no codes.
- "Fuel purchases" → 5541, 5542, 5983; "cash advances" → 6010, 6011, 6012, 6051 (reward_excluded_mcc).
- Returned/disputed transactions, fees and finance charges earn nothing (no MCC, not modelled).
- **Bonus 4 points per ₹150** on retail spend above ₹20,000 per statement cycle (max 2,000 bonus points per cycle): the schema has no "earn more above a threshold" rule. Entered as a statement-cycle milestone (`value_inr: null`, bank states points not ₹) so the app shows progress; the engine will under-count rewards above ₹20,000 until the schema supports it. Note the product page says "monthly" while T&C and MITC say "per statement cycle"; statement cycle used.
- `milestone_excluded_mcc` = government, insurance, fuel (excluded from the bonus by T&C 9.2 and MITC). The fee-waiver spend (₹1,50,000 in the previous year) has no stated exclusions.
- Fuel waiver cap: T&C says ₹400 per statement cycle; the product FAQ says ₹400 per month. T&C used.
- Point values: 0.25 (360° Rewards catalogue) and 0.20 (statement credit), from T&C 12.1/12.2 and product FAQ. Redemption: min 1,000 points (statement credit), multiples of 100, ₹99 handling fee per redemption (not modelled).
- Renewal-fee points (4,000) entered as an `other` benefit, no ₹ value stated.

## Not entered
- Railway surcharge (₹25 or 2.5%, whichever higher) and petrol surcharge (₹10 or 1%, whichever higher): MITC says these vary by acquiring bank; schema can't express "whichever higher". Petrol surcharge is offset by the fuel waiver.
- Rent fee cap: none stated (1% + GST, from 2 April 2023).
- No utility, education or wallet-load fees found in the MITC or tariff page.
- No insurance cover, movie, dining or golf benefits on any official page.
- Overseas-registered merchants in India: extra 1% network charge (MITC) — not modelled.
- 360° Rewards portal (rewards.sc.com) is a login page; not used.
