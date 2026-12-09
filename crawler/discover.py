"""Find new cards: links that appear on a bank's "all cards" page.

Reads crawler/listings.txt, keeps each page's card links in
snapshots/listings.json and writes snapshots/new_links.json with the links
that are new since the last run. A page that fails keeps yesterday's links, so
a bad day never reports everything as new. The first sight of a page only
records it. A person decides which new links are cards and adds them.

    uv run python crawler/discover.py
"""

import asyncio
import datetime as dt
import json
import random
import re
import sys
from urllib.parse import urljoin, urlsplit

import httpx

from crawl import ROOT, SNAP, UA, public_only

CARDISH = re.compile(r"credit-?card|debit-?card|/cards?/", re.I)
SKIP = re.compile(r"apply|login|fees?-|charges|offers?|faq|terms|mitc|\.pdf$|compare|status|emi", re.I)


def card_links(base: str, html: str) -> list[str]:
    host = urlsplit(base).hostname
    out = set()
    for href in re.findall(r'href="([^"]+)"', html):
        u = urljoin(base, href).split("#")[0].split("?")[0].rstrip("/")
        p = urlsplit(u)
        if p.scheme == "https" and p.hostname == host and CARDISH.search(p.path) and not SKIP.search(p.path):
            out.add(u)
    return sorted(out)


async def main() -> int:
    lines = (ROOT / "crawler/listings.txt").read_text(encoding="utf-8").splitlines()
    pages = [x.strip() for x in lines if x.strip() and not x.startswith("#")]
    path = SNAP / "listings.json"
    old = json.loads(path.read_text()) if path.exists() else {}
    new, failed = {}, []
    async with httpx.AsyncClient(headers={"User-Agent": UA}, follow_redirects=True, timeout=30,
                                 event_hooks={"request": [public_only]}) as client:
        for page in pages:
            try:
                r = await client.get(page)
                r.raise_for_status()
                links = card_links(str(r.url), r.text[:8_000_000])
                if not links:
                    raise ValueError("no card links: page changed or blocked")
            except Exception as e:  # noqa: BLE001 - one bank failing must not stop the rest
                failed.append({"url": page, "error": str(e)[:200]})
                links = old.get(page, [])
            if page in old:
                added = sorted(set(links) - set(old[page]))
                if added:
                    new[page] = added
            if links:
                old[page] = links
            await asyncio.sleep(random.uniform(2, 5))
    SNAP.mkdir(exist_ok=True)
    path.write_text(json.dumps(old, indent=1, sort_keys=True) + "\n")
    (SNAP / "new_links.json").write_text(json.dumps(
        {"date": dt.date.today().isoformat(), "new": new, "failed": failed}, indent=1) + "\n")
    print(f"{len(pages)} list pages: {sum(map(len, new.values()))} new links, {len(failed)} failed")
    for f in failed:
        print("FAILED", f["url"], f["error"])
    return 1 if failed and len(failed) == len(pages) else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
