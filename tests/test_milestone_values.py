"""A points milestone's value_inr is derived: points x the rate the app's engine uses.

Fails when a card's point value changes and its milestones weren't updated.
"""

import json
import pathlib
import re

CARDS = pathlib.Path(__file__).resolve().parent.parent / "catalogue/cards"


def test_points_milestones_match_the_point_value():
    checked = 0
    for p in sorted(CARDS.glob("*.json")):
        card = json.loads(p.read_text(encoding="utf-8"))
        rates = card.get("point_value_inr") or {}
        # Same choice as pointValue() in the engine's score.dart.
        rate = rates.get("statement_credit", next(iter(rates.values()), None))
        for m in card.get("milestones") or []:
            points = re.match(r"([\d,]+) (?:bonus |EDGE REWARD )*points", m["label"])
            if not points or not m.get("value_inr"):
                continue
            assert rate, f"{card['id']}/{m['id']}: value without a point value"
            want = int(points[1].replace(",", "")) * rate
            assert abs(m["value_inr"] - want) < 1, f"{card['id']}/{m['id']}: expected {want}"
            checked += 1
    assert checked >= 10
