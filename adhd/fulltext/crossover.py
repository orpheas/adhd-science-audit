"""Recheck published go/no-go contrasts using PMC article XML, version 1."""
from math import hypot, sqrt
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

from scipy.stats import t
from caudate import write

TRIALS = {'3757725': 'methylphenidate', '4215398': 'atomoxetine', '10790846': 'guanfacine XR'}


def rows(xml, table):
    for tr in xml.find(f".//table-wrap[@id='{table}']").iter('tr'):
        cells = [''.join(''.join(i.itertext()).split()).replace('−', '-') for i in tr]
        if len(cells) < 5 or not cells[0].startswith(('ACC', 'Accuracy', 'RT', 'Oxy', 'CH18')):
            continue
        name = cells[0].lower()
        outcome = ('RT' if name.startswith('rt') else 'CH18' if '18' in name else
                   'CH10' if 'oxy' in name else 'no-go' if 'no-go' in name else 'go')
        yield outcome, cells[1:]


def half(s):
    return 0.5 * 10**(-len(s.partition('.')[2]))


def check(pmc, table, outcome, condition, n, data, control=None):
    m, s, stat, prob = data[:4]
    prob = re.match(r'[0-9.]+', prob)[0]
    diff, sd, dm, ds = float(m), float(s), half(m), half(s)
    df = n-1
    if control:
        cm, cs = control
        diff = float(cm)-diff
        dm += half(cm)
        sd = hypot(sd, float(cs))
        ds = hypot(ds, half(cs))  # conservative bound by triangle inequality
        df = 2*n-2
    se = sd / sqrt(n)
    low = max(0, abs(diff)-dm)*sqrt(n)/(sd+ds)
    high = (abs(diff)+dm)*sqrt(n)/(sd-ds)
    fit = low-half(stat) <= abs(float(stat)) <= high+half(stat)
    margin = t.ppf(.975, df)*se
    scale = 100 if pmc == '10790846' and outcome in ('go','no-go') else 1
    return dict(pmc=pmc, drug=TRIALS[pmc], table=table, outcome=outcome, contrast=condition,
                n_per_condition=n, df=df, control_mean=control[0] if control else '',
                control_sd=control[1] if control else '', mean=m, sd=s, printed_t=stat,
                printed_p=prob, p_from_printed_t=round(2*t.sf(abs(float(stat)),df),6),
                abs_t=round(abs(diff)/se,5), abs_t_min=round(low,5), abs_t_max=round(high,5),
                t_compatible=fit, p_from_moments=round(2*t.sf(abs(diff)/se,df),6),
                unit={'RT':'ms','go':'pp','no-go':'pp'}.get(outcome,'mM mm'),
                estimate=round(scale*diff,5), ci_low=round(scale*(diff-margin),5),
                ci_high=round(scale*(diff+margin),5))


def audit(folder):
    for pmc in TRIALS:
        xml = ET.parse(folder/f'PMC{pmc}.1.xml')
        if pmc == '10790846':
            for table in ('T4','T6'):
                for name, cells in rows(xml, table):
                    yield check(pmc, table, name, 'drug-placebo change', int(cells[0]), cells[1:])
            continue
        for name, cells in rows(xml, 't0015'):
            yield check(pmc, 't0015', name, 'drug-placebo change', 16, cells)
        for name, cells in rows(xml, 't0010'):
            stride = 4 if pmc == '3757725' else 5
            for i, cond in enumerate(('pre','post-placebo','post-drug')):
                yield check(pmc, 't0010', name, 'control minus '+cond, 16,
                            cells[2+i*stride:], cells[:2])


if __name__ == '__main__':
    write('crossover_tests.csv', audit(Path(sys.argv[1])))
