import asyncio
import pathlib
import sys

import httpx
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "crawler"))
import crawl  # noqa: E402


@pytest.mark.parametrize("url", ["https://127.0.0.1/x", "https://192.168.1.1/", "https://169.254.169.254/", "http://8.8.8.8/"])
def test_redirect_to_a_private_or_http_address_is_refused(url):
    def site(request):
        return httpx.Response(302, headers={"location": url})

    async def go():
        async with httpx.AsyncClient(transport=httpx.MockTransport(site), follow_redirects=True,
                                     event_hooks={"request": [crawl.public_only]}) as c:
            await crawl.fetch(c, "https://8.8.8.8/")

    with pytest.raises(httpx.UnsupportedProtocol):
        asyncio.run(go())


def test_huge_answer_is_dropped(monkeypatch):
    monkeypatch.setattr(crawl, "MAX_BYTES", 10)

    async def go():
        async with httpx.AsyncClient(transport=httpx.MockTransport(lambda r: httpx.Response(200, content=b"x" * 11))) as c:
            await crawl.fetch(c, "https://8.8.8.8/")

    with pytest.raises(httpx.DecodingError):
        asyncio.run(go())
