"""Sensitivity checks on selected full texts from historical ranks 101–250."""
from math import log
from scipy.stats import t, norm


def likelihood(present, absent, start):
    return (sum(present[start:]) / sum(present)) / (sum(absent[start:]) / sum(absent))


def calculations():
    # Bussing Table 5. Parent ratings by ascending band, diagnostic rows.
    ina = [7, 27, 37, 23, 43], [31, 39, 28, 21, 8]
    hyp = [8, 21, 30, 52], [48, 44, 38, 23]
    lr = likelihood(*ina, 3)
    # Wang Table II. Equal variance, two-sided t test, 19 + 20 - 2 df.
    ts = [3.41, 2.38, 2.18, 2.10, 2.37, 2.16, 2.24, 2.22, -3.26, -2.57, -2.16]
    p = [2 * t.sf(abs(v), 37) for v in ts]
    # Sprung Table 3. Approximate Wald p from rounded interval.
    se = (log(3.71) - log(1.03)) / (2 * norm.ppf(.975))
    return {
        '110 parent inattention >1.8 LR': lr,
        '110 parent inattention >2.4 LR': likelihood(*ina, 4),
        '110 parent hyperactivity >1.8 LR': likelihood(*hyp, 3),
        '110 inattention >1.8 posttest at 20%': lr/(4+lr),
        '144 childhood to adult': 3/61,
        '144 adult without childhood diagnosis': 28/31,
        '155 weighted persistence (%)': .589*39.7+.411*31.5,
        '155 normal approximation lower (%)': 36.3-1.96*4.6,
        '155 normal approximation upper (%)': 36.3+1.96*4.6,
        '160 motion exclusions': (56-39)/56,
        '160 smallest unadjusted p': min(p),
        '160 Bonferroni threshold': .05/90,
        '160 smallest Bonferroni p': min(1,90*min(p)),
        '160 corrected hits among reported regions': sum(v < .05/90 for v in p),
        '175 any comorbidity (%)': 33+16+18,
        '175 low versus high income crude ratio': 30/8,
        '212 repeated exposure approximate p': 2*norm.sf(log(1.95)/se),
        '215 childhood to age 18': 52/(52+195),
        '215 age 18 without childhood diagnosis': 110/(153+9),
        '215 without medication-only cases, lower': (110-9)/153,
        '215 without medication-only cases, upper': 110/153,
        '230 full criteria': 39/110,
        '230 full or symptomatic': (39+24)/110,
        '230 adding functional impairment': (39+24+16)/110,
        '230 broad persistence': (39+24+16+7)/110,
    }


if __name__ == '__main__':
    for name, result in calculations().items():
        print(f'{name}: {result:.6f}')
