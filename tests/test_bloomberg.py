import json
import sys
import unittest

sys.path.insert(0, "src")

from main import build_market_snapshot
from providers.bloomberg_provider import fetch_bloomberg_prices, provider_label


class TestBloomberg(unittest.TestCase):
    def test_provider(self):

        rows = fetch_bloomberg_prices("AAPL") + fetch_bloomberg_prices("SP500")

        self.assertTrue(len(rows) > 0)

        for row in rows:
            self.assertEqual(set(row), {"date", "ticker", "open", "high", "low", "close", "volume"})

        if provider_label() == "Bloomberg stage - APPROVED_SAMPLE":
            with open("data/sample/bloomberg_reference_expected.json") as f:
                expected = json.load(f)["rows"]

            self.assertEqual(rows, expected)

    def test_snapshot(self):

        snapshot = build_market_snapshot()

        keys = {
            "provider",
            "lookback",
            "interval",
            "instrument",
            "benchmark",
            "instrument_return",
            "benchmark_return",
            "relative_performance",
            "instrument_base_100",
            "benchmark_base_100",
        }

        self.assertEqual(set(snapshot), keys)

        self.assertAlmostEqual(
            snapshot["relative_performance"],
            snapshot["instrument_return"] - snapshot["benchmark_return"],
        )

        self.assertAlmostEqual(snapshot["instrument_base_100"][0]["value"], 100)

        self.assertAlmostEqual(snapshot["benchmark_base_100"][0]["value"], 100)


if __name__ == "__main__":
    unittest.main()
