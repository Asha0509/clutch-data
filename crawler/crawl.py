"""Daily crawl of every source page the catalogue cites.

Polite by construction:
- reads robots.txt per host and skips what it disallows
- one request at a time per domain, 8 in flight overall
- 2–5 s random delay between hits to the same domain
- conditional GET (ETag / Last-Modified) + a sha256 of the extracted text,
  so unchanged pages cost almost nothing and skip extraction
- 3 retries with exponential backoff
- a User-Agent that names Clutch and links to this repo for contact

Writes snapshots/text/<slug>.txt for changed pages, snapshots/state.json, and
snapshots/changed.json (what changed today, what failed, and under "noise" the
pages whose text differs only in layout, menus or counters).

    uv run python crawler/crawl.py
    uv run python crawler/crawl.py --hosts www.sbicard.com,www.npci.org.in

Some banks block non-Indian IPs (GitHub's runners are abroad). Run those hosts
with --hosts from a laptop in India and commit snapshots/; CI keeps the rest.
"""

import asyncio
import datetime as dt
import hashlib
import io
import ipaddress
import json
import pathlib
import random
import re
import socket
import sys
import urllib.robotparser
from html.parser import HTMLParser
from urllib.parse import urlsplit
from xml.etree import ElementTree

import httpx

ROOT = pathlib.Path(__file__).resolve().parent.parent
SNAP = ROOT / "snapshots"
UA = "ClutchCatalogueBot/0.1 (+https://github.com/Asha0509/clutch-data)"
MAX_IN_FLIGHT = 8
DELAY = (2.0, 5.0)
RETRIES = 3
MAX_BYTES = 30_000_000

# Hosts the daily CI crawl can't reach. Crawl them with --hosts from India.
LOCAL_ONLY = {
    "www.sbicard.com": "times out from GitHub's (non-Indian) runners",
}
# Hosts that refuse crawlers: check by hand (NPCI list: monthly, per the plan).
MANUAL = {
    "www.npci.org.in": "403 for bots; check the UPI circular by hand monthly",
    "www.yes.bank.in": "no response to automated clients (Akamai); read in a browser, import with tools/import_manual.py",
    "www.au.bank.in": "HTML pages behind a Cloudflare challenge; PDFs crawl fine. Pages: tools/import_manual.py",
    "www.federal.bank.in": "Radware bot block on pages and PDFs (2026-12-10); read in a browser, import with tools/import_manual.py",
    "www.scapia.cards": "403 for automated clients (2026-12-10); read in a browser",
}

# MANUAL hosts whose PDFs still crawl fine.
PDFS_CRAWLABLE = {"www.au.bank.in"}


def sources():
    """Every source URL cited anywhere in catalogue/, and the announcement pages."""
    lines = (ROOT / "crawler/announcements.txt").read_text(encoding="utf-8").splitlines()
    urls = {x.strip() for x in lines if x.strip() and not x.startswith("#")}

    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get("url"), str) and "verified_at" in x:
                urls.add(x["url"])
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    for p in sorted((ROOT / "catalogue").rglob("*.json")):
        walk(json.loads(p.read_text(encoding="utf-8")))
    return sorted(urls)


def slug(url):
    host = urlsplit(url).hostname or "x"
    return f"{host}-{hashlib.sha1(url.encode()).hexdigest()[:10]}"


