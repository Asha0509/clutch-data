import asyncio
import pathlib
import sys

import httpx

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "crawler"))
import crawl  # noqa: E402


def run(urls, state, handler, tmp_path, monkeypatch):
    monkeypatch.setattr(crawl, "SNAP", tmp_path)
    monkeypatch.setattr(crawl, "DELAY", (0, 0))

    async def go():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as c:
            return await crawl.crawl(urls, state, c)

    return asyncio.run(go())


def test_conditional_get_and_change_detection(tmp_path, monkeypatch):
    seen = []

    def handler(req):
        if req.url.path == "/robots.txt":
            return httpx.Response(200, text="User-agent: *\nDisallow: /private\n")
        seen.append(dict(req.headers))
        if req.headers.get("if-none-match") == '"v1"':
            return httpx.Response(304)
        return httpx.Response(
            200,
            headers={"etag": '"v1"', "content-type": "text/html"},
            text="<html><script>x=1</script><p>5% cashback</p></html>",
        )

    state = {}
    url = "https://bank.example/card"
    changed, failed, _ = run([url], state, handler, tmp_path, monkeypatch)
    assert changed == [url] and failed == []
    text = (tmp_path / state[url]["file"]).read_text()
    assert "5% cashback" in text and "x=1" not in text

    # Second run sends If-None-Match, gets 304: nothing changed.
    changed, failed, _ = run([url], state, handler, tmp_path, monkeypatch)
    assert changed == [] and failed == []
    assert seen[-1]["if-none-match"] == '"v1"'


def test_robots_disallow_is_respected(tmp_path, monkeypatch):
    def handler(req):
        if req.url.path == "/robots.txt":
            return httpx.Response(200, text="User-agent: *\nDisallow: /private\n")
        raise AssertionError("must not fetch a disallowed page")

    changed, failed, _ = run(
        ["https://bank.example/private/terms"], {}, handler, tmp_path, monkeypatch
    )
    assert changed == []
    assert failed[0]["error"] == "disallowed by robots.txt"


def test_same_text_is_not_a_change(tmp_path, monkeypatch):
    def handler(req):
        if req.url.path == "/robots.txt":
            return httpx.Response(404)
        return httpx.Response(200, headers={"content-type": "text/html"}, text="<p>same</p>")

    state = {}
    url = "https://bank.example/a"
    assert run([url], state, handler, tmp_path, monkeypatch)[0] == [url]
    assert run([url], state, handler, tmp_path, monkeypatch)[0] == []


def test_a_page_that_loses_most_text_is_flagged_not_saved(tmp_path, monkeypatch):
    body = {"text": "<p>" + "offer terms " * 200 + "</p>"}

    def handler(req):
        if req.url.path == "/robots.txt":
            return httpx.Response(404)
        return httpx.Response(200, headers={"content-type": "text/html"}, text=body["text"])

    state = {}
    url = "https://bank.example/offer"
    assert run([url], state, handler, tmp_path, monkeypatch)[0] == [url]
    body["text"] = "<p>Login</p>"  # bot wall
    changed, failed, _ = run([url], state, handler, tmp_path, monkeypatch)
    assert changed == []
    assert "shrank" in failed[0]["error"]
    assert "offer terms" in (tmp_path / state[url]["file"]).read_text()


BANK = "https://bank.example/"
MENU = "Savings Offers\nInsta Help\nGold Loan\n"
CARD = "Amazon\n5%\nFuel\n1%\nNot eligible for rewards:\nRent\nAnnual fee ₹1,000, waived on spends of ₹1,00,000 a year\n"


def flagged(before, after, menu_before=MENU, menu_after=MENU, name="a"):
    """Is page [name] flagged when its text goes from before to after, on a site of four pages?"""
    url = BANK + name
    old = {url: f"{url}\n\n{menu_before}{before}"}
    new = {url: f"{url}\n\n{menu_after}{after}"}
    rest = {BANK + x: f"{BANK}{x}\n\n{menu_after}{MENU}Amazon\nFlipkart\nRent\nWallet loads\n" for x in "bcd"}
    return crawl.real_changes(old, new, {**rest, **new}) == [url]


def test_layout_menus_and_counters_are_not_changes():
    assert not flagged(CARD, CARD, menu_after="View All About Gold Loan\nInsta Help\nUsed Car Loan\n")
    assert not flagged(CARD + "54,166 PEOPLE ARE INTERESTED\n", CARD + "53,809 PEOPLE ARE INTERESTED\n")
    assert not flagged(CARD, CARD.replace("Annual fee ", "Annual  fee\u00a0").replace("\n", "\n \n"))
    assert not flagged(CARD, "Freedom Credit Card - Get More | HDFC Bank\n" + CARD)
    banner = "Read about the new rules for calls from 1600 numbers today\n"
    assert not flagged(banner + CARD, CARD + banner)


def test_rule_changes_are_still_flagged():
    for a, b in [
        ("5%", "3%"),  # rate
        ("₹1,000,", "₹1,500,"),  # fee
        ("₹1,00,000", "₹2,00,000"),  # limit
        ("₹1,000, waived on spends of ₹1,00,000 a year", "Nil"),
        ("5%\nFuel\n1%", "1%\nFuel\n5%"),  # two rates swap
        ("Amazon", "Flipkart"),  # both names are on every page of the site
        ("Rent\n", "Rent\nWallet loads\n"),  # a new exclusion
        ("Rent\n", ""),
        ("Not eligible", "Eligible"),
        ("1%\n", "1%\nEffective 1 January 2027\n"),  # date
        ("1%\n", "1%\nLounge visits stop for this card\n"),
    ]:
        assert a in CARD and flagged(CARD, CARD.replace(a, b, 1)), (a, b)


def test_pdf_ignores_only_whitespace():
    a = "Finance charges\n3.75% per month"
    assert not flagged(a, "Finance\ncharges 3.75%  per month", "", "", "t.pdf")
    assert flagged(a, a.replace("3.75", "3.6"), "", "", "t.pdf")
    assert flagged(a, a + "\nInsta Help", "", "", "t.pdf")


def test_noise_is_saved_but_listed_apart(tmp_path, monkeypatch):
    count = ["54,166"]

    def handler(req):
        if req.url.path == "/robots.txt":
            return httpx.Response(404)
        return httpx.Response(200, headers={"content-type": "text/html"},
                              text=f"<p>5% cashback</p><p>{count[0]} PEOPLE ARE INTERESTED</p>")

    state, url = {}, BANK + "card"
    assert run([url], state, handler, tmp_path, monkeypatch) == ([url], [], [])
    count[0] = "53,809"
    assert run([url], state, handler, tmp_path, monkeypatch) == ([], [], [url])
    assert "53,809" in (tmp_path / state[url]["file"]).read_text()


def test_rss_keeps_only_payment_items():
    body = b"""<?xml version="1.0"?><rss version="2.0"><channel><title>RBI card news</title>
    <item><title><![CDATA[Credit Card and Debit Card Directions]]></title><link>https://x/1</link>
      <pubDate>Tue, 08 Dec 2026</pubDate><description><![CDATA[<p>long</p>]]></description></item>
    <item><title>Auction of Government Securities</title><link>https://x/2</link></item></channel></rss>"""
    assert crawl.to_text(body, "text/xml") == "Tue, 08 Dec 2026 | Credit Card and Debit Card Directions | https://x/1"


def test_announcement_pages_are_crawled():
    assert "https://rbi.org.in/notifications_rss.xml" in crawl.sources()
