"""Shared validation for the canonical daily market-data contract."""

import math
from datetime import date

LOOKBACKS = {
    "1mo": "1 month",
    "3mo": "3 months",
    "6mo": "6 months",
    "1y": "1 year",
    "5y": "5 years",
}


def normalize_market_rows(rows, expected_ticker):
    """Validate complete OHLCV rows, sort dates and reject ambiguous/missing data."""
    normalized = []
    dates = set()
    for row in rows:
        try:
            day = row["date"]
            if not isinstance(day, str) or date.fromisoformat(day).isoformat() != day:
                raise ValueError("Dates must use YYYY-MM-DD")
            if row["ticker"] != expected_ticker:
                raise ValueError(f"Expected ticker {expected_ticker}")
            prices = {}
            for key in ("open", "high", "low", "close"):
                if isinstance(row[key], bool):
                    raise ValueError(f"Invalid {key} price")
                prices[key] = float(row[key])
                if not math.isfinite(prices[key]) or prices[key] <= 0:
                    raise ValueError(f"{key} must be finite and strictly positive")
            if not (
                prices["low"] <= min(prices["open"], prices["close"])
                and max(prices["open"], prices["close"]) <= prices["high"]
            ):
                raise ValueError("Inconsistent OHLC price range")
            raw_volume = row["volume"]
            volume = float(raw_volume)
            if (
                isinstance(raw_volume, bool)
                or not math.isfinite(volume)
                or volume < 0
                or not volume.is_integer()
            ):
                raise ValueError("Volume must be a non-negative integer")
        except (KeyError, TypeError, ValueError, OverflowError) as exc:
            raise ValueError(f"Invalid market observation for {expected_ticker}: {exc}") from exc
        if day in dates:
            raise ValueError(f"Duplicate observation date for {expected_ticker}: {day}")
        dates.add(day)
        normalized.append({"date": day, "ticker": expected_ticker, **prices, "volume": int(volume)})
    if not normalized:
        raise ValueError(f"No market observations for {expected_ticker}")
    return sorted(normalized, key=lambda row: row["date"])
