"""Reconstruct conventional unadjusted Table 1 comparisons, PMID 34899414."""
from itertools import product
from math import erfc, sqrt

n, m = 1006, 129

def possible_counts(size, percent):
    # Include both half-percent boundaries conservatively.
    return [k for k in range(size+1) if abs(100*k-percent*size)*2 <= size]

def pearson_p(a, b):
    pooled = (a+b)/(n+m)
    se = sqrt(pooled*(1-pooled)*(1/n+1/m))
    return erfc(abs(a/n-b/m)/se/sqrt(2))

if __name__ == '__main__':
    t = [(b-a)/sqrt(s*s/n+u*u/m) for a,b,s,u in product(
        (37.65,37.75),(45.35,45.45),(15.45,15.55),(16.85,16.95))]
    print('Age |Welch t|', min(t), max(t))
    for label,x,y in [('female',34,44),('non-Caucasian',31,33)]:
        ps = [pearson_p(a,b) for a,b in product(possible_counts(n,x), possible_counts(m,y))]
        print(label, 'Pearson p', min(ps), max(ps))
