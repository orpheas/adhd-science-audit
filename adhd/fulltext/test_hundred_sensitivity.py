import csv
import unittest
from collections import Counter
from pathlib import Path

from hundred_sensitivity import behavior, intervals, sign_bound
from pet_sensitivity import ROWS, pvalue


class SensitivityTests(unittest.TestCase):
    def test_inventory(self):
        with open('hundred_screen.csv') as f:
            screen = list(csv.DictReader(f))
        self.assertEqual([int(x['rank']) for x in screen], list(range(1,101)))
        for file, field in [('hundred_images.csv','jpeg_files'),('hundred_tests.csv','explicit_tests')]:
            with open(file) as f:
                counts = Counter(x['rank'] for x in csv.DictReader(f))
            for x in screen:
                self.assertEqual(int(x[field]), counts[x['rank']])
        hits = Path('hundred_image_results.txt').read_text().splitlines()
        self.assertEqual(sum('scale 1' in x for x in hits),60)
        self.assertEqual(sum('mirror 1' in x for x in hits),66)

    def test_direction_and_precision(self):
        gap, between, within = sign_bound()
        self.assertGreater(gap,.159)
        self.assertGreater(between-within,3.55)
        with open('hundred_tests.csv') as f:
            rows = list(csv.reader(f))[1:]
        self.assertEqual(len(rows),16)
        self.assertTrue(all(intervals(x)[2] for x in rows))
        self.assertFalse(intervals(['48','t','38','','5.10','=','0.20','','2'])[2])

    def test_omissions(self):
        stimulus, response = list(behavior())
        self.assertGreater(min(stimulus[-2],response[-2]),.16)
        self.assertEqual(response[4],2)
        self.assertAlmostEqual(response[1],.053584,places=6)

    def test_pet(self):
        self.assertTrue(all(pvalue(r-.005)<.006 for _,r,*_ in ROWS))
        self.assertEqual(sum(pvalue(r-.005)<.05/16 for _,r,*_ in ROWS),3)
        self.assertEqual(sum(pvalue(r+.005)<.05/16 for _,r,*_ in ROWS),4)
