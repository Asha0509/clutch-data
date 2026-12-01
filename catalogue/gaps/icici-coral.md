# Gaps: icici-coral (ICICI Bank Coral Credit Card), verified 2026-12-01

Sources used (all ICICI official; icicibank.com 301-redirects to icici.bank.in):
- Product page: https://www.icici.bank.in/personal-banking/cards/credit-card/coral-credit-card
- MITC, all cards ("Last updated on Nov 19th, 2026"): https://www.icici.bank.in/content/dam/icicibank/india/managed-assets/revamp-page-images/docs/pdf/mitc_cc.pdf
- RuPay credit card page (UPI rules): https://www.icici.bank.in/personal-banking/cards/credit-card/rupay-credit-card
- General card T&C (no Coral-specific rates): https://www.icici.bank.in/content/dam/icicibank/india/managed-assets/revamp-page-images/docs/pdf/tnc_english.pdf
- Braille (Coral RuPay) note: https://www.icici.bank.in/content/dam/icicibank/india/managed-assets/docs/pdf/braille-credit-card.pdf

## Not modelled / unverified
1. **point_value_inr is missing**, so the build flags it as expected. None of the official pages give a rupee value for ICICI Reward Points:
   the rewards FAQ, the rewards-points page and the rewards T&C (credit-card-services/rewards/{faqs,rewards-points,terms-and-conditions}),
   the MITC or the general T&C. The rewards T&C says points "have no cash or monetary value". The product page lists only catalogue categories (vouchers, electronics …).
2. **Networks**: only RuPay and Amex are recorded. The product page names the "RuPay variant" (insurance and concierge benefits) and the
   "Amex variant" (FAQ about BookMyShow cashback revoked 01 Jan 2025). The MITC says "*ICICI Bank Coral RuPay credit card is available in Braille".
   No current official Coral page or document names Visa or Mastercard. Testimonials about "Visa and Amex" dual network are about Sapphiro, so they were ignored.
   Old URLs (/coral-card, /coral-american-express-card, /coral-rupay-card) all redirect to the main or RuPay page. The card image (coral.webp) couldn't be read.
   If the user holds a Visa or Mastercard Coral, they can pick it.
3. **UPI (RuPay)**: the RuPay page says "UPI spends using Credit Card will earn reward points as per the reward point structure of the respective
   Credit Card". There's no UPI-specific rate, so no `channels:["upi"]` rule was added: UPI earns the same as card spends (the default rule label says so).
   UPI on credit card is P2M only (MITC "UPI On RuPay Credit Card" section).
4. **Earning stops after the cap (engine mismatch)**: the MITC caps *eligible spend* per statement cycle (utility ₹40,000, insurance ₹40,000, grocery and
   departmental ₹20,000, transportation ₹10,000 w.e.f. Feb 01, 2026). These are converted to points at the card's rate: 400, 400, 400 and 200 points.
   The bank gives no points above the cap. The engine instead pays the default rate (2/₹100) above a cap, so it overstates rewards past the cap,
   and for grocery and transport the cap has no effect at all. The engine needs a "zero over cap" option before these caps mean anything.
5. **International earn**: the Coral product page doesn't say. The generic RuPay page shows "4 points per ₹100 on international spend" but doesn't tie that
   to Coral (it looks like Sapphiro's highlights), so it isn't used.
6. **EMI** spends earn no points (MITC rewards T&C 9). EMI has no MCC, so this isn't modelled.
7. **min_txn_inr**: not stated.
8. **Fuel waiver**: HPCL pumps only, and only on ICICI Merchant Services swipe machines (product page FAQ, MITC). The schema can't restrict a waiver to a merchant,
   so the engine will apply it at any fuel MCC. The MITC also says the waiver applies "for spends upto ₹50,000 per statement cycle". That's a spend cap, not a
   waiver amount, so `max_per_cycle_inr` is left empty rather than derived (it would be ₹500).
9. **Education fee** (1%, MITC) applies only "through third-party apps". The schema can't express a channel condition, so it's left out.
10. **Railway booking surcharge** (1.8% online / 2.5% other) is not modelled because railway MCCs aren't listed for it.
11. **Fee conflict**: the product page says annual fee ₹500 + GST, "Spend over ₹1.5 lakh and get annual fee waived off for the next year". The MITC table
    shows Annual Fee (1st year) Nil, 2nd year onwards ₹500, with footnote *** (the fee "for the year" is reversed on completing the anniversary year).
    The record follows the product page: joining 500, annual 500, waiver 150000.
12. **Milestone value**: stated in points only (2,000 at ₹2 lakh, then 1,000 per extra ₹1 lakh, max 10,000 per anniversary year), so `value_inr` is null.
    It's modelled as 9 fee_year milestones from ₹2 lakh to ₹10 lakh.

## Interpretations
- Earn: product page "2 points per ₹100 on retail, 1 on utility and insurance". The MITC says "government transactions will be included under utility payment
  transactions" (from Feb 05, 2024), so `government` is in the utility rule. The utility rule also matches the MITC utility MCCs 4899, 4900, 4901, 4814, 4821.
- Grocery cap rule: "Grocery and Departmental Spend" is mapped to category `grocery`. Transportation uses the MITC codes 4111, 4112, 4784, 4131.
- Reward exclusions (MITC "Reward Points Capping"): cash → 6010, 6011, 6051 (standard table); rent → 6513 (MITC); e-wallet reload → 6540 (standard);
  fuel → the MITC fuel MCC list 1361, 5172, 5541, 5542, 5983, 9752, 5555, 3851.
- Milestone/fee-waiver exclusions (MITC "Spend Threshold Criteria"): rent 6513; government → 9211, 9222, 9311, 9399, 9402 (standard table); education → the
  MITC education codes 8211, 8220, 8241, 8244, 8249, 8299, 8493, 8494, 7911.
- Surcharge thresholds "exceeding ₹X" are stored as `min_txn_inr` X (off by one rupee at exactly X).
- Forex 3.5%: product page and MITC (no Coral exception listed).

- **Milestone ladder (reviewed by hand):** ICICI states the rule "2,000 points at ₹2 lakh, then 1,000 for every additional ₹1 lakh, up to 10,000 a year". The ₹5, 7, 8 and 9 lakh steps follow from that rule and aren't written out on the page, so they're in `reviewed_numbers.json`. Points have no stated ₹ value, so these milestones show progress but add ₹0 to suggestions.
