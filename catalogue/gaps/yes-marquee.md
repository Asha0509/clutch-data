# Gaps: yes-marquee (YES BANK MARQUÉE)

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-individual/cards/credit-cards/marquee-credit-card

## Interpretations
- Rules shown are the ones **effective 15 June 2026** (the page also lists the earlier version).
- "Online" / "Offline" are the bank's words; mapped to channel `online` and the default rule. UPI spends on the RuPay variant fall to the default rule.
- "Select categories" (effective 15 June 2026) = MCC 4899 and 4900 only (insurance and education moved to the exclusion list); 4900 carries the per-cycle utility points cap.
- The per-cycle points cap is footnoted on the Online rate only, so it is attached to the online rule only.
- Network `visa`: the page says "Secure Online transactions with Verified by VISA" and names VISA as the golf network partner.
- Domestic lounge: 6 a quarter + 2 guest visits a quarter; "subject to meeting Spends threshold" (threshold not on the page).

## Not verified / left out
- **point_value_inr**: not on the page (the engine counts these points as ₹0 until filled). Redemption values are in https://www.yes.bank.in/pdf?name=redemption_rules.pdf.
- **Domestic lounge spend threshold**: in https://www.yes.bank.in/pdf?name=ybl_yes_bank_domestic_lounge_access.pdf.
- **Golf**: "waiver of 4 Green Fee" has no period on the page; kept in the lesson benefit's detail. Program T&C https://www.yes.bank.in/pdf?name=ybl_yes_bank_golf_program.pdf.
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=yesbank_marquee_credit_card.pdf (MARQUÉE MITC) / ybl_mitc_pdf.pdf; not modelled.
- Cash (6011) not listed by code on the page, so not in `reward_excluded_mcc`.

## Left out as one-time or plan-based offers
- 40,000 points joining benefit (on joining fee payment).
- ETPrime voucher (₹4,500) is entered as a benefit, but it is a joining perk.
- 2026-12-03: ₹ per point from redemption_rules.pdf (statement credit used for scoring); published.
