"""Regression coverage for invalid inputs, provider failures and real Dash callbacks."""

import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from analytics import (
    align_series,
    calculate_base_100,
    calculate_best_worst_return,
    calculate_daily_returns,
    calculate_period_return,
    calculate_relative_performance,
)
from dashboard import create_app
from main import build_market_snapshot, print_market_snapshot
from providers import normalize_market_rows
from providers.bloomberg_provider import fetch_bloomberg_prices
from providers.yahoo_provider import fetch_yahoo_prices

ROOT = Path(__file__).resolve().parents[1]


def canonical_row(**overrides):
    return {
        "date": "2026-09-01",
        "ticker": "AAPL",
        "open": 100,
        "high": 105,
        "low": 95,
        "close": 102,
        "volume": 1000,
        **overrides,
    }


class TestAnalyticsValidation(unittest.TestCase):
    def test_computed_overflows_are_rejected(self):
        rows = [canonical_row(close=1e-300), canonical_row(date="2026-09-02", close=1e308)]
        for calculate in (calculate_period_return, calculate_base_100, calculate_daily_returns):
            with self.subTest(calculate=calculate.__name__), self.assertRaises(ValueError):
                calculate(rows)
        with self.assertRaises(ValueError):
            calculate_relative_performance(1e308, -1e308)

    def test_invalid_closes_are_rejected(self):
        for close in (0, -1, float("nan"), float("inf"), None, "100", True):
            with self.subTest(close=close):
                for calculate in (
                    calculate_period_return,
                    calculate_base_100,
                    calculate_daily_returns,
                ):
                    with self.assertRaises(ValueError):
                        calculate([{"close": close}])

    def test_empty_financial_inputs_have_explicit_errors(self):
        for calculate in (
            calculate_period_return,
            calculate_base_100,
            calculate_daily_returns,
            calculate_best_worst_return,
        ):
            with self.subTest(calculate=calculate.__name__), self.assertRaises(ValueError):
                calculate([])

    def test_duplicate_dates_are_not_silently_overwritten(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            align_series([canonical_row(), canonical_row(close=103)], [canonical_row()])

    def test_calendar_dates_are_validated(self):
        for day in ("2026-02-30", "20260901", None):
            with self.subTest(day=day), self.assertRaises(ValueError):
                align_series([canonical_row(date=day)], [])

    def test_unordered_financial_input_is_sorted_without_mutation(self):
        rows = [canonical_row(date="2026-09-02", close=103), canonical_row(close=100)]
        self.assertAlmostEqual(calculate_period_return(rows), 3)
        self.assertEqual(calculate_base_100(rows)[0]["date"], "2026-09-01")
        self.assertEqual(rows[0]["date"], "2026-09-02")


class TestProviderValidation(unittest.TestCase):
    def test_invalid_canonical_data(self):
        for override in (
            {"close": float("nan")},
            {"volume": float("nan")},
            {"volume": 1.5},
            {"volume": -1},
            {"volume": True},
            {"ticker": "SP500"},
            {"low": 104},
            {"high": 99},
            {"open": None},
            {"date": "bad-date"},
        ):
            with self.subTest(override=override), self.assertRaises(ValueError):
                normalize_market_rows([canonical_row(**override)], "AAPL")

    def test_numeric_strings_are_normalized(self):
        row = normalize_market_rows(
            [canonical_row(close="102", volume="1000")],
            "AAPL",
        )[0]
        self.assertIsInstance(row["close"], float)
        self.assertIsInstance(row["volume"], int)

    def test_sample_does_not_claim_live_access(self):
        with self.assertRaisesRegex(NotImplementedError, "LIVE"):
            fetch_bloomberg_prices("AAPL", mode="LIVE")

    def test_unknown_bloomberg_ticker(self):
        with self.assertRaisesRegex(ValueError, "Unsupported"):
            fetch_bloomberg_prices("UNKNOWN")

    @patch("providers.yahoo_provider.yf.Ticker")
    def test_yahoo_network_failure_is_explicit(self, ticker):
        ticker.return_value.history.side_effect = TimeoutError("provider timed out")
        with self.assertRaisesRegex(RuntimeError, "Yahoo Finance retrieval failed"):
            fetch_yahoo_prices("AAPL", "AAPL")

    @patch("providers.yahoo_provider.yf.Ticker")
    def test_yahoo_empty_response(self, ticker):
        ticker.return_value.history.return_value = pd.DataFrame()
        with self.assertRaisesRegex(ValueError, "No Yahoo"):
            fetch_yahoo_prices("AAPL", "AAPL")

    @patch("providers.yahoo_provider.yf.Ticker")
    def test_yahoo_missing_columns(self, ticker):
        ticker.return_value.history.return_value = pd.DataFrame(
            {"Close": [102]},
            index=pd.to_datetime(["2026-09-01"]),
        )
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            fetch_yahoo_prices("AAPL", "AAPL")

    @patch("providers.yahoo_provider.yf.Ticker")
    def test_yahoo_invalid_values_are_rejected(self, ticker):
        for column, value in (("Close", float("nan")), ("Volume", float("nan"))):
            with self.subTest(column=column):
                data = {"Open": [100], "High": [105], "Low": [95], "Close": [102], "Volume": [1000]}
                data[column] = [value]
                ticker.return_value.history.return_value = pd.DataFrame(
                    data,
                    index=pd.to_datetime(["2026-09-01"]),
                )
                with self.assertRaises(ValueError):
                    fetch_yahoo_prices("AAPL", "AAPL")

    def test_yahoo_contract_cannot_mix_symbol_or_interval(self):
        for args in (
            {"symbol": "^GSPC", "canonical_ticker": "AAPL"},
            {"symbol": "AAPL", "canonical_ticker": "AAPL", "interval": "1h"},
        ):
            with self.subTest(args=args), self.assertRaises(ValueError):
                fetch_yahoo_prices(**args)


class TestSnapshotRuntime(unittest.TestCase):
    @patch("providers.yahoo_provider.fetch_yahoo_prices")
    def test_yahoo_is_integrated_with_same_window(self, fetch):
        fetch.side_effect = [
            [canonical_row(close=100), canonical_row(date="2026-09-02", close=103)],
            [
                canonical_row(ticker="SP500", close=100),
                canonical_row(ticker="SP500", date="2026-09-02", close=101),
            ],
        ]
        snapshot = build_market_snapshot("yahoo")
        self.assertEqual(snapshot["provider"], "Yahoo Finance via yfinance")
        self.assertAlmostEqual(snapshot["relative_performance"], 2)
        self.assertEqual(fetch.call_count, 2)
        for call in fetch.call_args_list:
            self.assertEqual(call.kwargs, {"period": "1mo", "interval": "1d"})

    @patch("main.fetch_bloomberg_prices")
    def test_no_common_dates(self, fetch):
        fetch.side_effect = [[canonical_row()], [canonical_row(date="2026-09-02")]]
        with self.assertRaisesRegex(ValueError, "No common"):
            build_market_snapshot()

    @patch("main.fetch_bloomberg_prices")
    def test_one_common_date_is_not_a_period_comparison(self, fetch):
        fetch.return_value = [canonical_row()]
        with self.assertRaisesRegex(ValueError, "two common"):
            build_market_snapshot()

    def test_unknown_provider(self):
        with self.assertRaisesRegex(ValueError, "Unknown provider"):
            build_market_snapshot("unknown")

    def test_cli_runs_outside_project_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(ROOT / "src/main.py"), "--json"],
                cwd=directory,
                text=True,
                capture_output=True,
                timeout=30,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), build_market_snapshot())

    def test_terminal_renderer_does_not_reacquire_data(self):
        snapshot = build_market_snapshot()
        with (
            patch("main.fetch_bloomberg_prices") as fetch,
            contextlib.redirect_stdout(io.StringIO()),
        ):
            print_market_snapshot(snapshot)
        fetch.assert_not_called()


