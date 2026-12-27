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
    for stat in (8.3,12.29):
        add(19,'F upper tail',f'F(1,280) = {stat}',f.sf(stat,1,280))
    add(22,'Clinician gap in SMDs','1.02 - 0.78',1.02-.78)
    for a,b in [(44,53),(42,53),(11,53)]:pct(24,'Training sample percent',a,b)
    for a in [77,1451]:add(27,'Binding ratio',f'{a} / 5',a/5)
    add(31,'Illustrative variance percent','74 / 3',74/3)
    for a,b in [(.85,.47),(1.06,.43)]:add(33,'Spatial minus verbal',f'{a} - {b}',a-b)
    for rank,a,b in [(36,11,82.3),(41,9.4,89.4)]:
        for delta in [-.05,0,.05]:
            add(rank,'Weighted product (%)',f'{a+delta:.2f} * {b+delta:.2f} / 100',(a+delta)*(b+delta)/100)
    for rank,a,b in [(39,68,56),(39,68,25),(40,11,1),(40,16,4),(45,46,5),(45,66,12),
                     (45,12,5),(45,66,46),(57,59,35),(65,38,4),(76,3.6,1.4), (92,.76,.25)]:
        add(rank,'Descriptive gap',f'{a} - {b}',a-b)
    pct(46,'Absent at follow-up',143,579)
    for x in (7.51,7.29):add(53,'Chi-square upper tail',f'chi2(1) = {x}',chi2.sf(x,1))
    add(55,'Reduction in log odds (%)','100 * (1 - ln(1.58)/ln(2.29))',100*(1-log(1.58)/log(2.29)))
    add(58,'Illustrative overlap (%)','200 * Phi(-0.408/2)',200*NormalDist().cdf(-.408/2))
    add(61,'Any positive (%)','100 * (1 - .95^5)',100*(1-.95**5))
    add(65,'Ratio','38 / 4',38/4)
    for a,b in [(112,140),(105,120)]:pct(69,'Retained (%)',a,b)
    for x in (7,3.2,9.7):add(78,'F upper tail',f'F(1,14) = {x}',f.sf(x,1,14))
    for k in (1,2):add(78,'Within-group p',f'{k} tail(s), t(9) = 1.8',k*t.sf(1.8,9))
    pct(80,'With follow-up and imaging (%)',97,163)
    for p in (38,22,12):
        count,=[i for i in range(77) if round(i/76*100)==p]
        add(83,'Implied outcome count',f'{p}% of 76, nearest whole percent',count)
    add(83,'Studies in both categories','37 + 15 - 48',37+15-48)
    add(89,'Excess deaths per 10000 person-years','5.85 - 2.21',5.85-2.21)
    add(89,'Crude ratio','5.85 / 2.21',5.85/2.21)
    for x in (.31,.37):add(90,'Shared variance (%)',f'100 * {x}^2',x*x*100)
    add(93,'Neither lower (%)','100 - 47.9 - 32',100-47.9-32)
    add(93,'Neither upper (%)','100 - max(47.9,32)',100-47.9)
    add(94,'Relatives per index participant','822 / (140 + 120)',822/260)
    add(100,'Mean sample','5768 / 155',5768/155)
    return sorted(checks,key=lambda r:r['rank'])


if __name__=='__main__':
    write('hundred_checks.csv',calculations())
    write('hundred_mri.csv',mri())
