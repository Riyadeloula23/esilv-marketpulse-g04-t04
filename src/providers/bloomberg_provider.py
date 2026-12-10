import json
from pathlib import Path

ACCESS_MODE = "APPROVED_SAMPLE"

BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index",
}

REFERENCE_SAMPLE = Path("data/sample/bloomberg_reference_sample.json")


def load_bloomberg_reference_sample(path=REFERENCE_SAMPLE):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def find_reference_series(payload, provider_identifier):
    for series in payload["series"]:
        if series["provider_identifier"] == provider_identifier:
            return series
    raise ValueError("Series not found")


def normalize_reference_series(series):
    return [
        {
            "date": obs["observation_date"],
            "ticker": series["canonical_ticker"],
            "open": float(obs["open_value"]),
            "high": float(obs["high_value"]),
            "low": float(obs["low_value"]),
            "close": float(obs["close_value"]),
            "volume": int(obs["volume_value"]),
        }
        for obs in series["observations"]
    ]


def fetch_bloomberg_prices(canonical_ticker):
    if ACCESS_MODE != "APPROVED_SAMPLE":
        raise NotImplementedError("LIVE access not configured")

    identifier = BLOOMBERG_IDENTIFIERS[canonical_ticker]
    payload = load_bloomberg_reference_sample()
    series = find_reference_series(payload, identifier)

    if series["canonical_ticker"] != canonical_ticker:
        raise ValueError("Ticker mismatch")

    return normalize_reference_series(series)


def provider_label():
    return "Bloomberg stage - APPROVED_SAMPLE"
