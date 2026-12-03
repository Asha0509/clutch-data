# Gaps: yes-reserv (YES BANK RESERV (formerly YES FIRST Exclusive))

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/cards/credit-card/reserv-credit-card

## Interpretations
- Rules shown are the ones **effective 15 June 2026** (the page also lists the earlier version).
- "Online" / "Offline" are the bank's words; mapped to channel `online` and the default rule. UPI spends on the RuPay variant fall to the default rule.
- "Select categories" (effective 15 June 2026) = MCC 4899 and 4900 only (insurance and education moved to the exclusion list); 4900 carries the per-cycle utility points cap.
- The per-cycle points cap is footnoted on the Online rate only, so it is attached to the online rule only.
- Joining fee ₹2,499 is waived on ₹40,000 retail spend within one month of card set-up (not modelled; `waiver_spend_inr` is the renewal waiver, ₹3,00,000).
- Page also says no points on UPI transactions on the RuPay variant; not modelled.
- Networks left empty: page mentions both VISA and Mastercard (and a RuPay variant).

## Not verified / left out
- **point_value_inr**: not on the page (the engine counts these points as ₹0 until filled). Redemption values are in https://www.yes.bank.in/pdf?name=redemption_rules.pdf and the value chart https://www.yes.bank.in/pdf?name=yesbank_credit_card_reserv_value_chart_nov23.pdf.
- **Domestic lounge spend threshold**: in https://www.yes.bank.in/pdf?name=ybl_yes_bank_domestic_lounge_access.pdf.
- **International lounge count**: "Access to airport lounges internationally", no number. https://www.yes.bank.in/pdf?name=yes_bank_international_lounge_program.pdf.
- **BookMyShow 25% discount**: cap not on the page.
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=ybl_mitc_pdf.pdf; not modelled.
- 2026-12-03: ₹ per point from redemption_rules.pdf (statement credit used for scoring); published.
