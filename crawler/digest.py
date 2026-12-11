"""Daily digest of what changed on bank pages, for a person to review.

After the crawl commits, prints Markdown: for each changed page, the added and
removed lines that carry a rupee amount, a percentage, a year or an
"effective" date, and the catalogue cards that cite that page. No LLM and
nothing published: a person reads it and enters real changes by hand.
"""
import difflib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MONEY = re.compile(
    r"₹|\brs\.?\s*\d|\binr\b|\d\s*%|\b20\d\d\b|effective|w\.?e\.?f|with effect|revis|discontinu",
    re.I,
)
MAX_LINES = 15


def interesting(old: str, new: str) -> list[str]:
    """Changed lines with money, %, years or effective dates, "+"/"-" first."""
    out = []
    for line in difflib.unified_diff(old.splitlines(), new.splitlines(), n=0, lineterm=""):
        if line[:1] not in "+-" or line[:3] in ("+++", "---"):
            continue
        text = " ".join(line[1:].split())
        if text and MONEY.search(text):
            out.append(line[0] + " " + text[:200])
    return out


def cards_citing() -> dict[str, list[str]]:
    """Source URL → ids of the cards whose facts cite it."""
    found: dict[str, set[str]] = {}

    def walk(node, card):
        if isinstance(node, dict):
            url = node.get("url")
            if isinstance(url, str):
                found.setdefault(url, set()).add(card)
            for v in node.values():
                walk(v, card)
        elif isinstance(node, list):
            for v in node:
                walk(v, card)

    for p in sorted((ROOT / "catalogue/cards").glob("*.json")):
        walk(json.loads(p.read_text()), p.stem)
    return {u: sorted(c) for u, c in found.items()}


def previous(file: str) -> str:
    """The snapshot before the latest commit that touched [file]."""
    path = f"snapshots/{file}"
    shas = subprocess.run(
        ["git", "log", "-2", "--format=%H", "--", path],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.split()
    if len(shas) < 2:
        return ""
    r = subprocess.run(["git", "show", f"{shas[1]}:{path}"], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def digest() -> str:
    changed = json.loads((ROOT / "snapshots/changed.json").read_text())
    state = json.loads((ROOT / "snapshots/state.json").read_text())
    cites = cards_citing()
    parts = []
    for url in changed.get("changed", []):
        file = state.get(url, {}).get("file")
        if not file or not (ROOT / "snapshots" / file).exists():
            continue
        lines = interesting(previous(file), (ROOT / "snapshots" / file).read_text())
        if not lines:
            continue
        cards = ", ".join(cites.get(url, [])) or "no card cites it yet"
        shown = "\n".join(lines[:MAX_LINES]).replace("```", "'''")  # page text can't close the fence
        more = f"\n…and {len(lines) - MAX_LINES} more lines" if len(lines) > MAX_LINES else ""
        parts.append(f"### {url}\nCards: {cards}\n```diff\n{shown}\n```{more}")
    return "\n\n".join(parts)


if __name__ == "__main__":
    print(digest())