class _Text(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg"}

    def __init__(self):
        super().__init__()
        self.out, self._skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self._skip += 1
        elif tag in ("br", "p", "div", "li", "tr", "h1", "h2", "h3", "h4", "td", "th"):
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if not self._skip:
            self.out.append(data)


# RBI's feeds cover all of banking: keep what touches cards and payments.
_PAYMENTS = re.compile(
    r"\b(cards?|upi|prepaid|wallets?|digital payments?|payment systems?|e-?mandates?|recurring|tokeni[sz]ation|"
    r"authentication|card networks?|merchant discount)\b",
    re.I,
)


def feed_text(body: bytes) -> str:
    """Date, title and link of each matching item of an RSS feed."""
    get = lambda i, tag: re.sub(r"\s+", " ", i.findtext(tag) or "").strip()
    return "\n".join(
        f"{get(i, 'pubDate')} | {get(i, 'title')} | {get(i, 'link')}"
        for i in ElementTree.fromstring(body.strip()).iter("item")
        if _PAYMENTS.search(get(i, "title"))
    )


def to_text(body: bytes, content_type: str) -> str:
    if b"<rss" in body[:500]:
        return feed_text(body)
    if "pdf" in content_type or body[:5] == b"%PDF-":
        import pdfplumber

        # Close each page after reading it: pdfplumber caches every parsed
        # page, and a 100-page T&C PDF otherwise grows to gigabytes of RAM.
        out = []
        with pdfplumber.open(io.BytesIO(body)) as pdf:
            for page in pdf.pages:
                out.append(page.extract_text() or "")
                page.close()
        return "\n".join(out)
    if "json" in content_type:
        return json.dumps(json.loads(body), ensure_ascii=False, indent=1)
    p = _Text()
    p.feed(body.decode("utf-8", errors="replace"))
    text = "".join(p.out)
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", text)).strip()


# Numbers that are never card terms. The whole line must match.
_COUNTERS = re.compile(
    r"[\d,]+ people are interested|(\d+ )?mins? read \|?|(popular|kids|others) ?\d+|.*million and counting\.?",
    re.I,
)
# A short line with one of these can be a whole rule ("Nil", "Not on gift cards"): always kept.
_STATUS = re.compile(
    r"\b(nil|none|no|not|yes|n/?a|free|unlimited|waive\w*|exclu\w*|includ\w*|eligib\w*|ineligib\w*|"
    r"discontinu\w*|withdrawn?|suspend\w*|expir\w*|cap|capped|limit\w*|minimum|maximum|only|except)\b",
    re.I,
)
# So can these ("Rent payments" in a list of exclusions), unless the line is plainly a menu link.
_TOPIC = re.compile(
    r"\b(fees?|charges?|surcharge|interest|lounges?|rewards?|cash ?back|points?|fuel|petrol|rent|rental|wallets?|"
    r"jewell?ery|gold|gaming|education|utility|utilities|insurance|government|tax|tolls?|emi|railways?|grocer\w*|"
    r"dining|travel|entertainment|monthly|quarterly|yearly|annual\w*|daily|weekly)\b",
    re.I,
)
_MENU = re.compile(
    r"(categories ?)?view (all|more)\b.*|.*\b(loans?|calculators?|accounts?|cards?|deposits?|policy|services)"
    r"|(bajaj|hdfc|icici|tata)\b.*\binsurance( policy)?",
    re.I,
)
CHROME_PAGES = 3  # a short line on this many pages of one site is menu or footer


def _lines(text):
    return [t for t in (" ".join(x.split()) for x in text.splitlines()[1:]) if t]


def _short(line):
    return len(line.split()) <= 8


def short_lines(text):
    """Short lines without a digit: what menus and footers are made of."""
    return {t for t in _lines(text) if _short(t) and not re.search(r"\d", t)}


def meaning(text, chrome):
    """What is left of a snapshot once layout, menus and counters are gone.

    Anything not known to be noise stays: a false alarm costs a look, a miss
    costs money. Short lines keep their order, so two rates swapping places is
    still a change; a long line says what it is about, so a banner that only
    moves is not.
    """
    url, _, body = text.partition("\n")
    if ".pdf" in url.lower():
        return "".join(body.split())  # PDFs: ignore whitespace and line breaks only
    lines = [t for t in _lines(text) if not _COUNTERS.fullmatch(t)]
    value = [bool(_short(t) and re.search(r"\d", t) and re.search(r"₹|%|\brs\b|\dx\b", t, re.I)) for t in lines]

    def keep(i, t):
        if re.search(r"\d", t):
            return True
        if re.search(r"\| ?[\w ]*bank$", t, re.I):  # <title>, served on some days only
            return False
        # Next to a rate or an amount it may be its label ("Amazon" / "5%").
        beside = any(value[max(0, i - 1) : i + 2])
        return bool(
            t not in chrome or beside or _STATUS.search(t) or (_TOPIC.search(t) and not _MENU.fullmatch(t))
        )

    kept = [t for i, t in enumerate(lines) if keep(i, t)]
    squash = lambda ts: "".join("".join(ts).split())  # noqa: E731
    return squash(t for t in kept if _short(t)), sorted(squash(t) for t in kept if not _short(t))


def real_changes(old, new, snapshots):
    """URLs in [new] that changed in meaning. All arguments are {url: snapshot text};
    [snapshots] is every page we hold, used to tell a site's menu from its content."""
    seen = {}
    for url, text in snapshots.items():
        host = urlsplit(url).hostname
        # Menus differ between old and new, and pages switch on different days: count both.
        for t in short_lines(text) | short_lines(old.get(url, "")):
            n = seen.setdefault(host, {})
            n[t] = n.get(t, 0) + 1
    out = []
    for url, text in new.items():
        counts = seen.get(urlsplit(url).hostname, {})
        chrome = {t for t, n in counts.items() if n >= CHROME_PAGES}
        if not old.get(url) or meaning(old[url], chrome) != meaning(text, chrome):
            out.append(url)
    return out


async def public_only(request):
    """Refuse plain http and private addresses, on every redirect too: snapshots are public."""
    host = request.url.host
    # ponytail: the name is looked up again to connect, so a site that changes its
    # DNS in between gets through. Connect to the checked address if that matters.
    try:
        found = await asyncio.get_running_loop().getaddrinfo(host, 443, type=socket.SOCK_STREAM)
    except OSError as e:
        raise httpx.ConnectError(str(e), request=request) from e
    if request.url.scheme != "https" or not all(ipaddress.ip_address(a[4][0]).is_global for a in found):
        raise httpx.UnsupportedProtocol(f"not a public https address: {host}", request=request)


async def fetch(client, url, headers=None):
    """GET that gives up on a huge answer instead of filling the memory."""
    async with client.stream("GET", url, headers=headers) as r:
        body = bytearray()
        async for chunk in r.aiter_bytes():
            body += chunk
            if len(body) > MAX_BYTES:
                raise httpx.DecodingError("answer too large", request=r.request)
        head = [(k, v) for k, v in r.headers.multi_items() if k.lower() not in ("content-encoding", "content-length", "transfer-encoding")]
        return httpx.Response(r.status_code, headers=head, content=bytes(body), request=r.request)


class Polite:
    """One request at a time per host, with a random gap; robots.txt per host."""

    def __init__(self, client):
        self.client = client
        self.locks, self.last, self.robots = {}, {}, {}
        self.slots = asyncio.Semaphore(MAX_IN_FLIGHT)

    async def _robots(self, host, scheme):
        if host not in self.robots:
            rp = urllib.robotparser.RobotFileParser()
            try:
                r = await fetch(self.client, f"{scheme}://{host}/robots.txt")
                rp.parse(r.text.splitlines() if r.status_code == 200 else [])
            except httpx.HTTPError:
                rp.parse([])
            self.robots[host] = rp
        return self.robots[host]

    async def get(self, url, headers):
        u = urlsplit(url)
        lock = self.locks.setdefault(u.hostname, asyncio.Lock())
        async with self.slots, lock:
            if not (await self._robots(u.hostname, u.scheme)).can_fetch(UA, url):
                return "robots"
            wait = self.last.get(u.hostname, 0) + random.uniform(*DELAY) - asyncio.get_event_loop().time()
            if wait > 0:
                await asyncio.sleep(wait)
            try:
                for attempt in range(RETRIES):
                    try:
                        r = await fetch(self.client, url, headers)
                        if r.status_code < 500 and r.status_code != 429:
                            return r
                    except httpx.HTTPError:
                        if attempt == RETRIES - 1:
                            raise
                    await asyncio.sleep(2 ** (attempt + 1))
                return r
            finally:
                self.last[u.hostname] = asyncio.get_event_loop().time()


async def crawl(urls, state, client):
    polite = Polite(client)
    old, new, failed = {}, {}, []
    today = dt.date.today().isoformat()

    async def one(url):
        st = state.get(url, {})
        headers = {}
        if st.get("etag"):
            headers["If-None-Match"] = st["etag"]
        if st.get("last_modified"):
            headers["If-Modified-Since"] = st["last_modified"]
        try:
            r = await polite.get(url, headers)
        except httpx.HTTPError as e:
            failed.append({"url": url, "error": type(e).__name__})
            return
        if r == "robots":
            failed.append({"url": url, "error": "disallowed by robots.txt"})
            return
        if r.status_code == 304:
            st["checked_at"] = today
            state[url] = st
            return
        if r.status_code != 200:
            failed.append({"url": url, "error": f"HTTP {r.status_code}"})
            return
        try:
            text = to_text(r.content, r.headers.get("content-type", ""))
        except Exception as e:  # a bad PDF must not stop the crawl
            failed.append({"url": url, "error": f"extract: {type(e).__name__}"})
            return
        digest = hashlib.sha256(text.encode()).hexdigest()
        # A page that suddenly loses most of its text is usually a bot wall or
        # an error page, not a real change: keep the old snapshot, flag it.
        old_len = st.get("length") or 0
        if old_len and len(text) < old_len * 0.3:
            failed.append({"url": url, "error": f"text shrank {old_len} -> {len(text)} chars"})
            return
        if digest != st.get("sha256"):
            (SNAP / "text").mkdir(parents=True, exist_ok=True)
            path = SNAP / "text" / f"{slug(url)}.txt"
            if path.exists():
                old[url] = path.read_text(encoding="utf-8")
            new[url] = f"{url}\n\n{text}\n"
            path.write_text(new[url], encoding="utf-8")
        state[url] = {
            "etag": r.headers.get("etag"),
            "last_modified": r.headers.get("last-modified"),
            "sha256": digest,
            "length": len(text),
            "checked_at": today,
            "file": f"text/{slug(url)}.txt",
        }

    await asyncio.gather(*(one(u) for u in urls))
    # The raw text is always saved above; only pages that changed in meaning are flagged.
    snapshots = {
        u: p.read_text(encoding="utf-8")
        for u, st in state.items()
        if new and st.get("file") and (p := SNAP / st["file"]).exists()
    }
    changed = real_changes(old, new, snapshots)
    return changed, failed, sorted(new.keys() - set(changed))


def main():
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--hosts", help="comma-separated hosts to crawl (default: all)")
    a = ap.parse_args()
    urls = sources()
    if a.hosts:
        keep = set(a.hosts.split(","))
        urls = [u for u in urls if urlsplit(u).hostname in keep]
    else:
        def skip(u):
            h = urlsplit(u).hostname
            if h in PDFS_CRAWLABLE and ".pdf" in u.lower():
                return False
            return h in LOCAL_ONLY or h in MANUAL

        for h in sorted({urlsplit(u).hostname for u in urls if skip(u)}):
            print(f"SKIP {h}: {LOCAL_ONLY.get(h) or MANUAL[h]}")
        urls = [u for u in urls if not skip(u)]
    state_path = SNAP / "state.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    limits = httpx.Limits(max_connections=MAX_IN_FLIGHT)
    async def run():
        async with httpx.AsyncClient(
            headers={"User-Agent": UA}, follow_redirects=True, timeout=30, limits=limits,
            event_hooks={"request": [public_only]},
        ) as client:
            return await crawl(urls, state, client)

    changed, failed, noise = asyncio.run(run())
    SNAP.mkdir(exist_ok=True)
    state_path.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n")
    (SNAP / "changed.json").write_text(
        json.dumps({"date": dt.date.today().isoformat(), "changed": sorted(changed),
                    "noise": noise, "failed": failed, "total": len(urls)}, indent=1) + "\n")
    print(f"{len(urls)} sources: {len(changed)} changed, {len(noise)} only in layout, {len(failed)} failed")
    for f in failed:
        print("FAILED", f["url"], f["error"])
    # Every source failing means the crawl itself is broken: fail the job.
    sys.exit(1 if urls and len(failed) == len(urls) else 0)


if __name__ == "__main__":
    main()
