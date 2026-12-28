"""Check MTA Tables 1–3 under a chi-square reference and published rounding."""
import csv
from pathlib import Path
import re
from scipy.stats import chi2


def models():
    with Path(__file__).with_suffix('.csv').open() as f:
        return list(csv.DictReader(f))


def checks(rows):
    for r in rows:
        for term in ('group','time','interaction'):
            if not r[term]:
                continue
            stat,df,prob = re.fullmatch(r'([\d.]+)\((\d+)\)(\.\d+)',r[term].replace(' ','')).groups()
            half = .5*10**(-len(stat.split('.')[1]))
            lo,hi = chi2.sf([float(stat)+half,float(stat)-half],int(df))
            p = float(prob)
            width = .5*10**(1-len(prob))
            fits = lo <= p+width and (p==.0001 or hi >= p-width)
            yield (r['table'],r['outcome'],term,r[term],lo,hi,fits)


if __name__ == '__main__':
    rows=models()
    for tab in '123':
        subset=[r for r in rows if r['table']==tab]
        print(tab,len(subset),sum(bool(r['reported_effect']) for r in subset))
    results=list(checks(rows))
    print(len(results))
    for result in results:
        if not result[-1]:
            print(*result[:4],*(round(p,5) for p in result[4:6]))
