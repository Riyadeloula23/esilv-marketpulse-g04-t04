import sys
import unittest

sys.path.insert(0, "src")

from analytics import align_series


class TestMissingDates(unittest.TestCase):
    def test_missing_observation(self):
        instrument = [
            {"date": "2026-09-01", "close": 100},
            {"date": "2026-09-02", "close": 102},
            {"date": "2026-09-03", "close": 104},
        ]

        benchmark = [{"date": "2026-09-01", "close": 200}, {"date": "2026-09-03", "close": 204}]

        a, b = align_series(instrument, benchmark)

        self.assertEqual(len(a), 2)
        self.assertEqual(len(b), 2)
        self.assertEqual([r["date"] for r in a], [r["date"] for r in b])

    def test_no_common_dates(self):
        a, b = align_series(
            [{"date": "2026-09-01", "close": 100}], [{"date": "2026-09-02", "close": 200}]
        )
        self.assertEqual(a, [])
        self.assertEqual(b, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
