import sys
import unittest
from unittest.mock import patch

import pandas as pd

sys.path.insert(0, "src")

from providers.yahoo_provider import YAHOO_SYMBOLS, fetch_yahoo_prices


class TestYahooBenchmark(unittest.TestCase):
    def test_symbol_mapping(self):
        self.assertEqual(YAHOO_SYMBOLS["SP500"], "^GSPC")

    @patch("yfinance.Ticker")
    def test_normalization(self, mock_ticker):

        history = pd.DataFrame(
            {
                "Open": [6600.0],
                "High": [6650.0],
                "Low": [6580.0],
                "Close": [6630.0],
                "Volume": [1000000],
            },
            index=pd.DatetimeIndex(["2026-09-01"], name="Date"),
        )

        mock_ticker.return_value.history.return_value = history

        rows = fetch_yahoo_prices("^GSPC", "SP500", period="1mo", interval="1d")

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["ticker"], "SP500")
        self.assertEqual(rows[0]["close"], 6630.0)

        self.assertEqual(set(rows[0]), {"date", "ticker", "open", "high", "low", "close", "volume"})


if __name__ == "__main__":
    unittest.main()
