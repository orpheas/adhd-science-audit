import csv
import unittest
from screen_reviews import extract
from verify import EXERCISE, HERE, weighted


class Reviews(unittest.TestCase):
    def test_signs_and_range(self):
        rows = list(extract('SMD = −0·48, 95% CI: −0·85–−0·07. OR 1.4 (95% CI 0.8 to 1.2)'))
        self.assertEqual([r[4] for r in rows], [1,0])
        self.assertFalse(list(extract('RR 1.5 (90% CI 0.2 to 1.9)')))

    def test_snapshot(self):
        with (HERE/'intervals.csv').open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows),588)
        self.assertEqual(len({r['pmid'] for r in rows}),201)
        for r in rows:
            self.assertEqual(int(r['inside']),float(r['low'])<=float(r['estimate'])<=float(r['high']))
        self.assertAlmostEqual(weighted(EXERCISE),-.46,places=2)
