"""Check whether reported odds ratios match exp(B) within printed precision."""
import csv
from math import exp
import re
from audit import CACHE, ET, clean, NUM


def precision(x):
    return .5 * 10**(-len(x.partition('.')[2]))


def compare(b, odds):
    center=float(b)
    value=float(odds)
    return (exp(center-precision(b)) <= value+precision(odds)
            and exp(center+precision(b)) >= value-precision(odds))


def screen(table):
    rows=table.findall('.//tr')
    if not rows:
        return
    header=[clean(c).lower() for c in rows[0]]
    b=[i for i,h in enumerate(header) if h in ('b','beta','β','coefficient','estimate')]
    odds=[i for i,h in enumerate(header) if h in ('or','odds ratio','exp(b)')]
    if len(b)!=1 or len(odds)!=1:
        return
    for j,tr in enumerate(rows[1:],2):
        if len(tr)!=len(header):
            continue
        coefficients=clean(tr[b[0]]).split()
        estimates=clean(tr[odds[0]]).split()
        if len(coefficients)!=len(estimates):
            continue
        for n,(x,y) in enumerate(zip(coefficients,estimates),1):
            if all(re.fullmatch(NUM,t) for t in (x,y)) and abs(float(x)) < 100:
                yield [j,n,x,y,round(exp(float(x)),6),int(compare(x,y))]


if __name__=='__main__':
    with open('odds.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['pmc','table','row','pair','coefficient','printed_OR','exp_B','compatible'])
        for paper in csv.DictReader(open('coverage.csv')):
            if paper['status']!='ok':
                continue
            root=ET.parse(CACHE/paper['pmc']/paper['source_file'])
            for i,table in enumerate(root.iter('table-wrap'),1):
                writer.writerows([paper['pmc'],i,*row] for row in screen(table))
