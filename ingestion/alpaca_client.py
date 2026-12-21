from __future__ import annotations

from datetime import datetime
from typing import Any

def build_bars_url(base_url: str, symbol: str) -> str:
    clean_base = base_url.strip().rstrip("/")
    clean_symbol = symbol.strip().upper()
    return f"{clean_base}/v2/stocks/{clean_symbol}/bars"


def normalize_bar(symbol: str, raw_bar: dict[str, Any]) -> dict[str, Any]:
    return {
        "symbol": symbol.strip().upper(),
        "timestamp_utc": raw_bar["t"],
        "open": raw_bar["o"],
        "high": raw_bar["h"],
        "low": raw_bar["l"],
        "close": raw_bar["c"],
        "volume": raw_bar["v"],
        "vwap": raw_bar.get("vw"),
    }