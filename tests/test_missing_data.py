"""Run provider-to-snapshot checks without contacting external services."""

from unittest.mock import patch

import pandas as pd
import pytest

from main import build_market_snapshot
from providers.bloomberg_provider import fetch_bloomberg_prices, load_bloomberg_reference_sample
from providers.yahoo_provider import fetch_yahoo_prices


def history(days, prices):
    return pd.DataFrame(
        {
            "Open": prices,
            "High": prices,
            "Low": prices,
            "Close": prices,
            "Volume": [0] * len(days),
        },
        index=pd.to_datetime([f"2026-09-{day:02d}" for day in days]),
    )


@patch("providers.yahoo_provider.yf.Ticker")
def test_gaps_do_not_change_starting_prices_or_introduce_fake_returns(ticker):
    # Sessions 1, 3 and 5 belong to a single series. Their extremes must
    # affect neither the shared endpoints nor the reported risk.
    ticker.return_value.history.side_effect = [
        history([1, 2, 3, 4], [500, 100, 1, 110]),
        history([2, 4, 5], [200, 190, 900]),
    ]
    snapshot = build_market_snapshot("yahoo", include_risk=True)
    for role in ("instrument", "benchmark"):
        assert [row["date"] for row in snapshot[f"{role}_base_100"]] == ["2026-09-02", "2026-09-04"]
    assert snapshot["relative_performance"] == pytest.approx(15)
    assert snapshot["instrument_risk"]["max_drawdown"] == 0
    assert snapshot["benchmark_risk"]["max_drawdown"] == pytest.approx(-5)
    assert snapshot["instrument_risk"]["annualized_volatility"] is None
    assert snapshot["instrument_risk"]["daily_return"][1:] == pytest.approx([10])


@pytest.mark.parametrize("bad_day", [None, pd.NaT, 2])
def test_bad_yahoo_date_reports_instrument_instead_of_crashing_dashboard(bad_day):
    frame = history([1, 2], [100, 120])
    frame.index = pd.Index([frame.index[0], bad_day], dtype=object)
    with patch("providers.yahoo_provider.yf.Ticker") as ticker:
        ticker.return_value.history.return_value = frame
        with pytest.raises(ValueError, match="date.*BRK-B"):
            fetch_yahoo_prices("BRK-B", "BRK-B")


@pytest.mark.parametrize("field", ["Open", "High", "Low", "Close", "Volume"])
def test_missing_value_in_yahoo_row_rejects_the_snapshot(field):
    frame = history([1, 2, 3], [100.0, 120.0, 115.0])
    frame.loc[frame.index[1], field] = None
    with patch("providers.yahoo_provider.yf.Ticker") as ticker:
        ticker.return_value.history.return_value = frame
        with pytest.raises(ValueError, match="Invalid market observation for AAPL"):
            build_market_snapshot("yahoo")
        assert ticker.call_count == 1


@pytest.mark.parametrize("field", ["observation_date", "close_value", "volume_value"])
def test_missing_sample_field_cannot_be_substituted(field):
    payload = load_bloomberg_reference_sample()
    del payload["series"][0]["observations"][0][field]
    with patch(
        "providers.bloomberg_provider.load_bloomberg_reference_sample", return_value=payload
    ):
        with pytest.raises(ValueError, match=field):
            fetch_bloomberg_prices("AAPL")


def test_empty_benchmark_is_not_a_zero_return():
    payload = load_bloomberg_reference_sample()
    payload["series"][1]["observations"] = []
    with patch(
        "providers.bloomberg_provider.load_bloomberg_reference_sample", return_value=payload
    ):
        with pytest.raises(ValueError, match="No market observations for SP500"):
            build_market_snapshot()
