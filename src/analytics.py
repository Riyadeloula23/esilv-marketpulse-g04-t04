"""Provider-independent analytics. Returns are percentages, spreads are percentage points."""

import math
from datetime import date
from numbers import Real


def _validate_close(row):
    close = row.get("close")
    if isinstance(close, bool) or not isinstance(close, Real):
        raise ValueError("Closing prices must be numeric")
    if not math.isfinite(close) or close <= 0:
        raise ValueError("Closing prices must be finite and strictly positive")


def _finite_result(value):
    if not math.isfinite(value):
        raise ValueError("Financial result must be finite")
    return value


def index_by_date(prices):
    """Index one series without silently replacing duplicate observations."""
    indexed = {}
    for row in prices:
        day = row.get("date")
        try:
            valid = isinstance(day, str) and date.fromisoformat(day).isoformat() == day
        except ValueError:
            valid = False
        if not valid:
            raise ValueError("Observation dates must use YYYY-MM-DD")
        if day in indexed:
            raise ValueError(f"Duplicate observation date: {day}")
        indexed[day] = row
    return indexed


def _ordered_prices(prices):
    if not prices:
        raise ValueError("At least one price observation is required")
    for row in prices:
        _validate_close(row)
    if any("date" in row for row in prices):
        indexed = index_by_date(prices)
        return [indexed[day] for day in sorted(indexed)]
    # Price-only sequences are also useful for isolated financial calculations.
    return prices


def align_series(instrument_prices, benchmark_prices):
    instrument = index_by_date(instrument_prices)
    benchmark = index_by_date(benchmark_prices)

    common_dates = sorted(set(instrument) & set(benchmark))

    return ([instrument[date] for date in common_dates], [benchmark[date] for date in common_dates])


def calculate_period_return(prices):
    prices = _ordered_prices(prices)
    return _finite_result((prices[-1]["close"] / prices[0]["close"] - 1) * 100)


def calculate_relative_performance(instrument_return, benchmark_return):
    if not all(math.isfinite(value) for value in (instrument_return, benchmark_return)):
        raise ValueError("Returns must be finite")
    return _finite_result(instrument_return - benchmark_return)


def calculate_base_100(prices):
    prices = _ordered_prices(prices)
    first_close = prices[0]["close"]

    return [
        {
            "date": row["date"],
            "ticker": row["ticker"],
            "value": _finite_result(row["close"] / first_close * 100),
        }
        for row in prices
    ]


def calculate_daily_returns(prices):
    prices = _ordered_prices(prices)
    returns = []

    for index in range(1, len(prices)):
        previous = prices[index - 1]
        current = prices[index]

        value = _finite_result((current["close"] / previous["close"] - 1) * 100)

        returns.append(
            {
                "date": current["date"],
                "ticker": current["ticker"],
                "return": value,
            }
        )

    return returns


def calculate_best_worst_return(daily_returns):
    if not daily_returns:
        raise ValueError("At least one daily return is required")
    best = max(daily_returns, key=lambda row: row["return"])
    worst = min(daily_returns, key=lambda row: row["return"])

    return best, worst


def build_comparison_rows(instrument_prices, benchmark_prices):
    instrument, benchmark = align_series(instrument_prices, benchmark_prices)

    return [
        {"date": i["date"], "instrument_close": i["close"], "benchmark_close": b["close"]}
        for i, b in zip(instrument, benchmark, strict=False)
    ]


def build_base_100_comparison(instrument_prices, benchmark_prices):
    instrument, benchmark = align_series(instrument_prices, benchmark_prices)

    instrument_base = calculate_base_100(instrument)
    benchmark_base = calculate_base_100(benchmark)

    return [
        {"date": i["date"], "instrument": i["value"], "benchmark": b["value"]}
        for i, b in zip(instrument_base, benchmark_base, strict=False)
    ]
