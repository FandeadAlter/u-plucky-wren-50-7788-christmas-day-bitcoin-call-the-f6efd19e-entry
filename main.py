#!/usr/bin/env python3
"""Christmas Day Bitcoin call entry for make.fun.

Writes the tight BTC outlook to /output/entry.txt (UTF-8, 1-800 chars).
"""
import re
from pathlib import Path

ENTRY = (
    "BTC trades near $47,000 on 8 Dec, up about 17% from Saturday's ~$40,800 low, "
    "its weakest since Jan 2024, yet still down ~47% in 2026. That bounce looks like "
    "short-covering after >$5.6B in mostly long liquidations, not fresh demand: US spot "
    "ETFs lost $535.7M Friday and $1.8B last week (Farside). Into year-end, three drivers "
    "matter: whether ETF flows stabilise, holiday liquidity thinning around Christmas, and "
    "macro risk appetite after a brutal drawdown. With sellers exhausted near $41k but no "
    "inflow catalyst yet, I expect consolidation rather than a V-reversal. Christmas Day "
    "call: $48,000, range $43,000-$53,000, 55% confidence. Invalidation: a daily close "
    "below $40,800 reopens downside; sustained ETF inflows plus a close above $53,000 "
    "would flip me bullish."
)


def _money(value: str) -> int:
    return int(value.replace(",", ""))


def validate_entry(entry: str) -> None:
    """Fail fast if the entry would miss the gate or its required call."""
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert 1 <= len(entry) <= 800, len(entry)

    call = re.search(r"Christmas Day call: \$([\d,]+)", entry)
    price_range = re.search(r"range \$([\d,]+)-\$([\d,]+)", entry)
    confidence = re.search(r"(\d{1,3})% confidence", entry)
    assert call, "missing Christmas Day call"
    assert price_range, "missing price range"
    assert confidence, "missing confidence"
    assert "Invalidation:" in entry, "missing invalidation"

    low, high = (_money(price_range.group(1)), _money(price_range.group(2)))
    assert low < _money(call.group(1)) < high, "call must sit inside the range"
    assert 0 <= int(confidence.group(1)) <= 100, "confidence out of bounds"


def main() -> None:
    validate_entry(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"\n[{len(ENTRY)} chars -> {out}]")


if __name__ == "__main__":
    main()
