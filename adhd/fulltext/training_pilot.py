"""Klingberg et al. (2002), Figure 1. No cross-panel participant matching."""
from itertools import combinations
from statistics import mean
from scipy.stats import ttest_ind

# Post minus pre. Figure 1a sums two directions. Panel c is digitized.
PANELS = {
    'Span board sum': ([5,5,4.5,4,3,3,3], [3.5,2.5,2,.5,0,-.5,-2.5]),
    'Raven': ([12,11,9,5,5,4,2], [4,3,0,0,0,-1,-2]),
    'Head movements': ([-328,-601,-587,-881,-1026], [780,659,637,345,297,149,-169]),
}


def check(a,b):
    # Equal-sized groups of observations have equal weighting within each split.
    pool = a+b
    def numerator(subset):
        return len(pool)*sum(subset)-len(a)*sum(pool)
    observed = abs(numerator(a))
    splits = [abs(numerator(x)) for x in combinations(pool,len(a))]
    return (mean(a), mean(b), ttest_ind(a,b).pvalue/2,
            ttest_ind(a,b,equal_var=False).pvalue,
            sum(x>=observed for x in splits),len(splits))


if __name__ == '__main__':
    for name,panel in PANELS.items():
        print(name,check(*panel))
