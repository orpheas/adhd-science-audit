"""Aggregate checks. The archived MRI table is read from the original PMC XML."""
from math import sqrt,log
from statistics import NormalDist
from scipy.stats import f,t,chi2
from caudate import write, load
from imaging_inputs import ROOT
import xml.etree.ElementTree as ET
import re


def mri():
    table=ET.parse(ROOT/'cache/PMC5933934/PMC5933934.1.xml').find(".//table-wrap[@id='T4']")
    for tr in list(table.iter('tr'))[2:]:
        cells=[''.join(cell.itertext()).strip().replace('−','-') for cell in tr]
        if len(cells)!=10:
            continue
        for j,group in enumerate(('child','adolescent','adult')):
            sizes,p,raw=cells[1+3*j:4+3*j]
            a,b=map(int,sizes.split('/'))
            d,lo,hi=re.split(r'\(|\s*–\s*',raw.rstrip(')'))
            # A formatting hypothesis for the approximation only. Retain all printed fields.
            def number(s):
                return float(s) if '.' in s else float(s)/100
            estimate=number(d)
            se=sqrt(1/a+1/b+estimate**2/(2*(a+b-2)))
            excludes=number(lo)*number(hi)>0
            yield dict(region=cells[0],group=group,n_cases=a,n_controls=b,p=p,printed=raw,
                       missing_decimal=any('.' not in x for x in (d,lo,hi)),
                       reversed=number(lo)>number(hi),nominal_conflict=excludes!=(float(p)<.05),
                       approx_low=round(estimate-1.96*se,4),approx_high=round(estimate+1.96*se,4))


def calculations():
    checks=[]
    def add(rank,label,formula,value):
        checks.append(dict(rank=rank,check=label,calculation=formula,value=round(value,7)))
    def pct(rank,label,a,b):
        add(rank,label,f'100 * {a} / {b}',100*a/b)
    add(22,'Clinician gap in SMDs','1.02 - 0.78',1.02-.78)
    add(31,'Illustrative variance percent','74 / 3',74/3)
    for rank,a,b in [(36,11,82.3),(41,9.4,89.4)]:
        for delta in [-.05,0,.05]:
            add(rank,'Weighted product (%)',f'{a+delta:.2f} * {b+delta:.2f} / 100',(a+delta)*(b+delta)/100)
    for rank,a,b in [(57,59,35),(76,3.6,1.4)]:
        add(rank,'Descriptive gap',f'{a} - {b}',a-b)
    pct(46,'Absent at follow-up',143,579)
    add(55,'Reduction in log odds (%)','100 * (1 - ln(1.58)/ln(2.29))',100*(1-log(1.58)/log(2.29)))
    for x in (7,3.2,9.7):add(78,'F upper tail',f'F(1,14) = {x}',f.sf(x,1,14))
    for k in (1,2):add(78,'Within-group p',f'{k} tail(s), t(9) = 1.8',k*t.sf(1.8,9))
    for p in (38,22,12):
        count,=[i for i in range(77) if round(i/76*100)==p]
        add(83,'Implied outcome count',f'{p}% of 76, nearest whole percent',count)
    add(83,'Studies in both categories','37 + 15 - 48',37+15-48)
    for x in (.31,.37):add(90,'Shared variance (%)',f'100 * {x}^2',x*x*100)
    return sorted(checks,key=lambda r:r['rank'])


if __name__=='__main__':
    write('hundred_checks.csv',calculations())
    write('hundred_mri.csv',mri())
