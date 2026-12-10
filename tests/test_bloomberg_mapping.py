import unittest
from pathlib import Path


class TestBloombergMapping(unittest.TestCase):
    def setUp(self):
        self.mapping = Path("docs/BLOOMBERG_FIELD_MAPPING.md").read_text()

    def test_instrument_identifiers(self):
        self.assertIn("AAPL US Equity", self.mapping)
        self.assertIn("SPX Index", self.mapping)

    def test_canonical_tickers(self):
        self.assertIn("AAPL", self.mapping)
        self.assertIn("SP500", self.mapping)

    def test_access_mode(self):
        self.assertTrue("LIVE" in self.mapping or "APPROVED_SAMPLE" in self.mapping)


if __name__ == "__main__":
    unittest.main(verbosity=2)
