"""Printed summary checks. Run from adhd/fulltext with NumPy and SciPy."""
import csv
from math import sqrt
import numpy as np
from scipy import stats


def half_unit(s):
    return .5 * 10**-len(s.split('.')[1])


def intervals(row):
    rank, test, a, b, v, op, p, exp, tails = row
    if test == 'F':
        dist, mult = stats.f(int(a), int(b)), 1
    else:
        assert test == 't'
        dist, mult = stats.t(int(a)), int(tails)
    low, high = [mult*dist.sf(abs(float(v))+sign*half_unit(v)) for sign in (1,-1)]
    pl, ph = [(float(p)+sign*half_unit(p))*10**int(exp or 0) for sign in (-1,1)]
    ok = low < float(p) if op == '<' else low <= ph and high >= pl
    return low, high, ok


def sign_bound():
    # For 18 observed out of 20, bound the shift in their mean using
    # the between-subsets sum of squares <= the full group sum of squares.
    gap = .21 - .155*sqrt(19*2/(18*20))
    between = (18*20/38)*gap*6.10
    within = 19*.125*.45 + sqrt(19*17)*.155*1.65
    return gap, between, within


def behavior():
    scores = np.loadtxt('vaidya_errors.txt')
    assert scores.shape == (16,4)
    for task, col in [('stimulus',0),('response',2)]:
        change = scores[:,col]-scores[:,col+1]
        a,c = change[:10],change[10:]
        def paired(x):
            return stats.ttest_1samp(x,0,alternative='greater').pvalue
        def interaction(x,y):
            return stats.ttest_ind(x,y,equal_var=True).pvalue
        leave = [paired(np.delete(a,i)) for i in range(len(a))]
        group = [interaction(np.delete(a,i),c) for i in range(len(a))]
        group += [interaction(a,np.delete(c,i)) for i in range(len(c))]
        yield task, paired(a), min(leave), max(leave), sum(p<.05 for p in leave), interaction(a,c), min(group), max(group)


if __name__ == '__main__':
    with open('hundred_tests.csv') as f:
        for i,row in enumerate(list(csv.reader(f))[1:],1):
            print(i, *intervals(row))
    print('Rank 48',sign_bound())
    for line in behavior():
        print(*line)
