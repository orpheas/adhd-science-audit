"""Reconcile repeated MRI tests, supplemental contrasts and incremental accuracy."""
from itertools import product

import openpyxl
from scipy.stats import binomtest

from caudate import ROOT, write
from diagnostic_checks import table


def hsieh():
    for row in table(10520784, 'T1')[2:]:
        if len(row) == 1:
            model, = row
            continue
        se, sp, acc = map(float, row[-3:])
        for n, m in [(180, 190), (190, 180)]:
            a, b = round(se*n/100), round(sp*m/100)
            residual = max(abs(se-100*a/n), abs(sp-100*b/m),
                           abs(acc-100*(a+b)/(n+m)))
            if residual <= .01:
                yield dict(model=model, features=row[0], sensitivity=se,
                           specificity=sp, accuracy=acc, first_total=n,
                           second_total=m, first_correct=a, second_correct=b,
                           max_error_pp=round(residual, 6))


def zhou():
    book = openpyxl.load_workbook(ROOT/'cache/PMC8477011/Table_1.XLSX', data_only=True)
    main = {}
    for row in table(8477011, 'T3')[1:]:
        if len(row)==7:
            modality = row[0].lower()
        main[modality, row[-6]] = list(map(float, row[-5:]))
    for idx in (3, 4):
        seen = {}
        for number, row in enumerate(list(book.worksheets[idx].values)[2:], 3):
            if row[0]:
                metric = row[0]
                proposed = row[1 if idx==3 else 2]
            if idx==3:
                modality = (row[3] or modality).lower()
                comparator = modality+' '+row[4]
                assert main[modality, row[4]][(number-3)//12] == row[5]
            else:
                comparator = row[4]
            key = (metric, comparator, *row[5:])
            yield dict(sheet=f'S{idx+1}', row=number, metric=metric,
                       comparator=comparator, proposed=proposed, baseline=row[5],
                       difference=round(proposed-row[5], 7), baseline_sd=row[6],
                       statistic=row[7], p=row[8], repeats_row=seen.get(key, ''))
            seen[key] = number


def errors(score):
    # Five balanced folds on 162 participants. Enumerate errors grouped by fold size.
    return {a+b for a,b in product(range(97),range(67))
            if abs(1-(a/32+b/33)/5-score)<.0005}


def oztekin():
    ratings = float(table(8167232, 'tbl0005')[3][1])
    full = .944  # Results, combined model
    for first, second in product(errors(ratings), errors(full)):
        for common in range(min(first, second)+1):
            wins, losses = first-common, second-common
            yield dict(ratings_errors=first, full_errors=second, shared=common,
                       corrected=wins, newly_wrong=losses,
                       paired_p=binomtest(wins,wins+losses).pvalue)


if __name__ == '__main__':
    for name, rows in [('hsieh', hsieh), ('zhou', zhou), ('oztekin', oztekin)]:
        write('mri_'+name+'.csv', rows())
