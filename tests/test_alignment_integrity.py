import sys
import unittest

sys.path.insert(0, "src")

from analytics import align_series


class TestAlignmentIntegrity(unittest.TestCase):
    def test_alignment_preserves_inputs(self):
        a = [{"date": "2026-09-02", "close": 102}, {"date": "2026-09-01", "close": 100}]

        b = [{"date": "2026-09-01", "close": 200}]

        original_a = [row.copy() for row in a]
        original_b = [row.copy() for row in b]

        x, y = align_series(a, b)

        self.assertEqual(a, original_a)
        self.assertEqual(b, original_b)
        self.assertEqual(x[0]["date"], y[0]["date"])

    def test_empty_series(self):
        self.assertEqual(align_series([], []), ([], []))


if __name__ == "__main__":
    unittest.main(verbosity=2)
