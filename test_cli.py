import csv
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class MenuTests(unittest.TestCase):
    def setUp(self):
        # Work on a fresh copy so a test never reads or replaces local records.
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.script = shutil.copy(Path(__file__).with_name("analytics_dashboard.py"), self.root)

    def run_menu(self, *answers):
        result = subprocess.run(
            [sys.executable, self.script],
            cwd=self.root,
            input="\n".join(answers) + "\n",
            text=True,
            capture_output=True,
            env=dict(os.environ, MPLBACKEND="Agg"),
            timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_sample_cleaning_and_exports(self):
        self.run_menu("1", "2", "5")
        with (self.root / "cleaned_dataset.csv").open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 8)
        self.assertEqual(sum(row["support_needed"] == "Yes" for row in rows), 2)
        self.assertEqual(float(rows[4]["marks"]), 84.0)
        self.assertAlmostEqual(float(rows[6]["attendance"]), 84.71)
        summary = (self.root / "dashboard_summary.txt").read_text(encoding="utf-8")
        self.assertIn("Median: 84.0", summary)
        for name in ("dashboard_overview", "performance_charts", "semester_trend"):
            with (self.root / (name + ".png")).open("rb") as f:
                self.assertEqual(f.read(8), bytes.fromhex("89504e470d0a1a0a"))


if __name__ == "__main__":
    unittest.main()
