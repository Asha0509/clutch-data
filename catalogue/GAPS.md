# Catalogue gaps

Facts we could not verify from a bank's own page are left **out** of the catalogue. A wrong number at
a shop counter is worse than a missing one. Each card has its own detailed file:
`pipeline/catalogue/gaps/<card-id>.md`. That file lists the URLs tried, what's missing and every
interpretation the entry made.

Verified on 2026-11-30.

## Missing facts that change what users see

| Card | Gap | Effect today | How to close |
|---|---|---|---|
| idfc-first-millennia | Network not stated on any official page | **Visa**, confirmed from a physical card on 2026-12-01 | Done |
| hdfc-millennia | Networks only appear on an old HDFC features page (visa, mastercard, diners) | Diners may no longer be issued | Re-check when HDFC updates its product page |
| axis-flipkart | Network only appears in a 2019 press release (Mastercard) | Newer cards may be on another network | Confirm with Axis |
| axis-ace | Network only appears in a press-release title (Visa) | n/a | Confirm with Axis |
| hdfc-swiggy | Forex markup is blank in the MITC table | No forex fee counted | Ask HDFC / wait for the MITC update |
| hdfc-millennia, hdfc-tata-neu-infinity | Forex markup read from a merged MITC table cell | Probably right (3.5% / 2%) | Re-read the next MITC version |
| axis-magnus | Network read only from a "Mastercard Offers" section on the card page; points valued at ₹0.20 (Axis's stated EDGE point value in its MITC), but Magnus holders mostly transfer to airline miles (5 points = 2 miles), which no Axis page prices in rupees; excluded categories (utilities, telecom, rent, wallets, government) use the same MCCs as Axis's Atlas terms, since the Magnus terms name categories, not codes | Points may be under-valued for miles users | Confirm with Axis |
| sbi-prime | Networks from SBI's product data (Visa, Mastercard, Amex); PRIME rules read from the PRIME/Prime Pro e-kit that SBI links on the card page, which is printed for the Bank of Maharashtra co-brand; 20 points per ₹100 on utility standing instructions skipped (only for autopays registered before April 2021); rent and government exclusions point to a card list not in the PDF text | Rent/government spends may show points | Confirm with SBI |
| hdfc-indianoil | Network not stated; "bill payments" read as utilities (MCC 4900) as HDFC gives no MCCs; IndianOil 5% is card swipes only (not UPI) and its cap is 250 points a month in the first 6 months, 150 after (150 used) | Telecom bills earn the base rate; a UPI payment at IndianOil is over-counted | Confirm with HDFC |
| icici-sapphiro, icici-rubyx (not added) | ICICI's card pages give no rupee value per point, as with Coral | Not added: points would count as ₹0 | Add when ICICI states a value |
| amex-mrcc | No statement-credit value per point; only voucher values (≈ ₹0.33) | Points valued at the voucher rate | Amex terms page |
| icici-amazonpay | Earn rates differ for Prime and non-Prime | **Modelled** (2026-12-03): `conditions: amazon_prime` + `match.requires`; non-Prime 3% from ICICI's card page. App 0.1.3 shows the switch | Done |
| sbi-simplyclick | "10X/5X" written as multiples only; read as 10 and 5 points per ₹100 | Probably right | n/a |

## Milestones without a rupee value (2026-12-08)

Value = bonus points × the point value already sourced for that card, at the rate the engine uses
(statement credit first). `tests/test_milestone_values.py` keeps the two in step. These 14 have no
value, so they show progress but don't affect suggestions:

| Card | Milestones | Why |
|---|---|---|
| icici-coral | 9 | ICICI's Coral, rewards and MITC pages give no rupee value per point |
| idbi-winnings-rupay-select | 2 | IDBI's FAQ says "1 Delight Point = 0.25 paisa"; a 2015 PDF for another card says ₹0.25. Ask IDBI |
| indusind-legend | 1 | T&C: "within one year from the date of credit card issue", so maybe first year only. Ask IndusInd |
| hdfc-tata-neu-infinity | 1 | Lounge vouchers: no price stated by the bank |
| sc-rewards | 1 | Not a lump sum: extra points on spend above ₹20,000. Needs an earn tier, not a milestone |

Counted, with a caveat: **amex-mrcc** needs a one-time enrolment in the Amex app; **hdfc-diners-black-metal** uses
₹1 per point, HDFC's "up to" rate on SmartBuy travel; **au-altura-plus** doesn't define "eligible spends"; **sbi-elite**,
**yes-essence** list no milestone exclusions.

## Card status

- **hdfc-swiggy**: HDFC is moving holders to Swiggy Ornge / BLCK and says this card will be discontinued.
  Add the new cards when their T&C are published.
- **amex-mrcc**: Amex has paused new card applications in India. Existing holders are unaffected.

## Rules the schema/engine can't express yet

These are bank rules we know about but can't model. Each is under-counted or over-counted today.

| Rule type | Cards | Today | Fix (engine + schema, additive) |
|---|---|---|---|
| Per-rule minimum spend (10% on Swiggy only from ₹249) | hdfc-swiggy | **Modelled** (`earn[].min_txn_inr`) | Done |
| A merchant-specific earn that beats an MCC exclusion (bills via Google Pay / Amazon Pay) | axis-ace, icici-amazonpay | Shows ₹0 instead of 5% / 2% | Engine supports `earn[].ignores_exclusions`, but the payee resolves to the biller, not Google Pay, so the rule can't match yet |
| Fees that start once a **cycle or monthly total** passes a threshold | almost all | **Modelled** for HDFC (monthly, fee on the whole total). SBI/Axis: basis not stated, still per payment | `surcharges[].period_threshold_inr` + `basis` |
| Flat-rupee fees (₹199 on rent) | sbi-cashback, sbi-simplyclick | **Modelled** (`surcharges[].flat_inr`) | Done |
| Fee caps (1% up to ₹3,000 / ₹4,999) | hdfc-millennia, hdfc-swiggy, hdfc-tata-neu-infinity | **Modelled** (`surcharges[].max_inr`) | Done |
| International spends: no rewards (ICICI) / 10X (IDFC) | icici-amazonpay, idfc-first-millennia | **Modelled** (`match.international`) | Done |
| Bonus for N transactions a month (Amex: 4 × ₹1,500) | amex-mrcc | Engine supports it (`milestones[].payments`, app 0.1.3) | Enter the MRCC milestone once its value and terms are re-checked on Amex's page |
| Per-payment tiers (UPI 1X up to ₹2,000, 3X above) | idfc-first-millennia | No UPI rule | `earn[].tiers` |
| Caps on the cardholder's **statement quarter** | axis-flipkart | Uses the calendar quarter | `period: statement_quarter` |
| Brand rate limited to one of its MCCs (Uber 5% only on 4121) | hdfc-millennia | **Modelled** (`match.require_all`) | Done |
| Accelerated earn after a monthly spend level (Magnus: 35 points per ₹200 above ₹1.5 lakh a month; from 1 Jan 2027, 24 per ₹200 capped at 20,000 points) | axis-magnus | Counts 12 per ₹200 on all spends, so above ₹1.5 lakh a month Magnus is under-valued | New earn field: rate after a period spend threshold |
| Fee waiver by bank relationship, not spend (Magnus from 1 Jul 2027: ₹30 lakh TRV in 9 of 12 months) | axis-magnus-2027-07 | Fee always counted | Leave: Clutch can't see balances |
| Context the MCC can't show (education via CRED, SmartBuy, gift cards, EMI, tolls) | most | Ignored | Needs channel/partner data, not MCCs |
| Thresholds that are strictly "above" (fee only over ₹1,000) | sbi-*, hdfc fuel, icici fuel/utilities | **Modelled** (`surcharges[].strictly_above`) where the bank's text says exceeding/more than (17 surcharges) | Axis "from", HDFC utilities, ICICI transport/wallet and YES Kiwi wording not yet confirmed |

## Shared tables

- `pipeline/catalogue/upi_credit_blocked.json`: Annexure F of the NPCI UPI Consolidated Circular
  (18 Sep 2026), "RuPay Credit Card on UPI" column. P2P and P2PM are blocked separately (§25.4);
  the engine blocks every person payee.
- `pipeline/catalogue/mcc_categories.json`: **Clutch's own labels** for standard ISO 18245 merchant
  codes. This is not a bank fact; review it quarterly.
- `pipeline/catalogue/merchants.json`: brand ids used by the earn rules. **No UPI handles or MCCs
  yet**: we haven't verified any. A known store is found by name until we have them.

## Found during source verification (2026-11-30)

Ten independent checkers re-read every cited source and found **0 mismatches**. Their notes:

- **Rounding** (now modelled): SBI Cashback and ICICI Amazon Pay credit whole rupees per
  transaction, rounded down (`reward_rounding: rupee_down`). Other banks don't say how they round.
- **MCC 6012** was dropped from mapped "cash" exclusions: it covers financial institutions
  generally, not just cash advances. It stays on sbi-cashback, where the bank lists it by code.
- hdfc-millennia: networks set to unknown (`[]`). The only source was a stale features page.
- icici-amazonpay: the MITC fee table says 1.99% forex, but a footnote in the same MITC still says
  "currently 3.50%". We use the fee table.
- sbi-simplyclick: 10X only applies to payments in rupees; "online" depends on the acquirer's flag;
  fuel exclusion by MCC also blocks online fuel payments (the T&C says offline fuel only).
- sbi-cashback, sbi-simplyclick: the 3.5% Dynamic Currency Conversion fee isn't modelled.
- hdfc-swiggy: gift cards and groceries bought at the 5% merchants earn nothing (not modelled; overstates).
- hdfc-tata-neu-infinity: merchant EMI on partner brands earns 1.5%, not 5% (not modelled; overstates).
- idfc-first-millennia: the rent fee applies to domestic payments only.
- axis-flipkart: "Stoga by FITPASS" is on the 4% preferred list but not in the merchant table.
- axis-ace: tolls (MCC 4784) added to exclusions; gift cards have no MCC.

## Offers (first entry, 2026-12-01)

22 offers from the banks' own offer pages and T&C (ICICI 9, Axis 10, SBI 3). Checked against the
sources by `validate_numbers.py` and reviewed in a PR.

- **HDFC: 0 offers.** Its merchant listings are gift-voucher or SmartBuy-portal deals, need coupon
  codes shown only on third-party pages, or apply to single products (iPhone 17 Pro at Croma). Nearly
  all say "all cards except co-branded": enter future ones with
  `excluded_card_ids: ["hdfc-swiggy", "hdfc-tata-neu-infinity"]`.
- **EMI-only offers** (most SBI and ICICI ones) are listed but never added to a suggestion's value:
  Clutch doesn't suggest EMI.
- **"Up to ₹X off" with no percent** (Axis Swiggy, Zomato, Blinkit, Cleartrip and Yatra flights):
  valued at ₹0 until the bank states the discount.
- **"Up to X%"** (ICICI MakeMyTrip): stored as X%, which may overstate. These offers exclude the only
  ICICI card in the catalogue (Amazon Pay), so no user sees them yet.
- **Flights vs hotels, domestic vs international:** the schema can't tell them apart; the
  category is only in the title. Offers apply at merchant level.
- **Start dates:** Axis Cleartrip and Yatra state only an end date, so the start is the date we
  verified the offer (2026-12-01).
- **Product-limited offers** (a single phone model) are skipped. A `products` field would let them
  be listed as display-only.

## Offers round 2 (2026-12-04, via the user's Chrome)

| Bank | Result | Why / next step |
|---|---|---|
| American Express | **6 added** (IGP, Interflora, Benetton, William Penn, Shop Express, Delhi & Hyderabad Duty Free) | Source: Amex Offers Hub pages for the MRCC; crawlable, so the daily crawl keeps them fresh |
| American Express | Skipped: Apple, CKC | Discount depends on the product/bill tier ("up to ₹15,000" on eligible products; CKC tiers by jewellery type). One offer record can't express it without guessing |
| American Express | Skipped: dining | Per-restaurant, per-city offers; the merchant table can't match them |
| American Express | Expired before capture: BigBasket, Croma, Digi1, Tata CLiQ Fashion/Luxury | — |
| HDFC | None | SmartBuy lists offers only after mobile + OTP sign-in, and most apply only when buying through SmartBuy. Needs the user to sign in, or skip |
| IDFC FIRST | None | Credit-card offers are on idfcfirstrewards.poshvine.com, which does not load in the user's Chrome. Debit offers page (idfcfirst.bank.in/offers/debit-offers) is public, not yet read |
| YES | None | Offer T&Cs are PDFs (Chrome can't read their text; saving them needs a download). Most were November-only (`*_november_26.pdf`), so likely ended. Goibibo (Thursdays to 31 Dec) varies by booking type (12% domestic flights, 10% international, 15% hotels…), which one offer record can't express |
| AU | Not started | — |
| YES Kiwi (card) | **Validator: no snapshot** for its 3 PDFs (key fact statement, MITC, Klick user guide) | YES blocks the crawler and the manual capture didn't include these PDFs. Capture them in the user's browser |

Also fixed: `validate_numbers.py` with no arguments checked nothing and printed OK; it now checks every record. CI runs it on pushes to main as well as PRs.

## Kotak 811 Debit Card (2026-12-09)
- The virtual card is free; only the physical card costs ₹399 a year. The catalogue has one fee, so virtual-only users see a fee they never pay.
- Network and fuel surcharge: not stated on Kotak's pages; left out.
- The ₹100 a month activation voucher (first 3 months of a new card) is left out: new cards only.

## IndusInd fuel and transport fees (2026-12-09)
From 15 June 2026: "1% Fee + GST on cumulative fuel transactions exceeding" ₹30,000 a statement cycle (Legend, Platinum RuPay), and on transport
(MCC 4111, 4112, 4784, 4131) "exceeding ₹40,000". The MITC doesn't say whether the 1% is on the whole cycle's spend or only the part above the limit,
so these are not in the card rules (shown in the feed only). Source: MITC_Premium.pdf.

## Scapia (added 2026-12-10)

- Source: Federal Bank cardholder agreement v10 (27 Feb 2026), linked from scapia.cards and hosted on Scapia's file host. federal.bank.in shows a bot check (CAPTCHA) even in a browser, so the newer MITC v12 / agreement v14 couldn't be read: re-check when it loads.
- Left out: 20% rewards on travel booked in the Scapia app (no merchant entry for the Scapia app yet); utility/telecom and fuel fees above ₹50,000 a cycle (the agreement doesn't say whether the 1% is on all of it or only the excess); rounding of rewards (₹48 → 5 and ₹52 → 5, i.e. nearest; the schema only has rupee_down).
- Conflicts: RuPay earn "more than ₹500" (agreement) vs "₹500 or more" (scapia.cards); lounge unlock combined across Visa and RuPay (scapia.cards) vs per card (agreement). The agreement is used.
- Not added: the BOBCARD and Axis Bank Scapia cards.

## Points expiry (2026-12-11)
Entered from the bank's own text for 8 cards: SBI BPCL Octane, Elite, SimplyClick (24 months, SBI Card MITC); IDFC FIRST Classic, Millennia,
Select (24 months, IDFC MITC); Amex Platinum Travel and IndusInd Legend (never, while the card is active).
- HDFC: the MITC states validity per card variant, but the captured PDF text is in two jumbled columns. Read the PDF by hand.
- IDFC Millennia's product page still says "never expire" beside "valid for 24 months"; the MITC (24 months, from the June 2026 cycle) is used.
- Amex MRCC, Kotak, AU, YES, Standard Chartered, Axis, Federal (Scapia): no expiry sentence in the pages captured. Needs their reward T&Cs.

## UPI-app cashback and POP (2026-12-11)
- super.money: only "up to 5%" cashback on merchant UPI, no cap or minimum stated. Skipped (value can't be pinned down).
  Its card partners: Axis Bank SuperMoney (3% on UPI via super.money, 1% other) and Utkarsh superCard (rates only in Utkarsh's MITC PDF); add from the banks' own pages.
- POP / POP YES Bank card: popclub.co.in didn't resolve; POPcoin's ₹ value isn't stated by the bank. Skipped.

## Reward portals (2026-12-22)

- HDFC SmartBuy rates come from its December 2026 terms (`offers.smartbuy.hdfc.bank.in/offer_details/smartbuy/15282`, "Expires On: 31-12-2026"), saved by hand in `manual/hdfc/` because the page is built by JavaScript. Re-read it each month.
- Regalia Gold left out: SmartBuy's table names "Regalia, Diners Privilege, BizPower", not Regalia Gold. Add it if HDFC confirms the card is in that column.
- Tata Neu cards left out (SmartBuy points them to separate Tata Neu offers).
- SmartBuy caps count accelerated points only, with base points on top. Clutch counts the whole rate against the cap, so near the cap it slightly under-counts. The "other credit card" 5% is also counted without the card's base rate on top. Both err low.
- Clutch can't tell a flight from a hotel on MakeMyTrip, Cleartrip, EaseMyTrip or Yatra, so those get the flight rate (the lower one). Goibibo, IRCTC trains and buses aren't in `merchants.json` yet.
- Not started: ICICI iShop, SBI, Amex Reward Multiplier, other banks' portals.
- Bills: Infinia, Freedom and MoneyBack+ now carry HDFC's MITC fees (rent, fuel above ₹15,000, utilities above ₹50,000 a month). Their reward exclusions (rent, government, wallets…) aren't in their sources yet: until then Clutch may show rewards on bills these cards don't pay. Also no bill rules yet for icici-platinum-debit, idfc-first-classic, indusind-platinum-rupay, indusind-visa-platinum-debit, kotak-811-debit, yes-emi, yes-private (the IDFC and IndusInd pages list fees; next round).

## 2026-12-22, second round (fixed and still open)

- Fixed: Infinia point values (₹1 a point on flights and hotels, up to ₹0.30 as statement credit, from its own page); its rent, government, fuel and wallet exclusions and the 2,000-point caps on grocery, utilities and telecom (10,000 on insurance), from its reward-points terms.
- Fixed: Freedom and MoneyBack+ exclusions (fuel, rent, government, wallets, vouchers, cash) from their own terms; ICICI Platinum debit exclusions from ICICI's debit terms; IDFC Classic fees from the IDFC MITC ("₹20,000 on any other IDFC FIRST Bank credit card").
- Fixed: SmartBuy now cites the rules page HDFC links from the Regalia Gold page (valid to 31 Mar 2027). Regalia Gold added from its own SmartBuy page (5X flights, 10X hotels; 6.25% flight savings = 5X × 5 points per ₹200 × ₹0.50) with the "Regalia" cap of 4,000.
- Fixed: SmartBuy caps on points cards count accelerated points only (`counts: bonus`); 0.2.7 ignores this and errs low.
- Fixed: Goibibo, IRCTC and redBus in `merchants.json`; SmartBuy trains (3X / 1%) and buses (5X / 5%).
- Rule (gap 5): `travel` also holds Uber and Ola. No rule uses the category today; travel rules must use merchant lists or MCCs. A separate cab category would break 0.2.7 (it rejects unknown category names).
- Open: IDBI says "1 Delight Points=0.25 paisa" (likely ₹0.25, not used until IDBI confirms); ICICI's debit pages give no value per point.
- Open: IndusInd Platinum RuPay fees: the MITC's columns mix which cards are exempt; needs the bank's card page or a clean PDF. YES EMI and YES Private: no bill rules in our sources.
- Open: the 5% "other card" SmartBuy rate may come on top of the card's base rate; still counted without it.

## Remaining gaps re-checked (2026-12-22)
- **Amex Reward Multiplier: closed, nothing to add.** Amex's own notice (RM_Closure_5X.pdf): "Effective 30 September 2026, the Reward Multiplier program will be discontinued." ShopWise e-vouchers give "up to 5X", not a fixed rate, so skipped.
- **ICICI iShop: rates not added.** The iShop FAQ gives only "up to 6X" (flights, vouchers) and "up to 12X" (hotels), and ICICI says points "have a redemption value determined by the Bank" that varies by item, so Coral has no ₹ per point to value them. The iShop point caps are known (capping.pdf, from 1 Oct 2025: 15,000 a month / 8,000 a day for Coral and other credit cards; 1,100 / 500 for co-branded cards like Amazon Pay) and can go in once a rate and value are stated.
- **ICICI debit and credit point value: still open.** No ICICI page states one (see above).
- **IDBI point value: still open.** The credit card FAQ says "1 Delight Points=0.25 paisa"; the Imperium FAQ says "1 Point = Rs 0.25". Ask IDBI.
- **IndusInd Platinum RuPay bills:** MITC_Premium.pdf now read in full. Rent through apps: no fee on Platinum RuPay (it is in the exempt list). Utilities (above ₹25,000 a cycle), wallet loads (₹20,000), education through apps (₹45,000) and fuel (₹30,000): "1% Fee + GST on the cumulative spends … more than" the limit, which doesn't say whether the fee is on all of it or only the excess, so these stay out, like Legend's.
- **YES EMI and YES Private bills: still open.** yes.bank.in didn't answer (timeouts); retry the MITC (ybl_mitc_pdf.pdf, yes_private_mitc.pdf).
