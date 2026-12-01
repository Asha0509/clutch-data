# hsbc-live-plus: gaps and interpretations (verified 2026-12-01)

Note: hsbc.co.in now 301-redirects to hsbc.bank.in (HSBC India's official domain). All sources are on hsbc.bank.in.
WebFetch refused hsbc.bank.in ("unable to verify domain"), so the page and PDFs were downloaded with curl and read locally.

Sources used:
- Product page: https://www.hsbc.bank.in/credit-cards/products/live-plus/
- Live+ Service Guide (cashback terms + MCC table, pp. 21-24): https://www.hsbc.bank.in/content/dam/hsbc/in/documents/credit-cards/live-plus-credit-card-services-guide.pdf
- MITC (Platinum + Live+): https://www.hsbc.bank.in/content/dam/hsbc/in/documents/platinum_mostimp_tnc.pdf
- Key Fact Statement: https://www.hsbc.bank.in/content/dam/hsbc/in/documents/credit-card-key-fact-statement.pdf

## Gaps (not found on official sources)
1. Minimum transaction amount for cashback: not stated. `min_txn_inr` left out.
2. Cap period: the bank says "up to INR1,200 a month". It does not say whether that means the calendar month or the statement cycle.
   I used `statement_cycle` because the Service Guide's cashback illustration counts cashback per statement. Needs confirming.
3. Footnotes on the product page ([@live-plus-cashback-category-clarification], [@liveplus-unlimited-cashback-exclusions],
   [@international-cashback-change]) load through client-side JS. Their text was not in the downloaded HTML and could not be read.
4. Exclusions from the Rs 2,00,000 fee-waiver spend: not stated.
5. Rounding of cashback: not stated (`reward_rounding` left out).
6. Fuel: the KFS lists a "1% of fuel transaction value" fuel surcharge and "NA" for Live+ fuel surcharge waiver.
   I set `fuel_waiver: null`. I did NOT add the 1% fuel surcharge as a `surcharges` entry, because other cards don't model the
   base fuel surcharge (only their waiver). Engine owner: decide whether to model it globally.

## Interpretations
- The Service Guide says cashback is "credited solely on the MCC categorisation". So the 10% rule matches on the 53 "Accelerated 10%"
  MCCs in the Guide's table (groceries, restaurants, shopping, utilities 4900/4814), not on category words. `reward_excluded_mcc` = the
  80 codes listed as "0% Cashback", copied by code. 6012 is included because the bank lists it by code. 7349 and 7012 are labelled
  "Rent" in the bank's table and copied as given.
- "Shopping spends on Amazon, Flipkart & Myntra merchants continue to earn 1.5% cashback, but will be excluded from the 10% cashback
  category." This is modelled as a merchant rule at 1.5%, placed ahead of the 10% MCC rule.
- Over-cap: the product page example (Rs 41,500 of 10% spends yields only the Rs 1,200 cap, and the total is Rs 1,545 = 1,200 + 1.5% on
  non-accelerated spends) shows that accelerated spend past the cap earns nothing. So the cap has `over_cap: "none"`.
- International: the Service Guide says that from 1 Sep 2026, with the 1.99% forex mark-up, "1.5% cashback will no longer be earned on
  international spends". This is modelled as an `international: true` rate-0 rule placed AFTER the 10% rule, because the bank only
  withdrew the 1.5%. Whether 10% still applies to international dining/shopping MCCs is not stated explicitly.
- Rent surcharge: the MITC/KFS say "Charges towards Rental and related payments: 1% processing fee". Mapped to MCC 6513 (standard table).
- Network: the KFS column is "Visa Live+", so the network is visa.
- Left out as offers with end dates or one-time items: the Rs 250 fuel contactless cashback (offer period 26 Jul to 31 Dec 2026),
  the Rs 1,000 welcome cashback, the Rs 250 Amazon voucher for online applications (to 31 Mar 2027), and the BookMyShow/District/Starbucks offers.
