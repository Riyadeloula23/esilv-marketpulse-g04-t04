from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from providers.bloomberg_provider import fetch_bloomberg_prices, provider_label


def main():
    s = build_market_snapshot()

    print("===== MARKETPULSE =====")
    print("Provider:", s["provider"])
    print("Instrument:", s["instrument"])
    print("Benchmark:", s["benchmark"])
    print("Lookback:", s["lookback"])
    print("Interval:", s["interval"])

    print(f"Instrument return: {s['instrument_return']:+.2f}%")
    print(f"Benchmark return: {s['benchmark_return']:+.2f}%")
    print(f"Relative performance: {s['relative_performance']:+.2f} pts")


def build_market_snapshot():

    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    a, b = align_series(
        fetch_bloomberg_prices(instrument["ticker"]), fetch_bloomberg_prices(benchmark["ticker"])
    )

    if not a or not b:
        raise ValueError("No common market observations")

    ar = calculate_period_return(a)
    br = calculate_period_return(b)

    return {
        "provider": provider_label(),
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


def load_instruments():
    import json
    from pathlib import Path

    path = Path(__file__).resolve().parents[1] / "data/sample/instruments.json"

    with path.open() as f:
        return json.load(f)


if __name__ == "__main__":
    main()
