"""Three-asset regressions with deliberately different trading calendars."""

import json
from math import sqrt
from unittest.mock import call, patch

import pytest

from analytics import calculate_risk_and_paths
from dashboard import comparison_figure, create_app
from main import build_market_snapshot, main


def prices(ticker, observations):
    return [
        {"ticker": ticker, "date": f"2026-09-{day:02d}", "close": close}
        for day, close in observations
    ]


def sample_market(symbol, ticker, **kwargs):
    # Day 2 is missing at Berkshire, day 1 at the index, day 7 at Tesla.
    return {
        "TSLA": prices("TSLA", [(4, 90), (1, 200), (2, 400), (3, 100), (8, 120)]),
        "BRK-B": prices("BRK-B", [(1, 180), (3, 200), (4, 220), (7, 300), (8, 190)]),
        "SP500": prices("SP500", [(2, 10), (3, 50), (4, 45), (7, 75), (8, 52)]),
    }[ticker]


@pytest.mark.parametrize("period", ["1mo", "3mo", "6mo", "1y", "5y"])
def test_same_window_and_common_calendar(period):
    with patch("providers.yahoo_provider.fetch_yahoo_prices", side_effect=sample_market) as fetch:
        data = build_market_snapshot("yahoo", view="growth-value", period=period)
    assert fetch.call_args_list == [
        call(symbol, ticker, period=period, interval="1d")
        for symbol, ticker in (("TSLA", "TSLA"), ("BRK-B", "BRK-B"), ("^GSPC", "SP500"))
    ]
    for role, expected in (("instrument", 20), ("peer", -5), ("benchmark", 4)):
        rows = data[f"{role}_base_100"]
        assert [row["date"] for row in rows] == ["2026-09-03", "2026-09-04", "2026-09-08"]
        assert rows[0]["value"] == 100
        assert data[f"{role}_return"] == pytest.approx(expected)
        assert data[f"{role}_risk"]["cumulative"][-1] == pytest.approx(expected)
    assert data["relative_performance"] == pytest.approx(16)
    assert data["peer_relative_performance"] == pytest.approx(-9)


def test_drawdown_from_running_peak_including_recovery():
    result = calculate_risk_and_paths(prices("TSLA", [(1, 100), (2, 120), (3, 90), (4, 125)]))
    assert result["drawdown"] == pytest.approx([0, 0, -25, 0])
    assert result["max_drawdown"] == pytest.approx(-25)
    assert result["daily_return"][0] is None
    assert result["daily_return"][1:] == pytest.approx([20, -25, 100 * 35 / 90])


def test_annualized_sample_standard_deviation_and_short_history():
    two_closes = prices("TSLA", [(1, 100), (2, 110)])
    assert calculate_risk_and_paths(two_closes)["annualized_volatility"] is None
    # Returns of +10 and -10 percent have a sample variance of 200.
    rows = two_closes + prices("TSLA", [(3, 99)])
    assert calculate_risk_and_paths(rows)["annualized_volatility"] == pytest.approx(sqrt(200 * 252))


def test_unavailable_sample_combinations_are_rejected():
    with pytest.raises(ValueError, match="approved sample"):
        build_market_snapshot(view="growth-value")
    with pytest.raises(ValueError, match="approved sample"):
        build_market_snapshot(period="1y")
    with pytest.raises(ValueError, match="lookback"):
        build_market_snapshot("yahoo", period="2d")


def test_too_few_dates_across_all_three_even_when_each_pair_overlaps():
    series = [
        prices("TSLA", [(1, 10), (2, 20), (3, 30)]),
        prices("BRK-B", [(2, 20), (3, 30), (4, 40)]),
        prices("SP500", [(1, 10), (2, 20), (4, 40)]),
    ]
    with patch("providers.yahoo_provider.fetch_yahoo_prices", side_effect=series):
        with pytest.raises(ValueError, match="two common"):
            build_market_snapshot("yahoo", view="growth-value")


def test_growth_cli_json_and_chart_data_agree(capsys):
    with patch("providers.yahoo_provider.fetch_yahoo_prices", side_effect=sample_market):
        main(["--provider", "yahoo", "--view", "growth-value", "--period", "6mo", "--json"])
    data = json.loads(capsys.readouterr().out)
    assert data["lookback"] == "6 months"
    for chart in ("base_100", "daily_return", "drawdown", "cumulative"):
        chart_data = comparison_figure(data, "dark", chart).data
        assert [trace.name for trace in chart_data] == ["TSLA", "BRK-B", "S&P 500"]
        assert len({tuple(trace.x) for trace in chart_data}) == 1
        for trace, role in zip(chart_data, ("instrument", "peer", "benchmark"), strict=True):
            if chart == "base_100":
                assert trace.y[-1] == pytest.approx(100 + data[f"{role}_return"])
            else:
                assert list(trace.y) == data[f"{role}_risk"][chart]


def test_dash_requests_selected_period_and_removes_partial_results():
    app = create_app()
    client = app.server.test_client()
    output = next(k for k in app.callback_map if "market-snapshot.data" in k)
    payload = {
        "output": output,
        "outputs": [
            {"id": "market-snapshot", "property": "data"},
            {"id": "market-error", "property": "data"},
        ],
        "inputs": [{"id": "refresh-data", "property": "n_clicks", "value": 1}],
        "state": [
            {"id": "provider-select", "property": "value", "value": "growth-value"},
            {"id": "period-select", "property": "value", "value": "3mo"},
        ],
        "changedPropIds": ["refresh-data.n_clicks"],
    }
    with patch("providers.yahoo_provider.fetch_yahoo_prices", side_effect=sample_market):
        result = client.post("/_dash-update-component", json=payload).get_json()["response"]
    data = result["market-snapshot"]["data"]
    assert data["lookback"] == "3 months"
    assert data["peer"]["ticker"] == "BRK-B"
    assert result["market-error"]["data"] is None
    with patch(
        "providers.yahoo_provider.fetch_yahoo_prices",
        side_effect=[prices("TSLA", [(1, 10), (2, 12)]), RuntimeError("BRK-B unavailable")],
    ):
        failed = client.post("/_dash-update-component", json=payload).get_json()["response"]
    assert failed["market-snapshot"]["data"] is None
    assert "BRK-B" in failed["market-error"]["data"]
