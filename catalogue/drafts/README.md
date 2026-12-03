# Drafts: not published

Records here are verified from official PDFs but miss their earn rules, so the app would score their
rewards as ₹0 and steer users away from them. They move to `catalogue/cards/` once the missing facts
are filled from the bank's own pages (each card's gaps file says what's missing).

- `au-*.json`: au.bank.in HTML pages sit behind a Cloudflare challenge; only AU's PDFs were readable
  (2026-12-03). Save the card pages from a browser to finish them.

## YES Bank points cards (2026-12-03) — published the same day once redemption_rules.pdf was saved; only Novio (coins) remains

Earn rules are verified from the card pages, but the ₹ value per point isn't on them (it's in
`https://www.yes.bank.in/pdf?name=redemption_rules.pdf` and the per-card value charts). Published, they
would score as earning ₹0. Move each back to `catalogue/cards/` once `point_value_inr` is filled from that PDF.

## AU Bank (updated 2026-12-03)

Card pages were saved from a browser (`manual/au/pages.json`). Published: Altura, Altura+, SPONT, InstaPay (plus CA,
CheQ, Prathama). The rest stay here because their pages give only bonus or "up to" rates with no base rate
(Ananta, Laksya, CS, Tejas, Vetta, Zenith, Zenith+, Traverse, NOMO), partner currencies without a ₹ value (Kosmo,
Zaggle, ixigo, Paytm), app-bought features (LIT), or no saved page (Xcite, Xcite Ace, Xcite Ultra, Business
Cashback). Each card's gaps file lists exactly what's missing.
