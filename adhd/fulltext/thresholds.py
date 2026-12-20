"""Conservative 0.05 threshold screen for ordinary unadjusted reference tests."""
import csv
from math import sqrt, isfinite
from report import read
import audit
from tools.verifiers.statcheck import PATTERNS, stats

def radius(raw):
    return .5 * 10**(-len(raw.partition('.')[2]))

def crossing(metric, text):
    kind=metric.removeprefix('p:')
    match=dict(PATTERNS)[kind].fullmatch(text)
    if not match:
        return
    *degrees,stat,op,p=match.groups()
    if any(c in p for c in 'eEx×'):
        return
    op={'&lt;':'<','&gt;':'>'}.get(op,op)
    reported=float(p)
    below=(op=='<' and reported<=.05 or op=='≤' and reported<.05 or
           op=='=' and reported+radius(p)<.05)
    above=(op in ('>','≥') and reported>=.05 or op=='=' and reported-radius(p)>.05)
    if not (below or above):
        return
    df=list(map(float,degrees))
    value=abs(float(stat.replace('−','-')))
    delta=radius(stat)
    def tail(x):
        if kind=='F':
            return stats.f.sf(x,*df)
        if kind=='chi2':
            return stats.chi2.sf(x,*df)
        if kind=='z':
            return 2*stats.norm.sf(x)
        if kind=='r':
            if x>=1:
                return 0.
            x=x*sqrt(df[0]/(1-x*x))
        return 2*stats.t.sf(x,*df)
    low,high=tail(value+delta),tail(max(0,value-delta))
    if not all(map(isfinite,[low,high])):
        return
    if below and low>.05 or above and high<.05:
        return ['reported below' if below else 'reported above',format(low,'.8g'),format(high,'.8g')]

def candidates():
    for row in read('older_checks'):
        if row['status']=='review' and row['metric'].startswith('p:'):
            result=crossing(row['metric'],row['printed'])
            if result:
                yield [row[k] for k in ('pmid','location','metric','printed')]+result

if __name__=='__main__':
    with open('thresholds.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('pmid location metric printed direction p_min p_max'.split())
        writer.writerows(candidates())