class TestDashInteractions(unittest.TestCase):
    def setUp(self):
        self.snapshot = build_market_snapshot(include_risk=True)
        self.app = create_app(snapshot=self.snapshot)
        self.client = self.app.server.test_client()

    def post_callback(self, key_fragment, inputs, state=None):
        output = next(key for key in self.app.callback_map if key_fragment in key)
        outputs = self.app.callback_map[output]["output"]
        response = self.client.post(
            "/_dash-update-component",
            json={
                "output": output,
                "outputs": [
                    {"id": item.component_id, "property": item.component_property}
                    for item in outputs
                ],
                "inputs": inputs,
                "state": state or [],
                "changedPropIds": [f"{inputs[0]['id']}.{inputs[0]['property']}"],
            },
        )
        self.assertEqual(response.status_code, 200, response.get_data(as_text=True))
        return response.get_json()["response"]

    @patch("dashboard.build_market_snapshot")
    def test_theme_change_does_not_fetch_data(self, fetch):
        response = self.post_callback(
            "comparison-chart.figure",
            [
                {"id": "market-snapshot", "property": "data", "value": self.snapshot},
                {"id": "theme-select", "property": "value", "value": "light"},
                {"id": "chart-select", "property": "value", "value": "base_100"},
            ],
        )
        self.assertEqual(response["app-shell"]["data-theme"], "light")
        self.assertEqual(response["comparison-chart"]["figure"]["data"][0]["name"], "AAPL")
        fetch.assert_not_called()

    @patch("dashboard.build_market_snapshot")
    def test_failed_refresh_clears_stale_data(self, fetch):
        fetch.side_effect = RuntimeError("Yahoo Finance unavailable")
        response = self.post_callback(
            "market-snapshot.data",
            [
                {"id": "refresh-data", "property": "n_clicks", "value": 1},
            ],
            [
                {"id": "provider-select", "property": "value", "value": "yahoo"},
                {"id": "period-select", "property": "value", "value": "1mo"},
            ],
        )
        self.assertIsNone(response["market-snapshot"]["data"])
        self.assertIn("unavailable", response["market-error"]["data"])
        fetch.assert_called_once_with(
            provider="yahoo", view="core", period="1mo", include_risk=True
        )

    @patch("dashboard.build_market_snapshot")
    def test_explicit_refresh_fetches_once(self, fetch):
        fetch.return_value = self.snapshot
        response = self.post_callback(
            "market-snapshot.data",
            [
                {"id": "refresh-data", "property": "n_clicks", "value": 1},
            ],
            [
                {"id": "provider-select", "property": "value", "value": "bloomberg"},
                {"id": "period-select", "property": "value", "value": "1mo"},
            ],
        )
        self.assertIsNone(response["market-error"]["data"])
        self.assertEqual(response["market-snapshot"]["data"], self.snapshot)
        fetch.assert_called_once_with(
            provider="bloomberg", view="core", period="1mo", include_risk=True
        )

    @patch("dashboard.build_market_snapshot", side_effect=ValueError("Invalid observations"))
    def test_initial_data_failure_shows_recoverable_error(self, _fetch):
        client = create_app(provider="yahoo").server.test_client()
        response = client.get("/_dash-layout")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Invalid observations", response.get_data(as_text=True))
        self.assertIn("Market data could not be loaded", response.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main(verbosity=2)
