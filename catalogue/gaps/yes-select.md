# Gaps: yes-select (YES BANK SELECT (formerly YES Prosperity Edge))

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-individual/cards/credit-cards/select-credit-card

## Interpretations
- Rules shown are the ones **effective 15 June 2026** (the page also lists the earlier version).
- "Online" / "Offline" are the bank's words; mapped to channel `online` and the default rule. UPI spends on the RuPay variant fall to the default rule.
- "Select categories" (effective 15 June 2026) = MCC 4899 and 4900 only (insurance and education moved to the exclusion list); 4900 carries the per-cycle utility points cap.
- The per-cycle points cap is footnoted on the Online rate only, so it is attached to the online rule only.
- Joining fee waived on ₹10,000 retail spend within one month (not modelled).
- Movie BOGO on District: up to ₹150 off the second ticket once a calendar month.

## Not verified / left out
- **point_value_inr**: not on the page (the engine counts these points as ₹0 until filled). Redemption values are in https://www.yes.bank.in/pdf?name=redemption_rules.pdf and the value chart https://www.yes.bank.in/pdf?name=yesbank_credit_card_select_value_chart_nov23.pdf.
- **Networks**: not stated.
- Flight-delay lounge T&C: https://www.yes.bank.in/pdf?name=ybl_flight_delay.pdf.
- **Surcharges** (rent, wallet, utilities, education, fuel/transport above thresholds): only in the MITC https://www.yes.bank.in/pdf?name=ybl_mitc_pdf.pdf; not modelled.
- 2026-12-03: ₹ per point from redemption_rules.pdf (statement credit used for scoring); published.
