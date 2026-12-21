import unittest
import numpy as np
from caudate import PEAK, continuous, load, scenarios, studies


class Caudate(unittest.TestCase):
    def test_inputs(self):
        for f,blocks,papers,foci in [(6,18,15,81),(7,23,21,128)]:
            data=studies(f)
            self.assertEqual(len(data),blocks)
            self.assertEqual(len(list(scenarios(data))),papers+2)
            self.assertEqual(sum(len(x[2]) for x in data),foci)

    def test_reconstruct_scores(self):
        rows=load('caudate_checks')
        self.assertEqual(len(rows),40)
        for f in (6,7):
            saved=[r for r in rows if r['file']==str(f)]
            for row,(name,data) in zip(saved,scenarios(studies(f)),strict=True):
                self.assertEqual(row['scenario'],name)
                score=continuous(data,np.array([PEAK]))[0]
                self.assertAlmostEqual(score,float(row['local_score']),places=12)
        self.assertAlmostEqual(float(rows[0]['paired_min']),.00848,delta=.00001)

    def test_frozen_refits(self):
        rows=load('caudate_checks')
        expected={'omit Yang et al. 2007','omit Tamboer et al. 2015'}
        self.assertEqual({r['scenario'] for r in rows if float(r['uncorrected_p'])>=.005},expected)
        self.assertEqual({r['scenario'] for r in rows if int(r['both_below_005_10mm'])==0},expected)
        for r in rows:
            if r['scenario'] in ('all','volume-adjusted subset','omit Villemonteix et al. 2015'):
                self.assertEqual(int(r['both_below_005_10mm']),14)
