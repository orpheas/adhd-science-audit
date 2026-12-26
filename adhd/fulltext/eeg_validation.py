"""Audit EEG validation units, matrix counts and fold-level test bounds."""
from math import sqrt

from caudate import write
from diagnostic_checks import table

# True classes in rows, predictions in columns, as printed in the figures.
FIGURES = [
    ('Barua', '3a', 'ten-fold', 2287, 43, 142, 1701),
    ('Barua', '3b', 'LOSO', 1913, 417, 504, 1339),
    ('Attallah', '5', 'Q-SVM', 3513, 84, 48, 4513),
    ('Attallah', '5', 'C-SVM', 3560, 37, 37, 4524),
    ('Attallah', '5', 'M-SVM', 3476, 121, 60, 4501),
    ('Attallah', '5', 'k-NN', 3549, 48, 51, 4510),
    ('Attallah', '5', 'ANN', 3476, 121, 112, 4449),
]


def matrices():
    scores = table(10968027, 'biomimetics-09-00188-t007')
    for paper, fig, model, tn, fp, fn, tp in FIGURES:
        n = tn + fp + fn + tp
        row = dict(paper=paper, figure=fig, model=model, tn=tn, fp=fp, fn=fn,
                   tp=tp, total=n, errors=fp+fn, accuracy=round(100*(tp+tn)/n, 3),
                   positive_recall=round(100*tp/(tp+fn), 3),
                   negative_recall=round(100*tn/(tn+fp), 3),
                   table7_sensitivity='', table7_specificity='')
        if paper == 'Attallah':
            features = '1000' if model in ('M-SVM', 'C-SVM') else '1500'
            score, = [r for r in scores if r[0] == model and r[2] == features]
            row.update(table7_sensitivity=score[3], table7_specificity=score[4])
        yield row


def comparisons():
    for number, group in [(1, 'channel'), (2, 'vote')]:
        for label, acc, _, loso, _ in table(9600696, f'diagnostics-12-02544-t00{number}')[2:-1]:
            yield dict(group=group, index=int(label), ten_fold=acc, loso=loso,
                       drop_pp=round(float(acc)-float(loso), 2))


def subsets():
    for number, method in [(7, 'forward'), (9, 'backward')]:
        for row in table(10877365, f'tbl00{number}0')[1:]:
            if row[0]:
                yield dict(method=method, channels=row[0], f1=row[1],
                           accuracy=row[2], precision=row[3], recall=row[4])


def bounds(a, b, folds=400):
    """Conservative ordinary |t| ceilings for two-person fold accuracies in %."""
    # Allow half a percentage point on either side of each printed mean.
    gap = abs(a-b)+1
    # For differences D in {-100,-50,0,50,100}, D² >= 50|D|.
    # For each group separately, (X-50)(X-100) >= 0.
    def variance_floor(x):
        return min((m-50)*(100-m) for m in (x-.5, x+.5))
    if not (50.5 <= min(a,b) <= max(a,b) <= 99.5 and gap < 50):
        raise ValueError('outside applicable mean range')
    return (sqrt((folds-1)*gap/(50-gap)),
            gap*sqrt((folds-1)/(variance_floor(a)+variance_floor(b))))


if __name__ == '__main__':
    write('eeg_matrices.csv', matrices())
    write('eeg_votes.csv', comparisons())
    write('eeg_subsets.csv', subsets())
    for name, acc, reported in [('RNN', 86, -34), ('SNN', 78, -132)]:
        print(name, reported, bounds(88, acc))
