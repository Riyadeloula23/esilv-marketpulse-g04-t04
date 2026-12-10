import subprocess
import sys
import unittest


class TestImportSafety(unittest.TestCase):
    def test_main_import_is_silent(self):
        result = subprocess.run(
            [sys.executable, "-c", "import sys; sys.path.insert(0, 'src'); import main"],
            capture_output=True,
            text=True,
            timeout=30,
        )

        self.assertEqual(result.returncode, 0, result.stderr)

        self.assertEqual(result.stdout.strip(), "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
