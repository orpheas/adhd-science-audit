"""Approximate site-level checks using sTable 4 and Table 2 enrollment counts."""
import csv
from math import log,sqrt
from scipy.optimize import minimize_scalar
from scipy.stats import norm
from enigma_age import ROOT, ages


def summarize(rows):
    def fit(tau2):
        weights = [1/(v+tau2) for _,v in rows]
        m = sum(w*y for w,(y,_) in zip(weights,rows))/sum(weights)
        q = sum(w*(y-m)**2 for w,(y,_) in zip(weights,rows))
        return (q+log(sum(weights))-sum(map(log,weights)),m,1/sqrt(sum(weights)))
    opt = minimize_scalar(lambda t:fit(t)[0],bounds=(0,1),method='bounded',
                          options={'xatol':1e-12})
    _,m,se = min(fit(0),fit(opt.x))
    return m,m-1.96*se,m+1.96*se,2*norm.sf(abs(m)/se)


def volumes():
    data = {k:{} for k in ages()}
    with (ROOT/'enigma_sites.csv').open() as f:
        for r in csv.DictReader(f):
            a,b = int(r['cases']),int(r['controls'])
            for k,sites in data.items():
                if r[k]:
                    d = float(r[k])
                    sites[r['site']] = d,1/a+1/b+d*d/(2*(a+b-2))
    return data


def precision(naive,ever):
    se = sqrt(1/naive+1/ever)
    return 1.96*se, norm.sf(1.96-.19/se)+norm.cdf(-1.96-.19/se)


if __name__ == '__main__':
    for k,sites in volumes().items():
        result = summarize(list(sites.values()))
        omit = [summarize([x for s,x in sites.items() if s!=j]) for j in sites]
        print(k,*(round(x,4) for x in result),sum(x[3]<.00625 for x in omit),
              round(max(x[3] for x in omit),4))
    print(precision(81,632),precision(80,590))
