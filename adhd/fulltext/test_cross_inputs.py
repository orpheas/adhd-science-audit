from collections import Counter
import math
import unittest
from scipy.stats import t, ttest_ind_from_stats
from caudate import load
from cross_inputs import project
from cross_refit import inputs


class Comparison(unittest.TestCase):
    def test_pairs(self):
        rows = load('cross_inputs')
        self.assertEqual(Counter(r['status'] for r in rows),
                         {'raw':185,'raw Tal label':18,'Lancaster':32,'Brett':8,
                          'different':3,'later only':3,'no peaks':9})
        for r in rows:
            if r['residual_mm']:
                old = list(map(float,r['mcgrath'].split()))
                new = list(map(float,r['liloia'].split()))
                self.assertEqual(old[0],new[0])
                _,xyz = project(r['study'],r['space'],old[1:])
                self.assertAlmostEqual(math.dist(xyz,new[1:]),float(r['residual_mm']),places=4)
                self.assertEqual(r['status']=='different',float(r['residual_mm'])>.02)

    def test_sensitivity(self):
        rows = load('cross_refit')
        self.assertEqual(len(rows),168)
        for r in rows:
            strict = r['threshold']=='0.001'
            self.assertEqual(int(r['shared_caudate']),0 if strict else 14)
            if r['location']=='extra' and strict:
                self.assertEqual(int(r['cluster_size']),44 if r['sasayama'] in ('1','3')
                                 and r['omit_moreno']=='0' else 0)
            elif r['location']!='extra' and r['omit_moreno']=='0':
                baseline = next(v for v in rows[:24] if v['location']==r['location']
                                and v['threshold']==r['threshold'])
                self.assertEqual(r['cluster_size']=='0',baseline['cluster_size']=='0')
        points = [p for _,_,pts,_ in inputs(1,3) for p in pts]
        self.assertEqual(len(points),130)
        for p in [(41,-27,11),(6,18,-16),(12,54,-22)]:
            self.assertIn(p,points)

    def test_kappel_education(self):
        self.assertAlmostEqual(2*t.sf(.44,34),.663,places=3)
        stat,p = ttest_ind_from_stats(12.1,1.41,20,9.69,1.89,16)
        self.assertAlmostEqual(stat,4.38,places=2)
        self.assertLess(p,.001)
