import csv
import unittest
from pathlib import Path
from inflammation_checks import FIGURE, SOURCE, pool


class InflammationTests(unittest.TestCase):
    def test_published_plot(self):
        self.assertEqual(sum(r[2]+r[5] for r in FIGURE.values()), 257)
        self.assertEqual([round(x, 2) for x in pool(FIGURE)],
                         [.32, .01, .64, .04, 2.65, .02])

    def test_sensitivity(self):
        for rows in (FIGURE, SOURCE):
            self.assertTrue(.04 < pool(rows)[3] < .05)
            for omit in rows:
                g, lo, hi, p, *_ = pool({k:v for k,v in rows.items() if k != omit})
                self.assertTrue(lo < 0 < g < hi and p > .05)

    def test_selection(self):
        with Path(__file__).with_name('inflammation_sources.csv').open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(set(r['pmid'] for r in rows)), 27)
        self.assertEqual(sum(r['status']=='full text' for r in rows), 15)
        for r in rows:
            self.assertGreaterEqual(int(r['citations']), 50)
            self.assertEqual(len(r['sha256']), 64 if r['status']=='full text' else 0)
