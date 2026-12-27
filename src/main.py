"""Shared application result and terminal entry point."""

import argparse
import json
from pathlib import Path

from analytics import (
    align_market_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
    calculate_risk_and_paths,
)
from providers import LOOKBACKS
from providers.bloomberg_provider import fetch_bloomberg_prices, provider_label

PROVIDERS = ("bloomberg", "yahoo")
DATA_DIR = Path(__file__).resolve().parents[1] / "data/sample"


def load_instruments():
    """Resolve metadata independently of the working directory."""
    with (DATA_DIR / "instruments.json").open(encoding="utf-8") as file:
        return json.load(file)


def add_market_options(parser):
    parser.add_argument("--provider", choices=PROVIDERS, default="bloomberg")
    parser.add_argument("--view", choices=("core", "growth-value"), default="core")
    parser.add_argument("--period", choices=LOOKBACKS, default="1mo")


def market_roles(snapshot):
    if "peer" in snapshot:
        return ("instrument", "peer", "benchmark")
    return ("instrument", "benchmark")


def build_market_snapshot(provider="bloomberg", *, view="core", period="1mo", include_risk=False):
    """Align the whole comparison once. The default retains the exact CORE keys."""
    if provider not in PROVIDERS:
        raise ValueError(f"Unknown provider: {provider}. Choose from {', '.join(PROVIDERS)}")
    if view not in ("core", "growth-value") or period not in LOOKBACKS:
        raise ValueError("Unsupported comparison or lookback")
    if provider == "bloomberg" and (view != "core" or period != "1mo"):
        raise ValueError(
            "The approved sample only covers Apple vs S&P 500 for one month. "
            "Use Yahoo Finance for other comparisons."
        )

    instruments = load_instruments()
    if view == "growth-value":
        instruments = {
            "instrument": {
                "ticker": "TSLA",
                "name": "Tesla",
                "currency": "USD",
                "market": "NASDAQ",
            },
            "peer": {
                "ticker": "BRK-B",
                "name": "Berkshire Hathaway",
                "currency": "USD",
                "market": "NYSE",
            },
            "benchmark": instruments["benchmark"],
        }

    if provider == "yahoo":
        from providers.yahoo_provider import YAHOO_SYMBOLS, fetch_yahoo_prices

        def fetch(ticker):
            return fetch_yahoo_prices(YAHOO_SYMBOLS[ticker], ticker, period=period, interval="1d")

        label = "Yahoo Finance via yfinance"
    else:
        fetch = fetch_bloomberg_prices
        label = provider_label()

    roles = market_roles(instruments)
    series = align_market_series(*(fetch(instruments[role]["ticker"]) for role in roles))
    if not series[0]:
        raise ValueError("No common market observations across the selected instruments")
    if len(series[0]) < 2:
        raise ValueError("At least two common observations are required for a period comparison")

    snapshot = {
        "provider": label,
        "lookback": LOOKBACKS[period],
        "interval": "Daily",
        **instruments,
    }
    for role, prices in zip(roles, series, strict=True):
        snapshot[f"{role}_return"] = calculate_period_return(prices)
        snapshot[f"{role}_base_100"] = calculate_base_100(prices)
        if include_risk or view == "growth-value":
            snapshot[f"{role}_risk"] = calculate_risk_and_paths(prices)

    for role in roles[:-1]:
        key = "relative_performance" if role == "instrument" else "peer_relative_performance"
        snapshot[key] = calculate_relative_performance(
            snapshot[f"{role}_return"], snapshot["benchmark_return"]
        )
    return snapshot


def print_market_snapshot(snapshot):
    """Presentation only: no acquisition or financial recalculation."""
    rows = snapshot["instrument_base_100"]
    print("===== MARKETPULSE =====")
    print("Provider:", snapshot["provider"])
    for role in market_roles(snapshot):
        asset = snapshot[role]
        print(f"{role.title()}: {asset['ticker']} - {asset['name']}")
    print("Lookback:", snapshot["lookback"])
    print("Interval:", snapshot["interval"])
    print(f"Common dates: {rows[0]['date']} to {rows[-1]['date']} ({len(rows)} observations)")
    if "APPROVED_SAMPLE" in snapshot["provider"]:
        print("Historical teaching sample. Not live Bloomberg data.")
    print(f"Instrument return: {snapshot['instrument_return']:+.2f}%")
    if "peer" in snapshot:
        print(f"Peer return: {snapshot['peer_return']:+.2f}%")
    print(f"Benchmark return: {snapshot['benchmark_return']:+.2f}%")
    print(f"Relative performance: {snapshot['relative_performance']:+.2f} pts")

    if "peer" in snapshot:
        print(f"Peer relative performance: {snapshot['peer_relative_performance']:+.2f} pts")
    for role in market_roles(snapshot):
        risk = snapshot.get(f"{role}_risk")
        if risk:
            volatility = risk["annualized_volatility"]
            vol = "N/A" if volatility is None else f"{volatility:.2f}%"
            print(
                f"{snapshot[role]['ticker']} | Annualized volatility: {vol} | "
                f"Max drawdown: {risk['max_drawdown']:.2f}%"
            )


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compare daily equity prices with the S&P 500")
    add_market_options(parser)
    parser.add_argument("--json", action="store_true", help="Output the shared snapshot as JSON")
    args = parser.parse_args(argv)
    try:
        snapshot = build_market_snapshot(
            provider=args.provider, view=args.view, period=args.period, include_risk=not args.json
        )
    except (OSError, ValueError, RuntimeError, NotImplementedError) as exc:
        parser.exit(1, f"MarketPulse: {exc}\n")
    if args.json:
        print(json.dumps(snapshot, indent=2, allow_nan=False))
    else:
        print_market_snapshot(snapshot)


if __name__ == "__main__":
    main()
