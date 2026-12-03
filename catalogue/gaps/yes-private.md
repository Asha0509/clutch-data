# Gaps: yes-private (YES BANK Private (invitation only))

Verified 2026-12-03 from page text a person captured in their browser (manual/yes/pages.json); yes.bank.in blocks
automated clients, so nothing was fetched. None of the page's PDFs were captured.

Source used: https://www.yes.bank.in/personal-banking/yes-private-credit-card

## Interpretations
- 20 points per ₹200 domestic / 40 per ₹200 international (w.e.f. 24 Dec 2023).
- Renewal fee ₹10,000 reversed on ₹25,00,000 spend in the 12 months before renewal → `waiver_spend_inr`.

## Not verified / left out
- **point_value_inr**: page says "1 Reward Point = upto 25 p". "Up to" is a ceiling and 0.25 isn't written as a number, so it is left out. Real value per route is in https://www.yes.bank.in/pdf?name=YesPrivateUsageGuide.pdf.
- **Networks**: not named on the page.
- **Exclusions, caps, lounge, golf, insurance, concierge**: page only has "KNOW MORE" teasers; details in https://www.yes.bank.in/pdf?name=YesPrivateUsageGuide.pdf and MITC https://www.yes.bank.in/pdf?name=ybl_private_most_important_terms_and_conditions.pdf.
- Fuel waiver mentioned ("refuelling your vehicles") without numbers.
- 2026-12-03: ₹ per point from redemption_rules.pdf (statement credit used for scoring); published.
