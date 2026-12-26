"""Read PMC HTML for the two oddball trials and check rates and contrasts."""
from math import hypot, sqrt
from pathlib import Path
import sys
from scipy.stats import t
from caudate import write, load

MPH, ATX = '4478959', '4478726'
DRUG = {MPH:'methylphenidate', ATX:'atomoxetine'}


def table(folder, pmc, num):
    from bs4 import BeautifulSoup
    doc = BeautifulSoup((folder/f'PMC{pmc}.html').read_bytes(), 'html.parser')
    for row in doc.find(id=f't00{num}').select('table tr'):
        yield [''.join(cell.text.split()).replace('−','-') for cell in row.select('td,th')]


def contrasts(folder):
    for pmc, num, n in [(MPH,4,22),(ATX,3,15),(ATX,6,15)]:
        rows = list(table(folder, pmc, num))[2:]
        outcomes = ([f'{measure} {kind}' for measure in ('RT','CV','commission','omission','accuracy')
                     for kind in ('target','standard')] + ['CH10'] if pmc == MPH else
                    ['RT target','commission target','omission target'] if num == 3 else ['CH10','CH22'])
        for outcome, cells in zip(outcomes, rows, strict=True):
            m, sd, stat, p = cells[-4:]
            p = p[:5]
            calc = 2*t.sf(abs(float(stat)),n-1)
            yield dict(pmc=pmc, table=num, drug=DRUG[pmc], n=n, outcome=outcome,
                       printed_change=m, sd=sd, printed_t=stat, printed_p=p,
                       paired_p=round(calc,6), below_05=calc<.05, below_025=calc<.025)


def balances(folder):
    for num in (3,4):
        rows = list(table(folder, MPH, num))[(3 if num==3 else 2):]
        for i, kind in enumerate(('target','standard')):
            for j, cond in enumerate(('control','placebo','drug') if num==3 else ('contrast',)):
                idx = (-10,-8,-4)[j] if num==3 else -4
                a,b,c = [float(rows[k+i][idx]) for k in (4,6,8)]
                expected = 100 if num==3 else 0
                total = round(a+b+c,2)
                yield dict(table=num, trial=kind, condition=cond, commission=a, omission=b,
                           accuracy=c, total=total, expected=expected, compatible=abs(total-expected)<=.15)


def margins(folder):
    for r in load('crossover_tests'):
        if r['outcome']=='CH10' and r['contrast']=='control minus post-drug':
            yield margin(r['pmc'], r['drug'], 'go/no-go', 16,
                         [r[k] for k in ('control_mean','control_sd','mean','sd')])
    for pmc,num,n in ((MPH,3,22),(ATX,4,15)):
        row = next(r for r in table(folder,pmc,num) if any('CH10' in c or '(CH)10' in c for c in r))
        cells = row[2:] if num==3 else row[1:]
        yield margin(pmc, DRUG[pmc], 'oddball', n, cells[:2]+cells[-4:-2]
                     if num==3 else cells[:2]+cells[-6:-4])


def margin(pmc, drug, task, n, data):
    cm, cs, m, s = map(float,data)
    half = t.ppf(.95,2*n-2)*hypot(cs,s)/sqrt(n)
    d = cm-m
    return dict(pmc=pmc, drug=drug, task=task, n_per_group=n, control_mean=cm, control_sd=cs,
                drug_mean=m, drug_sd=s, difference=round(d,5), low90=round(d-half,5),
                high90=round(d+half,5), minimum_margin=round(abs(d)+half,5),
                margin_in_control_sds=round((abs(d)+half)/cs,3))


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    write('oddball_tests.csv',contrasts(folder))
    write('oddball_rates.csv',balances(folder))
    write('frontal_margins.csv',margins(folder))
