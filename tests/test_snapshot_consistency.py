import math
import sys
import unittest

sys.path.insert(0, "src")

from main import build_market_snapshot


class TestSnapshotConsistency(unittest.TestCase):
    def setUp(self):
        self.snapshot = build_market_snapshot()

    def test_aligned_dates(self):
        a = self.snapshot["instrument_base_100"]
        b = self.snapshot["benchmark_base_100"]

        self.assertTrue(a)
        self.assertTrue(b)

        self.assertEqual([r["date"] for r in a], [r["date"] for r in b])

    def test_finite_values(self):
        for key in ["instrument_return", "benchmark_return", "relative_performance"]:
            self.assertTrue(math.isfinite(self.snapshot[key]))

    def test_base_100_consistency(self):
        a = self.snapshot["instrument_base_100"]
        b = self.snapshot["benchmark_base_100"]

        self.assertAlmostEqual(a[-1]["value"] - 100, self.snapshot["instrument_return"])

        self.assertAlmostEqual(b[-1]["value"] - 100, self.snapshot["benchmark_return"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
