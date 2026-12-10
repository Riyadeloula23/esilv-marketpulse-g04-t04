import sys
import unittest

sys.path.insert(0, "src")

from analytics import align_series


class TestObservationOrder(unittest.TestCase):
    def test_sorted_dates(self):
        instrument = [
            {"date": "2026-09-03", "close": 260},
            {"date": "2026-09-01", "close": 250},
            {"date": "2026-09-02", "close": 255},
        ]

        benchmark = [
            {"date": "2026-09-02", "close": 6600},
            {"date": "2026-09-03", "close": 6650},
        ]

        a, b = align_series(instrument, benchmark)

        self.assertEqual(a[0]["date"], "2026-09-02")
        self.assertEqual(a[-1]["date"], "2026-09-03")
        self.assertEqual(len(a), len(b))


if __name__ == "__main__":
    unittest.main()
