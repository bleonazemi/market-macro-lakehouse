from __future__ import annotations

from typing import Any, Callable

JsonFetcher = Callable[[str, dict[str, Any], dict[str, str]], dict[str, Any]]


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


def fetch_bars(
        base_url: str,
        symbol: str,
        headers: dict[str, str],
        start: str,
        end: str,
        timeframe: str = "1Day",
        fetcher: JsonFetcher | None = None,
) -> list[dict[str, Any]]:
    url = build_bars_url(base_url, symbol)
    params: dict[str, Any] = {
        "timeframe": timeframe,
        "start": start,
        "end": end,
    }
    normalized_bars: list[dict[str, Any]] = []

    if fetcher is None:
        raise ValueError("fetcher is required to fetch bars")

    page_token: str | None = None

    while True:
        request_params = dict(params)
        if page_token:
            request_params["page_token"] = page_token
        
        payload = fetcher(url, request_params, headers)
        raw_bars = payload.get("bars", [])
        for raw_bar in raw_bars:
            normalized_bars.append(normalize_bar(symbol, raw_bar))

        page_token = payload.get("next_page_token")
        if not page_token:
            break
        
    return normalized_bars    