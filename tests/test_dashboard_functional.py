import sys
import unittest

sys.path.insert(0, "src")

from dashboard import app


class TestDashboardFunctional(unittest.TestCase):
    def setUp(self):
        self.client = app.server.test_client()

    def test_homepage(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_layout(self):
        response = self.client.get("/_dash-layout")
        self.assertEqual(response.status_code, 200)

    def test_market_content(self):
        content = self.client.get("/_dash-layout").get_data(as_text=True)

        self.assertIn("MarketPulse", content)
        self.assertIn("AAPL", content)
        self.assertIn("S&P 500", content)

    def test_dependencies(self):
        response = self.client.get("/_dash-dependencies")
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main(verbosity=2)
