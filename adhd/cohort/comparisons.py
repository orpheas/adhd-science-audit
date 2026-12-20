"""Exploratory trial-level link comparisons. Uses two-sided Fisher tests."""
from scipy.stats import fisher_exact
import csv
from pathlib import Path


def compare(label, first, second, field):
    matrix = []
    for group in (first, second):
        yes = sum(int(r[field]) for r in group)
        matrix.append([yes, len(group)-yes])
    print(label, field, matrix, 'Fisher p', round(float(fisher_exact(matrix).pvalue), 4))


if __name__ == '__main__':
    with Path(__file__).with_name('trials.csv').open() as f:
        rows = [r for r in csv.DictReader(f) if r['included']=='1']
    for field in ('posted','linked'):
        compare('Industry vs other', [r for r in rows if r['sponsor_class']=='INDUSTRY'],
                [r for r in rows if r['sponsor_class']!='INDUSTRY'], field)
    for label, group in [('All classifiable',rows),
                         ('One p-value',[r for r in rows if '|' not in r['primary_p']])]:
        compare(label,[r for r in group if r['screen']=='any below .05'],
                [r for r in group if r['screen']=='none below .05'],'linked')
