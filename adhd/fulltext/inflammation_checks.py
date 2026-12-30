"""Reconstruct Chang 2021 Fig 3 from printed summaries, plus source checks."""
from math import sqrt
from statistics import NormalDist

# control mean, SD, n, then ADHD mean, SD, n
FIGURE = {
    'Oades': (1.69, .68, 21, 1.6, .78, 21),
    'Verlaet': (6.418, .492, 69, 6.308, .553, 57),
    'Chang': (426.56, 265.21, 18, 239.72, 270.5, 71),
}
SOURCE = dict(FIGURE, Oades=(1.69, .72, 19, 1.6, .78, 19))


def effect(a, b, n, c, d, m):
    total = n + m
    sd = sqrt(((n-1)*b*b + (m-1)*d*d)/(total-2))
    g = (a-c)/sd * (1-3/(4*total-9))
    return g, 1/n + 1/m + g*g/(2*(total-3.94))


def pool(rows):
    pairs = [effect(*r) for r in rows.values()]
    w = sum(1/v for g, v in pairs)
    mean = sum(g/v for g, v in pairs)/w
    q = sum((g-mean)**2/v for g, v in pairs)
    tau2 = max(0, (q-len(rows)+1)/(w-sum(v**-2 for g, v in pairs)/w))
    weights = [1/(v+tau2) for g, v in pairs]
    g = sum(x*y for (x, v), y in zip(pairs, weights))/sum(weights)
    se = sqrt(1/sum(weights))
    return g, g-1.96*se, g+1.96*se, 2*NormalDist().cdf(-abs(g/se)), q, tau2


if __name__ == '__main__':
    print('Two-sided p from Z=2.01:', round(2*NormalDist().cdf(-2.01), 6))
    for label, rows in [('Figure 3', FIGURE), ('Oades Table 3 substitution', SOURCE)]:
        print(label, 'omission, g, lower 95%, upper 95%, p, Q, tau^2')
        for omit in ['none', *rows]:
            out = pool({k:v for k,v in rows.items() if k != omit})
            print(omit, *(f'{x:.5f}' for x in out))
    print('Anand rows 10 and 11, listed vs source ADHD totals:', 24+14, 21+14)
    print('Allred nominal results / comparisons:', (40+9)/(27*5*7))
    print('Allred VEGF family:', 20/(3*5*7))
    print('Chang four-marker Bonferroni sensitivity:', 4*pool(FIGURE)[3])
    print('Ferencova TNF SD implied by subgroup SEMs')
    for mean, female, fsem, male, msem in [(2.22,1.74,.14,2.38,.23),
                                            (3.73,4.06,.47,3.62,.25)]:
        ss = 4*5*fsem**2 + 14*15*msem**2 + 5*(female-mean)**2 + 15*(male-mean)**2
        print(round(sqrt(ss/19), 3))
    from scipy.stats import f
    for name, value, df in [('IgE', .779, 97), ('IgG', .182, 111), ('TNF', .993, 120)]:
        print('Verlaet Table 4', name, round(f.sf(value, 1, df), 5))
