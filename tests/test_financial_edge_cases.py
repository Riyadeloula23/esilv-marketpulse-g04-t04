import sys
import unittest

sys.path.insert(0, "src")

from analytics import calculate_base_100, calculate_period_return, calculate_relative_performance


class TestFinancialEdgeCases(unittest.TestCase):
    def test_negative_return(self):
        rows = [{"close": 100}, {"close": 90}]
        self.assertAlmostEqual(calculate_period_return(rows), -10)

    def test_zero_return(self):
        rows = [{"close": 100}, {"close": 100}]
        self.assertAlmostEqual(calculate_period_return(rows), 0)

    def test_negative_relative_performance(self):
        self.assertAlmostEqual(calculate_relative_performance(-5, 3), -8)

    def test_decreasing_base_100(self):
        rows = [
            {"date": "2026-09-01", "ticker": "AAPL", "close": 200},
            {"date": "2026-09-02", "ticker": "AAPL", "close": 180},
        ]

        result = calculate_base_100(rows)

        self.assertAlmostEqual(result[0]["value"], 100)
        self.assertAlmostEqual(result[1]["value"], 90)


if __name__ == "__main__":
    unittest.main(verbosity=2)
