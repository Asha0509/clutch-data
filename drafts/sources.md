# Where banks, RBI and NPCI announce changes

Read on 2026-12-08, from a laptop in India, with the crawler's own code (its User-Agent, robots.txt check and delays).
None of these are in the daily crawl yet. "Crawlable" means the page answered 200 and the text came through.
It was **not** tested from GitHub's servers abroad, where SBI Card is already known to time out.

## Worth adding first

| Who | URL | What it covers | Crawlable | robots.txt |
|---|---|---|---|---|
| ICICI | https://www.icici.bank.in/about-us/notice-board | Dated list of upcoming card, debit card and account changes, with links | Yes | Not blocked |
| ICICI | https://www.icici.bank.in/content/dam/icicibank/india/managed-assets/revamp-page-images/docs/pdf/credit-card-charges-updated-notice.pdf | One table of upcoming and past credit card changes: date, before, after, cards. The best source found | Yes | Not blocked |
| SBI Card | https://www.sbicard.com/en/customer-notices.page | Dated notices ("W.e.f. …", "Website Notice Date …") on rewards, fees and lounges | Yes from India. CI times out on this host (`LOCAL_ONLY`) | No rules found |
| HDFC | https://www.hdfc.bank.in/important-messages | Outages plus some card changes, e.g. UPI RuPay CashPoints from 1 January 2027. Long menu | Yes | Not blocked |
| IndusInd | https://www.indusind.bank.in/in/en/personal/credit-card-related/important-updates.html | Credit card changes by date. The latest seen in a quick look was April 2025 | Yes | Allows all |
| RBI | https://rbi.org.in/notifications_rss.xml | All RBI notifications, newest 8 December 2026. Most are not about cards: filter by title | Yes, but see below | No rules found |
| RBI | https://rbi.org.in/pressreleases_rss.xml | All RBI press releases, including draft rules | Yes, but see below | No rules found |

**RBI feeds need a small crawler change.** `to_text()` treats the feed as HTML, so titles come out with `<![CDATA[` marks, and most of the body is
lost (about 2,000 characters kept of 158,000 for notifications). Read `<item>` title, link and date with the standard XML parser instead.

## Useful, but weaker

| Who | URL | What it covers | Crawlable | robots.txt |
|---|---|---|---|---|
| HDFC | https://www.hdfc.bank.in/content/dam/hdfcbankpws/in/en/personal-banking/discover-products/cards/credit-cards/generic-mailer-tnc.pdf | "Updates on your credit card rewards, fees & charges": the 15 May 2026 changes. Whether the bank reuses this address is unknown | Yes | Not blocked |
| HDFC | https://www.hdfc.bank.in/credit-cards/services/personal-mitc | Page for the terms documents. The English PDF is already crawled | Yes | Not blocked |
| HSBC | https://www.hsbc.bank.in/important-notices/ | Notices, many old (2020, 2023) | Yes | No rules found |
| Axis | https://www.axis.bank.in/comprehensive-notice-board | Mostly general banking notices. No card change found on it | Yes | Not blocked; one Primus card PDF is blocked |
| Axis | https://www.axis.bank.in/important-links/credit-card/terms-and-conditions | Card terms, not announcements | Yes | As above |
| IDFC FIRST | https://www.idfcfirst.bank.in/notice-board | Mostly branch moves and hours. No card change found on it | Yes | Not blocked |
| Kotak | https://www.kotak.bank.in/en/personal-banking/cards/credit-cards/mitc-and-ca.html | Links to each card's terms, no dated list | Yes | Not blocked |
| Kotak | https://www.kotak.bank.in/en/customer-service/important-customer-information.html | General customer information, no card change found on it | Yes | Not blocked |
| Kotak811 | https://www.kotak811.bank.in/credit-cards/811-dream-different-credit-card-against-fd/terms-and-conditions | Already crawled. States changes with dates inside the terms | Yes | Not blocked |
| IDBI | https://www.idbi.bank.in/notice_to_customers.aspx and https://www.idbi.bank.in/announcements.aspx | General notices, no card change found on them | Yes | No rules found |
| Standard Chartered | https://www.sc.bank.in/important-information/ | Links to notices and terms, no dated card list | Yes | Blocks folders such as `/_document/`, not this page |

## Not crawlable, or nothing found

| Who | Tried | Result |
|---|---|---|
| NPCI | https://www.npci.org.in/what-we-do/upi/circular and https://www.npci.org.in/what-we-do/rupay/circulars | 403 for the crawler. Check by hand monthly, as now. The addresses could not be confirmed |
| YES | https://www.yes.bank.in/ | No answer (timed out). Read in a browser, as now |
| AU | https://www.au.bank.in/notice-board | 403, Cloudflare check. The address is a guess. AU's PDFs crawl fine |
| Federal | https://www.federal.bank.in/-/credit-card-tc-1 | Sent to a CAPTCHA page with status 200, so the crawler would save that page as if it were the terms. Do not add |
| OneCard | https://www.getonecard.app/ | Opens, but no notices page found |
| American Express | https://www.americanexpress.com/in/legal-disclosures/ | 404 (a guessed address). No announcements page found. The fee schedule PDF is already crawled |

"No rules found" means robots.txt gave no rules, or could not be read. The crawler treats both as allowed.
One-off notices also exist, such as HDFC's for BizBlack Metal (changes from 21 December 2026):
https://www.hdfc.bank.in/content/dam/hdfcbankpws/in/en/personal-banking/discover-products/cards/business-credit-cards/biz-black/pdfs/biz-black-customer-communication-3-nov-2026.pdf
Found by web search, not from a list page.
