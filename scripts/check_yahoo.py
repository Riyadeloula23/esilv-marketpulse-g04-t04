import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from providers.yahoo_provider import YAHOO_SYMBOLS, fetch_yahoo_prices

keys = {"date", "ticker", "open", "high", "low", "close", "volume"}

series = {}

for ticker in ["AAPL", "SP500"]:
    rows = fetch_yahoo_prices(YAHOO_SYMBOLS[ticker], ticker, period="1mo", interval="1d")

    assert rows, f"No market data for {ticker}"

    for row in rows:
        assert set(row) == keys
        assert row["ticker"] == ticker
        assert row["close"] > 0
        date.fromisoformat(row["date"])

    series[ticker] = rows

    print(f"PASS - {ticker}: {len(rows)} observations")
    print("First row:", rows[0])
    print("Last row:", rows[-1])

a, b = align_series(series["AAPL"], series["SP500"])

assert len(a) == len(b) > 0

ar = calculate_period_return(a)
br = calculate_period_return(b)

assert calculate_base_100(a)[0]["value"] == 100
assert calculate_base_100(b)[0]["value"] == 100

print("\nProvider: Yahoo Finance via yfinance")
print("Instrument: AAPL")
print("Benchmark: SP500")
print("Lookback: 1 month")
print("Interval: Daily")
print(f"AAPL return: {ar:+.2f}%")
print(f"SP500 return: {br:+.2f}%")
print(f"Relative performance: {calculate_relative_performance(ar, br):+.2f} pts")

print("All Yahoo validations passed.")
