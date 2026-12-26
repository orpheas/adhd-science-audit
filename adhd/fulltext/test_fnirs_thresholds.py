from collections import Counter
import unittest
from scipy.stats import t
from caudate import load
from fnirs_thresholds import sutoko, wang


class Thresholds(unittest.TestCase):
    def test_published_channels(self):
        rows=load('kobayashi_thresholds')
        self.assertEqual(Counter(r['decision'] for r in rows),
                         {'passes':11,'misses':5,'uncertain':1})
        for row in rows:
            p=2*t.sf(float(row['abs_t']),18)*float(row['Meff'])
            self.assertAlmostEqual(float(row['adjusted']),p)
            self.assertLess(float(row['low']),p)
            self.assertGreater(float(row['high']),p)
        direct, = [r for r in rows if r['contrast']=='Intermedication']
        self.assertGreater(float(direct['low']),.05)
        self.assertLess(3.285,t.isf(.025/12.195,18))
        baseline, = [r for r in rows if r['contrast']=='Post-MPH' and r['channel']=='Left channel 18']
        self.assertLess(float(baseline['high']),.05)

    def test_covariates(self):
        rows=list(wang())
        for row in rows:
            self.assertEqual(round(row['ordinary'],3),row['printed'])
        self.assertLess(rows[0]['partial_low'],.05)
        self.assertGreater(rows[0]['partial_high'],.05)
        self.assertTrue(all(r['partial_high']<.05 for r in rows[1:]))

    def test_time_points(self):
        self.assertGreater(min(r['best_case_40'] for r in sutoko()),.05)
