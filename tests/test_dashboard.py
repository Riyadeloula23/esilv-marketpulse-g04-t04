import ast
import unittest
from pathlib import Path


class TestDashboard(unittest.TestCase):
    def setUp(self):
        self.source = Path("src/dashboard.py").read_text()
        self.tree = ast.parse(self.source)

    def test_snapshot(self):
        self.assertIn("build_market_snapshot", self.source)

    def test_no_direct_provider(self):
        self.assertNotIn("fetch_yahoo_prices", self.source)
        self.assertNotIn("fetch_bloomberg_prices", self.source)

    def test_no_duplicate_calculations(self):
        self.assertNotIn("calculate_period_return", self.source)
        self.assertNotIn("calculate_base_100", self.source)
        self.assertNotIn("calculate_relative_performance", self.source)

    def test_single_snapshot_call(self):
        calls = [
            node
            for node in ast.walk(self.tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "build_market_snapshot"
        ]
        self.assertEqual(len(calls), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
