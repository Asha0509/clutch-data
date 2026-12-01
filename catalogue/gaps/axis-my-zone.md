# Gaps: axis-my-zone (Axis Bank MY Zone Credit Card)

Verified 2026-12-01. Sources used:
- Product page (earn rate, exclusions, milestone, fuel waiver, surcharges, forex): https://www.axis.bank.in/cards/credit-card/axis-bank-my-zone-credit-card
  (`/cards/credit-card/my-zone-credit-card` returns 404)
- MITC (joining/annual fee, fuel surcharge refund cap): https://www.axis.bank.in/docs/default-source/default-document-library/mitc-credit-cards.pdf (axis.bank.in/mitnc redirects here)
- Revision notice eff. 20 Jun 2025 / 1 Apr 2026 (excluded spend categories, milestone): https://www.axis.bank.in/docs/default-source/default-document-library/credit-cards/terms-and-conditions-for-myzone-credit-card.pdf
- Revision notice eff. 28 Aug 2026 (DCC 3.5%, gift cards and tolls earn nothing): https://campaign.axis.bank.in/generic/terms-and-conditions-myzone.pdf
- EDGE REWARD point value: https://www.axis.bank.in/cards/credit-card/rewards-credit-card
- RuPay variant: https://www.axis.bank.in/cards/credit-card/rupay-credit-card (lists "Axis Bank My Zone Credit Card")

## Not verified / not modelled
1. **Point value** ₹0.20 per EDGE REWARD point comes from the Axis REWARDS Credit Card page ("The Redemption Value of Each EDGE REWARD Point = ₹0.20"), not the MY Zone page. It's the same EDGE REWARDS programme, and the MY Zone value chart agrees (₹1.5 lakh spend → 3,000 points → ₹600). The route isn't named. Stored as `vouchers` (the EDGE catalogue). The official EDGE FAQ PDF (axisbank.com/.../faqs-for-edge-rewards.pdf) now returns 404.
2. **Fees**: the product page shows ₹NIL joining/annual as a "Limited period offer on Visa Network". That is left out. The MITC gives 500/500. No renewal-fee waiver spend is stated for MY Zone in the MITC, so `waiver_spend_inr` is omitted.
3. **Networks**: Visa comes from the product page fee note. RuPay comes from the Axis RuPay credit-card listing. The MITC doesn't name networks per card.
4. **Movie spends earn no points** (product page) and are excluded from the milestone. Movie MCC (7832) isn't in the standard mapping table, so it isn't excluded.
5. **Gift cards, bridge/road fees and tolls, EMI transactions** earn no points. They have no standard-table MCC, so they aren't modelled.
6. **Cumulative surcharges aren't modelled** (the bank doesn't say whether the fee is on the whole total or only the excess): 1% on wallet loads ≥₹10,000/cycle, fuel ≥₹50,000/cycle, utilities ≥₹25,000/cycle, online skill-based gaming ≥₹10,000/cycle.
7. **Education surcharge applies only to payments via third-party apps**. It's modelled on all education MCCs, so the fee is overstated.
8. **Milestone value**: 1,000 points. The bank states no rupee value, so `value_inr` is null.
9. Offers on the page (District BOGO, Swiggy ₹120 off, Cleartrip, Sony LIV, Dining Delights, lounge) are left out. They are offers or perks, not earn rules.
10. Fuel waiver: the product page and MITC say max ₹400 per statement cycle. The fee table on the product page says "per month". Stored per cycle.

## Interpretation / MCC mapping (bank lists words, mapped with the standard table)
- Reward exclusions (product page + 20 Jun 2025 notice): fuel 5541/5542/5983; insurance 6300/5960; wallet 6540; rent 6513; utilities 4900; telecom 4814 ("Utility & Telecom"); education 8211/8220/8241/8244/8249/8299; government 9211/9222/9311/9399/9402; jewellery 5944; cash advances 6010/6011/6051
- Milestone exclusions (product page): fuel, insurance, utility, rent, wallet, jewelry, education, government (same codes; telecom and cash aren't listed for the milestone)
