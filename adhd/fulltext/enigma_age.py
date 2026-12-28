"""Aggregate checks on Hoogman et al. Tables 3–4 and corrected appendix."""
import csv
from math import atanh, tanh, sqrt
from pathlib import Path
from scipy.stats import norm, chi2

ROOT = Path(__file__).parent
# Table 3 and supplementary Table 7, in Table 4 region order
OVERALL = [4.98e-9,3.69e-7,.001,.004,.95,6.36e-9,.39,.006]
INTERACTION = [.37,.67,.21,.03,.96,.19,.32,.10]


def bh(values):
    ordered = sorted(values)
    return max((p for i,p in enumerate(ordered,1) if p <= .05*i/len(values)), default=0)


def ages():
    groups = {}
    with (ROOT/'hundred_mri.csv').open() as f:
        for r in csv.DictReader(f):
            a,b = int(r['n_cases']),int(r['n_controls'])
            raw = r['printed'].split('(')[0]
            d = float(raw) if '.' in raw else float(raw)/100
            v = 1/a+1/b+d*d/(2*(a+b-2))
            groups.setdefault(r['region'],{})[r['group']] = d,v,float(r['p'])
    return groups


def contrasts(group):
    c,vc,_ = group['child']
    a,va,_ = group['adult']
    m = sum(d/v for d,v,_ in group.values())/sum(1/v for _,v,_ in group.values())
    q = sum((d-m)**2/v for d,v,_ in group.values())
    # Symmetric equivalence margin needed to contain the adult 90% interval.
    return (c-a, 2*norm.sf(abs(c-a)/sqrt(vc+va)), chi2.sf(q,2),
            abs(a)+norm.ppf(.95)*sqrt(va))


def symptom_sites():
    # Grid −.8 to +.8 spans pixels 276 to 783 on the 959 x 642 source.
    def z(x):
        return atanh((float(x)-529.5)*1.6/507)
    with (ROOT/'enigma_caudate.csv').open() as f:
        return {r['site']:(z(r['point_x']), ((z(r['upper_x'])-z(r['lower_x']))/3.92)**2)
                for r in csv.DictReader(f)}


def symptoms(sites):
    def fit(tau):
        w = [1/(v+tau) for _,v in sites.values()]
        mean = sum(k*y for k,(y,_) in zip(w,sites.values()))/sum(w)
        q = sum(k*(y-mean)**2 for k,(y,_) in zip(w,sites.values()))
        return mean,sum(w),q,sum(w)-sum(k*k for k in w)/sum(w)
    _,_,q,c = fit(0)
    y,total,_,_ = fit(max(0,(q-len(sites)+1)/c))
    return tanh(y),tanh(y-1.96/sqrt(total)),tanh(y+1.96/sqrt(total)),2*norm.sf(abs(y)*sqrt(total))


if __name__ == '__main__':
    data = ages()
    print('BH largest rejected',bh(OVERALL+[p for group in data.values() for _,_,p in group.values()]))
    print('Linear interactions',bh(INTERACTION))
    for region,group in data.items():
        print(region,*(round(x,4) for x in contrasts(group)))
    rows = symptom_sites()
    print('Symptoms',symptoms(rows))
    for site in rows:
        print(site,*(round(x,4) for x in symptoms({k:r for k,r in rows.items() if k!=site})))
