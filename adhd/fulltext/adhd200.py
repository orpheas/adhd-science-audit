"""Reconstruct compatible counts from transcribed ADHD-200 tables.

Percentages are integers in hundredths of a percentage point unless
otherwise specified. Include both endpoints of the rounding interval.
"""
from itertools import product


def counts(n, value, scale=10000):
    return [k for k in range(n + 1) if 2 * abs(scale * k - n * value) <= n]


def compatible(n, rates, cases=None):
    accuracy, sensitivity, specificity = rates
    correct = counts(n, accuracy)
    for p in ([cases] if cases is not None else range(1, n)):
        for tp, tn in product(counts(p, sensitivity), counts(n-p, specificity)):
            if tp + tn in correct:
                yield tp, p-tp, tn, n-p-tn  # TP FN TN FP


# Dai Table 4 and Cheng Table 2, binary accuracy, sensitivity, specificity
DAI = dict(CT=(5562,2267,8191), GMP=(5680,3467,7447), ReHo=(5680,1757,9030),
           FC=(5917,4400,7128), MKL=(6154,4133,7766))
CHENG = dict(all_features=(7615,6327,8511), partial=(7113,5612,8156),
             pearson=(6778,4694,8227), spatial=(6318,4082,7872),
             combined=(7322,5816,8369), falff_reho=(6485,4898,7589))
# Bohland Table 12, test n, FP share, FN share, accuracy in percent
SITES = [(50,6,32,62),(11,0,18,82),(23,0,35,65),(41,10,22,68),
         (34,9,18,74),(9,11,44,44)]


def site_counts():
    for n, fp, fn, accuracy in SITES:
        yield next((row for row in product(*(counts(n,v,100) for v in
                    (fp,fn,accuracy))) if sum(row)==n), None)


if __name__ == '__main__':
    print('Consortium points %', 119/195*100)
    print('Brown Table 2 medication total %', sum([340,0,633])/10,
          'possible missing counts', counts(94,633,1000))
    print('Brown Table 4', [counts(171,v,1000) for v in (550,690,655,637,591)])
    for name, data, n, cases in [('Dai',DAI,169,None), ('Cheng',CHENG,239,98)]:
        for label, rates in data.items():
            print(name, label, 'TP FN TN FP', list(compatible(n,rates,cases)))
    print('Colby binary balanced accuracy % (official, combined, KKI, OHSU)',
          [(s+t)/2 for s,t in [(33,79),(24,85),(0,100),(0,93)]])
    print('Bohland FP FN correct', list(site_counts()))
    print('Bohland pooled %', 100*sum(r[2] for r in site_counts())/sum(r[0] for r in SITES))
