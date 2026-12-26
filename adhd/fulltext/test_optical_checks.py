import unittest
from itertools import combinations
from math import sqrt

from caudate import load
from optical_checks import N, lower_bound


class OpticalChecks(unittest.TestCase):
    def test_bounds(self):
        # Synthetic four-group observations summarized by means and variances.
        means=dict(zip(N,[1.,-2.,3.,5.]))
        var=dict(zip(N,[2.,5.,4.,.5]))
        mean=sum(N[k]*means[k] for k in N)/165
        F=sum(N[k]*(means[k]-mean)**2 for k in N)/3 / (sum((N[k]-1)*var[k] for k in N)/161)
        for welch in (True,False):
            pairs={}
            for a,b in combinations(N,2):
                n,m=N[a],N[b]
                pooled=((n-1)*var[a]+(m-1)*var[b])/(n+m-2)
                se=sqrt(var[a]/n+var[b]/m if welch else pooled*(1/n+1/m))
                pairs[a+'-'+b]=round((means[a]-means[b])/se,2)
            self.assertLessEqual(lower_bound(pairs),F)

    def test_channels(self):
        pairs=load('liao_pairs')
        self.assertEqual(len({(r['pair'],r['channel']) for r in pairs}),312)
        self.assertEqual(sum(r['circled']=='False' and float(r['printed'])<.05 for r in pairs),17)
        self.assertEqual([r['pair'] for r in pairs if r['circled']=='True' and r['pair'].endswith('-ADHD')],['LD-ADHD']*7)
        flags=[]
        for row in load('liao_anova'):
            ts={r['pair']:float(r['t']) for r in pairs if r['channel']==row['channel']}
            self.assertEqual(round(lower_bound(ts),6),float(row['F_floor']))
            if lower_bound(ts)>float(row['F'])+.005:
                flags.append(row['channel'])
            self.assertGreater(float(row['bh']),.05)
        self.assertEqual(flags,['34','44'])

    def test_families(self):
        for name,n,hits in [('kaymak_eyes',14,3),('kaymak_correlations',210,0)]:
            rows=load(name)
            self.assertEqual(len(rows),n)
            self.assertEqual(sum(float(r['bh'])<.05 for r in rows),hits)
        links=load('cui_links')
        self.assertEqual(len(links),19)
        self.assertGreater(min(float(r['approx_p']) for r in links),.05/780)
