"""Rank 55, Figures 1–8. Re-pool rounded study estimates, one outcome at a time."""
from collections import defaultdict
import csv
from math import exp, log, sqrt
from pathlib import Path
from scipy.stats import t


def inputs():
    groups = defaultdict(list)
    with Path(__file__).with_name('substance_effects.csv').open() as stream:
        for r in csv.DictReader(stream):
            y, lo, hi = (log(float(r[k])) for k in ('odds','low','high'))
            assert lo < y < hi
            groups[int(r['figure'])].append((r['study'], y, ((hi-lo)/3.92)**2))
    return groups


def pool(rows):
    df = len(rows)-1
    def fit(tau2):
        weights = [1/(v+tau2) for _,_,v in rows]
        total = sum(weights)
        mean = sum(w*y for w,(_,y,_) in zip(weights,rows))/total
        q = sum(w*(y-mean)**2 for w,(_,y,_) in zip(weights,rows))
        return mean, q, total, total-sum(w*w for w in weights)/total

    _, q, _, c = fit(0)
    mean, residual, total, _ = fit(max(0,(q-df)/c))
    normal = 1.96/sqrt(total)
    modified = t.ppf(.975,df)*sqrt(max(1,residual/df)/total)
    return (exp(mean), exp(mean-normal), exp(mean+normal), q,
            exp(mean-modified), exp(mean+modified))


def table(a, n, c, m):
    """Event and total columns for ADHD, then comparison group."""
    return log(a*(m-c)/((n-a)*c)), 1/a+1/(n-a)+1/c+1/(m-c)


def compatible(n, m, target):
    """Candidate cells conditional on complete denominators and Wald intervals."""
    for a in range(1,n):
        for c in range(1,m):
            y,v = table(a,n,c,m)
            if tuple(round(exp(y+z*sqrt(v)),2) for z in (0,-1.96,1.96)) == target:
                yield a,c


def molina():
    # Table 1, adolescent and adult columns, lifetime use followed by disorder.
    # Disorder percentages are rounded. Fractional counts are illustrative.
    for f,a,c in [(3,61+163,49+104),(4,163*.093+195*.257,118*.263)]:
        row = ('scenario', *table(a,358,c,238))
        yield f, exp(row[1]), pool([r for r in inputs()[f] if r[0]!='Molina07']+[row])


def null_count(rows, variance):
    for i in range(1,101):
        if pool(rows+[('hypothetical',0,variance)]*i)[1] <= 1:
            return i
    return None


if __name__ == '__main__':
    from statistics import median
    for figure, rows in inputs().items():
        print(figure, *(round(x,3) for x in pool(rows)))
        for row in rows:
            est,lo,hi,_,ml,mh = pool([x for x in rows if x != row])
            if lo <= 1 or ml <= 1:
                print(row[0],*(round(x,3) for x in (est,lo,hi,ml,mh)))
    cocaine = inputs()[7]
    variances = [v for _,_,v in cocaine]
    print('Lambert weight', (1/min(variances))/sum(1/v for v in variances))
    print('Null scenarios', [null_count(cocaine,f(variances)) for f in (min,median)])
    print('Candidate Fischer counts', list(compatible(147,73,(1.57,.82,3.03))))
    print('Molina scenarios', list(molina()))
