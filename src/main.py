"""Shared application result and terminal entry point."""

import argparse
import json
from pathlib import Path

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from providers.bloomberg_provider import fetch_bloomberg_prices, provider_label

PROVIDERS = ("bloomberg", "yahoo")
DATA_DIR = Path(__file__).resolve().parents[1] / "data/sample"


def load_instruments():
    """Resolve metadata independently of the working directory."""
    with (DATA_DIR / "instruments.json").open(encoding="utf-8") as file:
        return json.load(file)


def build_market_snapshot(provider="bloomberg"):
    """Acquire each series once and compute the common terminal/Dash contract."""
    if provider not in PROVIDERS:
        raise ValueError(f"Unknown provider: {provider}. Choose from {', '.join(PROVIDERS)}")
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    if provider == "yahoo":
        # The offline path does not require importing the network client.
        from providers.yahoo_provider import YAHOO_SYMBOLS, fetch_yahoo_prices

        def fetch(ticker):
            return fetch_yahoo_prices(YAHOO_SYMBOLS[ticker], ticker, period="1mo", interval="1d")

        label = "Yahoo Finance via yfinance"
    else:
        fetch = fetch_bloomberg_prices
        label = provider_label()

    a, b = align_series(fetch(instrument["ticker"]), fetch(benchmark["ticker"]))
    if not a:
        raise ValueError("No common market observations between the instrument and benchmark")
    if len(a) < 2:
        raise ValueError("At least two common observations are required for a period comparison")

    ar = calculate_period_return(a)
    br = calculate_period_return(b)
    return {
        "provider": label,
        "lookback": "1 month",
        "interval": "Daily",
        "instrument": instrument,
        "benchmark": benchmark,
        "instrument_return": ar,
        "benchmark_return": br,
        "relative_performance": calculate_relative_performance(ar, br),
        "instrument_base_100": calculate_base_100(a),
        "benchmark_base_100": calculate_base_100(b),
    }


def print_market_snapshot(snapshot):
    """Presentation only: no acquisition or financial recalculation."""
    rows = snapshot["instrument_base_100"]
    print("===== MARKETPULSE =====")
    print("Provider:", snapshot["provider"])
    for role in ("instrument", "benchmark"):
        asset = snapshot[role]
        print(f"{role.title()}: {asset['ticker']} - {asset['name']}")
    print("Lookback:", snapshot["lookback"])
    print("Interval:", snapshot["interval"])
    print(f"Common dates: {rows[0]['date']} to {rows[-1]['date']} ({len(rows)} observations)")
    if "APPROVED_SAMPLE" in snapshot["provider"]:
        print("Historical teaching sample. Not live Bloomberg data.")
    print(f"Instrument return: {snapshot['instrument_return']:+.2f}%")
    print(f"Benchmark return: {snapshot['benchmark_return']:+.2f}%")
    print(f"Relative performance: {snapshot['relative_performance']:+.2f} pts")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compare Apple with the S&P 500")
    parser.add_argument("--provider", choices=PROVIDERS, default="bloomberg")
    parser.add_argument("--json", action="store_true", help="Output the shared snapshot as JSON")
    args = parser.parse_args(argv)
    try:
        snapshot = build_market_snapshot(provider=args.provider)
    except (OSError, ValueError, RuntimeError, NotImplementedError) as exc:
        parser.exit(1, f"MarketPulse: {exc}\n")
    if args.json:
        print(json.dumps(snapshot, indent=2, allow_nan=False))
    else:
        print_market_snapshot(snapshot)


if __name__ == "__main__":
    main()
