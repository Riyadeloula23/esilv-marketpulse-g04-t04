import subprocess
import sys
import unittest

sys.path.insert(0, "src")

from main import build_market_snapshot


class TestTerminalConsistency(unittest.TestCase):
    def test_terminal_output(self):
        s = build_market_snapshot()

        result = subprocess.run(
            [sys.executable, "src/main.py"], capture_output=True, text=True, timeout=30
        )

        self.assertEqual(result.returncode, 0, result.stderr)

        output = result.stdout

        self.assertIn(s["provider"], output)
        self.assertIn(s["instrument"]["ticker"], output)
        self.assertIn(s["benchmark"]["ticker"], output)
        self.assertIn(s["lookback"], output)
        self.assertIn(s["interval"], output)

        for key in ["instrument_return", "benchmark_return", "relative_performance"]:
            self.assertIn(f"{s[key]:+.2f}", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
