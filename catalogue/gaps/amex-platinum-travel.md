# Gaps: amex-platinum-travel (American Express Platinum Travel Credit Card)

Sources used (all fetched 2026-12-01):
- Product page: https://www.americanexpress.com/in/credit-cards/platinum-travel-credit-card/ (fees, earn rate, exclusions, milestones)
- Benefits page: https://www.americanexpress.com/in/benefits/platinum-travel-credit-card/ (milestones repeated, Platinum Travel Collection redemption values)
- Schedule of Fees and Charges (updated 15 Nov 2026): https://www.americanexpress.com/content/dam/amex/in/legal-disclosures/Schedule-of-Fee-and-Charges.pdf (forex 3.50%, fuel and IRCTC convenience fees)
- Taj voucher T&C: https://www.americanexpress.com/content/dam/amex/in/legal-disclosures/taj-terms-and-conditions.pdf
- MR terms (other cards): https://www.americanexpress.com/content/dam/amex/in/benefits/Membership_Rewards_Terms_Others.pdf (earn table: no points on fuel, insurance, utilities; telecom earns 1/₹50)

Note: the product page says Amex is temporarily pausing new card applications in India.

## Not expressible in the schema / left out
- **Welcome gift**: 10,000 points on paying the first-year fee and spending ₹15,000 within 90 days. One-off: left out.
- **₹4 lakh milestone** gives 10,000 points (redeemable on the Platinum Travel Collection or Pay with Points on the travel platform). The bank states points, not rupees, so `value_inr: null`. At the lowest listed Collection rate (₹0.30/point) that would be about ₹3,000, but this is not stated as a rupee value.
- **₹7 lakh milestone**: Taj stay voucher "worth ₹20,000" entered as `value_inr: 20000`. Voucher only usable for Taj/SeleQtions/Vivanta stays in India, one-time use, balance forfeited. Both milestones stack in the same card year (₹4L and ₹7L are separate thresholds).
- **Lounge access** (2 domestic visits/quarter after ₹1 lakh spend in the preceding quarter from Q4'26) and **Priority Pass**: not money, left out.
- **No points on EMI at point of sale / merchant EMI**: can't be told apart by MCC.
- **3X points on ShopWise e-vouchers**: "up to 3X" with no fixed rate per brand: left out.
- **Fuel convenience fee**: 0% at HPCL below ₹5,000, 1% at HPCL from ₹5,000, 1% (min ₹10) at BPCL/IOCL, 2.5% (min ₹10) at other OMCs. Depends on the oil company, which MCC can't tell apart: no surcharge, no `fuel_waiver` (card earns nothing on fuel and the HPCL item is a 0% fee, not a refund).
- **IRCTC fee**: 1.8% (min ₹10) on internet IRCTC bookings. Merchant-specific: left out.

## Not verified
- **Fee waiver**: no renewal-fee waiver spend stated on any page I read. `waiver_spend_inr` omitted.
- **Fee in the Schedule of Fees**: the Platinum Travel annual-fee cell in the PDF is empty in the extracted text (other columns read fine), so the fee comes from the product page only (₹5,000 first year, ₹5,000 renewal, plus taxes).
- **min_txn_inr, reward caps**: none stated.
- **Other point values**: Insta vouchers, transfer partners, Pay with Points, travel platform: no ₹/point stated.
- Rent, wallet, education, government: no exclusion or surcharge stated for this card.

## Interpretations
- Reward exclusions are stated in words ("Fuel, Insurance, Utilities, Cash Transactions and EMI conversion at Point of Sale"). Mapped with the standard table: fuel 5541,5542,5983 · insurance 6300,5960 · utilities 4900 · cash/quasi-cash 6010,6011,6051.
- `point_value_inr.travel = 0.3`: lowest of the Platinum Travel Collection options on the benefits page: Air India 20,000 pts → ₹6,000 (0.30), Taj 12,500 → ₹5,000 (0.40), Postcard Hotels 20,000 → ₹10,000 (0.50). Only applies when redeeming those blocks.
- Milestone period `fee_year`: footnote "Year is defined as 12 months from the date of card issuance/renewal".
- `milestone_excluded_mcc` empty: eligible spend excludes cash advances, express cash, drafts, balance transfers and fees (not merchant MCCs); fuel/insurance/utility exclusion from milestones is not stated.
- No new merchants referenced.
