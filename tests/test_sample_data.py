import csv
import json
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sample"


class TestSampleData(unittest.TestCase):
    def test_instruments(self):
        with open(DATA / "instruments.json") as f:
            self.assertTrue(json.load(f))

    def test_prices(self):
        with open(DATA / "prices.csv") as f:
            rows = list(csv.DictReader(f))

        self.assertTrue(rows)

        for row in rows:
            self.assertGreater(float(row["close"]), 0)
            date.fromisoformat(row["date"])

    def test_files(self):
        self.assertTrue((DATA / "prices.csv").is_file())
        self.assertTrue((DATA / "instruments.json").is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
