import unittest
import numpy as np
from caudate import load
from frontal import deletion_bound, results


class FrontalChecks(unittest.TestCase):
    def test_summary(self):
        rows = list(results())
        self.assertEqual(load('frontal_checks'), [{k:str(v) for k,v in r.items()} for r in rows])
        self.assertEqual([r['guaranteed_removals'] for r in rows],[4,1,3,4,0])
        traces = load('frontal_traces')
        self.assertEqual(len(traces),8)
        for r in rows:
            if r['channel']=='CH10':
                for period in ('pre','post'):
                    gap = next(float(x['gap']) for x in traces if
                               x['pmc']==r['pmc'] and x['period']==period)
                    self.assertGreater(gap*r[period+'_gap'],0)
                    self.assertLess(abs(gap-r[period+'_gap']),.03)

    def test_worst_case(self):
        for row in results():
            n,stat = row['n'],row['t']-.0005
            mean = stat/np.sqrt(n)
            for k in range(1,6):
                m = n-k
                # Equal removed residuals minimize their sum of squares.
                total = k*(n-1)/(n*mean)
                residual_ss = n-1-total**2*(1/k+1/m)
                if residual_ss <= 0:
                    continue
                kept = np.full(m,mean-total/m)
                kept[:2] += np.array([1,-1])*np.sqrt(residual_ss/2)
                full = np.r_[kept,np.full(k,mean+total/k)]
                self.assertAlmostEqual(full.mean()*np.sqrt(n)/full.std(ddof=1),stat)
                self.assertAlmostEqual(kept.mean()*np.sqrt(m)/kept.std(ddof=1),
                                       deletion_bound(n,stat,k)[0])
