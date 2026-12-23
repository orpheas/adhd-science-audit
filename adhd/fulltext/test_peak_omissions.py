import unittest
from caudate import load
from peak_omissions import measure
import numpy as np


class PeakChecks(unittest.TestCase):
    def test_radius(self):
        p = np.ones((9,9,9))
        p[1:8,1,1] = .0009
        p[8,1,1] = .001
        rows = list(measure(p, [(74,-124,-70),(72,-124,-70)]))
        self.assertEqual([r['largest_within_2mm'] for r in rows],[7,0,7,0])

    def test_losses(self):
        for f,total,count,matched in [('6',12,15,11),('7',11,21,6)]:
            for n in ('6','26'):
                runs = {}
                for r in load('peak_omissions'):
                    if r['file']==f and r['neighbors']==n:
                        runs.setdefault(r['scenario'],{})[int(r['cluster'])] = float(r['nearest_retained_mm'])
                self.assertEqual(len(runs),count+1)
                self.assertTrue(all(len(v)==total for v in runs.values()))
                base = {i for i,d in runs.pop('all').items() if d<=2}
                self.assertEqual(len(base),matched)
                lost = {s:{i for i in base if v[i]>2} for s,v in runs.items()}
                self.assertEqual(set.union(*lost.values()),base)
                if f=='6':
                    self.assertEqual(lost['omit Tamboer et al. 2015'],{6,7,9,10,11,12})
                else:
                    self.assertEqual(max(map(len,lost.values())),2)
                    self.assertEqual(runs['omit Roman-Urrestarazu et al. 2015'][3],30)

    def test_anatomy(self):
        rows = load('roman_atlas')
        self.assertEqual(len(rows),12)
        for r in rows:
            self.assertEqual('Caudate' in r['label'],r['x']=='10')
            if r['x']!='10':
                self.assertGreater(float(r['nearest_caudate_mm']),14)
        sizes = load('roman_sizes')
        for n,k in [('21',19),('34',22)]:
            selected = {int(r['cluster']):int(r['largest_within_2mm']) for r in sizes if r['subjects']==n}
            self.assertEqual(selected[3],k)
            self.assertEqual({i for i,v in selected.items() if v>=7},{1,2,3,4,5,7})
