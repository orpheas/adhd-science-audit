"""Reconcile rounded network contrasts, then recover expected ranks from marginal CIs."""
import csv
from collections import defaultdict
from math import log
from pathlib import Path
from statistics import NormalDist
from scipy.optimize import linprog

ROOT = Path(__file__).parent


def read(name):
    with (ROOT/f'medication_{name}.csv').open() as f:
        return list(csv.DictReader(f))


def networks():
    groups = defaultdict(dict)
    for r in read('contrasts'):
        key = r['first'],r['second']
        group = groups[r['network']]
        assert key not in group
        group[key] = tuple(float(r[k]) for k in ('estimate','low','high'))
    return groups


def audit(name, data):
    drugs = sorted({d for pair in data for d in pair})
    n = len(drugs)
    assert len(data)==n*(n-1)//2
    scale = log if name.startswith(('Accept','Tolerability')) else float
    constraints, limits = [], []
    wins = dict.fromkeys(drugs,0.)
    for (a,b),(est,lo,hi) in data.items():
        assert lo<est<hi and (b,a) not in data and a!=b
        se = (scale(hi)-scale(lo))/3.92
        prob = NormalDist().cdf(-scale(est)/se)
        wins[a] += prob
        wins[b] += 1-prob
        # A symmetric interval should have the same midpoint as the contrast.
        upper = min(scale(est+.005),(scale(lo+.005)+scale(hi+.005))/2)
        lower = max(scale(est-.005),(scale(lo-.005)+scale(hi-.005))/2)
        diff = [int(d==a)-int(d==b) for d in drugs]
        constraints.extend([diff,[-x for x in diff]])
        limits.extend([upper,-lower])
    result = linprog([0]*n,A_ub=constraints,b_ub=limits,
                     bounds=[(0,0) if d=='Placebo' else (None,None) for d in drugs])
    return result.success,{d:(100*w/(n-1),n-w) for d,w in wins.items()}


if __name__ == '__main__':
    ranks = read('ranks')
    for name,data in networks().items():
        ok,fit = audit(name,data)
        delta = [(abs(float(r['sucra'])-fit[r['drug']][0]),r['drug']) for r in ranks if r['network']==name]
        print(name,len(data),ok,max(delta),max(fit,key=fit.get))
        for d,(s,m) in fit.items():
            if d in ('Amphetamines','Methylphenidate','Guanfacine'):
                print(d,round(s,2),round(m,2))
