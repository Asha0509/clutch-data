"""Import pages a person read in their own browser (sites that refuse crawlers).

    uv run python tools/import_manual.py manual/yes/pages.json

The JSON is {"captured_at": ISO, "source": str, "pages": [{"url", "title", "text", "pdfs"}]}.
Each page's text becomes snapshots/text/<slug>.txt and a state.json entry, exactly as the crawler
writes them, so validate_numbers.py checks records against what the person saw.
"""

import hashlib
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
SNAP = ROOT / "snapshots"


def slug(url: str) -> str:  # same as crawler/crawl.py
    return f"{urlsplit(url).hostname}-{hashlib.sha1(url.encode()).hexdigest()[:10]}"


def main(paths: list[str]) -> int:
    state = json.loads((SNAP / "state.json").read_text())
    n = 0
    for p in paths:
        d = json.loads(Path(p).read_text())
        day = d["captured_at"][:10]
        for page in d["pages"]:
            text = page["text"].strip()
            if len(text) < 300:
                print(f"skip (too short): {page['url']}")
                continue
            f = f"text/{slug(page['url'])}.txt"
            (SNAP / f).write_text(text + "\n")
            state[page["url"]] = {
                "checked_at": day,
                "file": f,
                "length": len(text),
                "sha256": hashlib.sha256(text.encode()).hexdigest(),
                "manual": d.get("source", "browser"),
            }
            n += 1
    (SNAP / "state.json").write_text(json.dumps(state, indent=1, sort_keys=True) + "\n")
    print(f"imported {n} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
