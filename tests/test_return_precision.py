import sys
import unittest

sys.path.insert(0, "src")

from analytics import calculate_period_return

class TestReturnPrecision(unittest.TestCase):

    def test_positive_return(self):
        rows = [{"close": 80}, {"close": 100}]
        self.assertAlmostEqual(
            calculate_period_return(rows), 25
        )

    def test_fractional_return(self):
        rows = [{"close": 300}, {"close": 301}]
        self.assertAlmostEqual(
            calculate_period_return(rows), 1 / 3
        )

    def test_single_observation(self):
        self.assertEqual(
            calculate_period_return([{"close": 100}]), 0
        )

if __name__ == "__main__":
    unittest.main(verbosity=2)
