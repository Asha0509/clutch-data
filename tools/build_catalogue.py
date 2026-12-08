"""Assemble and validate catalogue.json from catalogue/.

    uv run python tools/build_catalogue.py              # build catalogue.json (new version)
    uv run python tools/build_catalogue.py --check      # validate only, write nothing
    uv run python tools/build_catalogue.py --check-card catalogue/cards/x.json

Inputs (all hand-entered or extracted, every fact with a source):
    catalogue/cards/*.json          one card each
    catalogue/offers/*.json         one offer each
    catalogue/merchants.json        [{id, names, upi_handles, mcc, category}]
    catalogue/mcc_categories.json   {"5411": "grocery", ...}
    catalogue/upi_credit_blocked.json  {"mccs": [...], "source": {...}}
    catalogue/changes.json          [announced changes the engine can price]
    catalogue/updates.json          [bank, RBI and UPI news for the feed, each approved by a person]
"""

import argparse
import datetime as dt
import glob
import json
import pathlib
import sys

import jsonschema

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "schema/catalogue.schema.json"
SRC = ROOT / "catalogue"
OUT = ROOT / "catalogue.json"


def load(p, default=None):
    p = pathlib.Path(p)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def sanity(cat):
    """Bounds the schema can't express. Returns a list of problems."""
    errs = []
    merchant_ids = {m["id"] for m in cat.get("merchants", [])}
    for c in cat["cards"]:
        cid = c["id"]
        cap_ids = {x["id"] for x in c.get("caps", [])}
        for i, r in enumerate(c["earn"]):
            rate = r.get("rate_pct")
            if rate is not None and not 0 <= rate <= 20:
                errs.append(f"{cid}: earn[{i}] rate {rate}% outside 0–20%")
            if r.get("cap_id") and r["cap_id"] not in cap_ids:
                errs.append(f"{cid}: earn[{i}] cap_id {r['cap_id']} not in caps")
            for m in r["match"].get("merchants", []):
                if merchant_ids and m not in merchant_ids:
                    errs.append(f"{cid}: earn[{i}] merchant '{m}' not in merchants.json")
        if c["earn"] and not any(r["match"].get("default") for r in c["earn"]):
            errs.append(f"{cid}: no default earn rule")
        for x in c.get("caps", []):
            if x.get("limit_inr") is not None and x["limit_inr"] <= 0:
                errs.append(f"{cid}: cap {x['id']} must be > 0")
            if x.get("limit_inr") is None and x.get("limit_points") is None and x.get("limit_spend_inr") is None:
                errs.append(f"{cid}: cap {x['id']} has no limit")
        pts = any(r.get("points") is not None for r in c["earn"])
        if pts and not c.get("point_value_inr"):
            # Allowed (some banks state no ₹ value): the engine counts its points as ₹0.
            print(f"WARNING {cid}: points card without point_value_inr; its points count as ₹0")
    for o in cat.get("offers", []):
        if o["valid"]["to"] < o["valid"]["from"]:
            errs.append(f"{o['id']}: valid.to before valid.from")
        if merchant_ids and o["merchant"] not in merchant_ids:
            errs.append(f"{o['id']}: merchant '{o['merchant']}' not in merchants.json")
    card_ids, change_ids = {c["id"] for c in cat["cards"]}, {c["id"] for c in cat.get("changes", [])}
    seen = set()
    for u in cat.get("updates", []):
        if u["id"] in seen:
            errs.append(f"{u['id']}: update id used twice")
        seen.add(u["id"])
        errs += [f"{u['id']}: unknown card '{x}'" for x in u.get("card_ids", []) if x not in card_ids]
        if u.get("change_id") and u["change_id"] not in change_ids:
            errs.append(f"{u['id']}: unknown change '{u['change_id']}'")
    # A card id may repeat only as dated versions whose ranges don't overlap.
    by_id = {}
    for c in cat["cards"]:
        by_id.setdefault(c["id"], []).append(
            (c.get("effective_from") or "0000-00-00", c.get("effective_to") or "9999-99-99")
        )
    for cid, ranges in by_id.items():
        ranges.sort()
        for (_, end), (start, _) in zip(ranges, ranges[1:]):
            if start <= end:
                errs.append(f"{cid}: versions overlap (one ends {end}, the next starts {start})")
    return errs


def validate(cat):
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    v = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
    errs = [f"{'/'.join(map(str, e.absolute_path))}: {e.message}" for e in v.iter_errors(cat)]
    return errs + (sanity(cat) if not errs else [])


def build():
    today = dt.date.today()
    prev = load(OUT, {})
    n = 1
    if prev.get("version", "").startswith(today.strftime("%Y.%m.%d")):
        n = int(prev["version"].split("-")[1]) + 1
    return {
        "version": f"{today:%Y.%m.%d}-{n}",
        "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mcc_categories": load(SRC / "mcc_categories.json", {}),
        **({"upi_credit_blocked": b} if (b := load(SRC / "upi_credit_blocked.json")) else {}),
        "merchants": load(SRC / "merchants.json", []),
        "cards": [load(p) for p in sorted(glob.glob(str(SRC / "cards/*.json")))],
        "offers": [load(p) for p in sorted(glob.glob(str(SRC / "offers/*.json")))],
        "changes": load(SRC / "changes.json", []),
        "updates": load(SRC / "updates.json", []),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check-card")
    ap.add_argument("--check", action="store_true", help="validate only")
    a = ap.parse_args()
    if a.check_card:
        cat = {"version": "2000.01.01-1", "generated_at": "2000-01-01T00:00:00Z",
               "cards": [load(a.check_card)]}
        errs = validate(cat)
    else:
        cat = build()
        errs = validate(cat)
        if not errs:
            if not a.check:
                OUT.write_text(json.dumps(cat, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(f"OK {cat['version']}: {len(cat['cards'])} cards, {len(cat['offers'])} offers")
    for e in errs:
        print("ERROR", e)
    if a.check_card and not errs:
        print("OK", a.check_card)
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
