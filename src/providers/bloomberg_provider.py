import json
from pathlib import Path

from providers import normalize_market_rows

ACCESS_MODE = "APPROVED_SAMPLE"

BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index",
}

REFERENCE_SAMPLE = (
    Path(__file__).resolve().parents[2] / "data/sample/bloomberg_reference_sample.json"
)


def load_bloomberg_reference_sample(path=REFERENCE_SAMPLE):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def find_reference_series(payload, provider_identifier):
    matches = [
        series
        for series in payload["series"]
        if series["provider_identifier"] == provider_identifier
    ]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one Bloomberg series for {provider_identifier}")
    return matches[0]


def normalize_reference_series(series):
    rows = [
        {
            "date": obs["observation_date"],
            "ticker": series["canonical_ticker"],
            "open": obs["open_value"],
            "high": obs["high_value"],
            "low": obs["low_value"],
            "close": obs["close_value"],
            "volume": obs["volume_value"],
        }
        for obs in series["observations"]
    ]
    return normalize_market_rows(rows, series["canonical_ticker"])


def fetch_bloomberg_prices(canonical_ticker, mode=ACCESS_MODE):
    if mode != "APPROVED_SAMPLE":
        raise NotImplementedError("Bloomberg LIVE access is not configured; use APPROVED_SAMPLE")

    if canonical_ticker not in BLOOMBERG_IDENTIFIERS:
        raise ValueError(f"Unsupported Bloomberg ticker: {canonical_ticker}")
    identifier = BLOOMBERG_IDENTIFIERS[canonical_ticker]
    payload = load_bloomberg_reference_sample()
    try:
        series = find_reference_series(payload, identifier)

        if series["canonical_ticker"] != canonical_ticker:
            raise ValueError("Ticker mismatch")

        return normalize_reference_series(series)
    except KeyError as exc:
        raise ValueError(f"Missing Bloomberg field {exc.args[0]} for {canonical_ticker}") from exc
    except TypeError as exc:
        raise ValueError(f"Malformed Bloomberg sample for {canonical_ticker}") from exc


def provider_label():
    return "Bloomberg stage - APPROVED_SAMPLE"
