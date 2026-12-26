import tempfile
import unittest
from pathlib import Path

from analyst.core import (
    analyze, ascii_bar_chart, correlation, insights,
    is_numeric_column, load_csv, numeric_stats, top_values,
)

SAMPLE = "city,units,revenue\nA,10,100\nB,20,200\nA,30,\n"


class TestAnalyst(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.NamedTemporaryFile(
            "w", suffix=".csv", delete=False, encoding="utf-8"
        )
        tmp.write(SAMPLE)
        tmp.close()
        self.path = tmp.name
        self.rows = load_csv(self.path)

    def test_load(self):
        self.assertEqual(len(self.rows), 3)

    def test_numeric_detection(self):
        self.assertTrue(is_numeric_column(self.rows, "units"))
        self.assertFalse(is_numeric_column(self.rows, "city"))

    def test_stats(self):
        stats = numeric_stats(self.rows, "units")
        self.assertEqual(stats["mean"], 20)
        self.assertEqual(stats["total"], 60)
        self.assertEqual(stats["max"], 30)

    def test_top_values(self):
        self.assertEqual(top_values(self.rows, "city")[0], ("A", 2))

    def test_correlation(self):
        self.assertEqual(correlation(self.rows, "units", "revenue"), 1.0)

    def test_chart_and_insights(self):
        chart = ascii_bar_chart([("A", 2), ("B", 1)])
        self.assertIn("##", chart)
        report = analyze(self.path)
        text = "\n".join(insights(report))
        self.assertIn("missing", text)
        Path(self.path).unlink()


if __name__ == "__main__":
    unittest.main()
