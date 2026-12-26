"""Cross-check published PET summary statistics and four SPECT plots."""
import numpy as np
from scipy.stats import f, pearsonr

from caudate import load, write
from diagnostic_checks import table


def genotypes():
    for name, total, control, adhd in table(7138849, 'Tab1')[4:]:
        def counts(cell):
            return np.array([int(x) for x in cell.split('/')])
        def dose(group):
            return round((group[1]+2*group[2])/group.sum(), 6)
        a, b = counts(adhd), counts(control)
        yield dict(variant=name, adhd=adhd, controls=control, total=total,
                   adhd_n=a.sum(), control_n=b.sum(),
                   adds_up=np.array_equal(a+b, counts(total)),
                   adhd_minor=dose(a), control_minor=dose(b),
                   adhd_reverse=round(2-dose(a),6), control_reverse=round(2-dose(b),6))


def mixed_tests():
    for name, num, den, statistic, printed in table(7138849, 'Tab3')[1:5]:
        variant = name.split()[-1]
        # Results gives a different value for rs130058.
        for source, value in [('Table 3', float(statistic)), ('Results', 1.67)]:
            if source=='Results' and variant!='rs130058':
                continue
            def tail(x):
                return f.sf(x, int(num), int(den))
            yield dict(variant=variant, source=source, df1=num, df2=den, F=value,
                       reported_p=printed, p=tail(value), low_p=tail(value+.005),
                       high_p=tail(value-.005))


def plots():
    for row in load('aster_points'):
        points = np.fromstring(row.pop('xy_pairs'), sep=' ').reshape(-1,2)
        for omit in range(-1,len(points)):
            sample = points if omit==-1 else np.delete(points,omit,axis=0)
            x, y = sample.T
            r,p = pearsonr(x,-y)  # pixel y increases downwards
            yield dict(**row, omitted_pair=omit+1, n=len(x), r=round(r,6), p=round(p,6))


if __name__ == '__main__':
    write('kautzky_counts.csv',genotypes())
    write('kautzky_tests.csv',mixed_tests())
    write('aster_correlations.csv',plots())
