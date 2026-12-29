"""Reconstruct counts in Shaw et al. (2012), PMC3520745, Results Figs 5–7."""
from itertools import product
from scipy.stats import fisher_exact


def splits():
    # Total outcomes, rounded benefits by comparison, no difference vs untreated.
    # Percentages are of 76, not of the 55 favorable results.
    def compatible(p):
        return [k for k in range(77) if abs(100*k/76-p) <= .5]
    for improve,change,stable,same in product(*map(compatible,(38,22,12,25))):
        if improve+change+stable != 55:
            continue
        # Both poorer-outcome categories are explicitly positive. The printed
        # 1.5% for each is approximate, so infer counts from the remainder.
        for worse in range(1,21-same):
            yield (improve,same,worse),(change,stable,21-same-worse)


def partitions():
    # Fig 6 order for the four groups in Fig 7. Use integer arithmetic,
    # inclusive half-percentage-point rounding and at least one result each.
    def possible(p):
        return [(k,n) for n in range(1,30) for k in range(n+1)
                if 2*abs(100*k-p*n)<=n]
    for groups in product(*map(possible,(67,50,50,33))):
        if tuple(map(sum,zip(*groups))) == (6+11,7+22):
            yield groups


def regional():
    # Results specify four European drug/addiction successes, two others,
    # and one European non-benefit whose category is unknown.
    for drug,_a,_s,_o in partitions():
        wins,n=drug
        for miss in (0,1):
            yield ((4,4+miss),(wins-4,n-4-miss)),((2,3-miss),(11-wins+4,22-n+4+miss))


if __name__ == '__main__':
    for direct,baseline in splits():
        print('Untreated comparison, baseline comparison',direct,baseline)
        print('Favorable percentages',100*direct[0]/sum(direct),
              100*sum(baseline[:2])/sum(baseline))
    print('Favorable/total pairs',list(partitions()))
    print('European and Northern American pairs by stratum',sorted(set(regional())))
    print('Illustrative two-sided Fisher p assuming independent results',
          fisher_exact([[6,1],[11,11]]).pvalue)
