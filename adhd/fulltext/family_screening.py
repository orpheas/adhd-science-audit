"""Recalculate published aggregate results for historical ranks 53 and 71."""
from math import comb, erfc, sqrt


def exact(a, b):
    """Two-sided binomial probability under equal transmission."""
    return min(1, 2 * sum(comb(a+b, k) for k in range(min(a,b)+1)) / 2**(a+b))


def cook():
    # Table 3. Count informative 480 transmissions and alternatives by trio row.
    yes = 1 + (1 + 2*4) + 10
    no = 1 + 5
    # Resolvable one-parent families only. Homozygotes add to both margins.
    transmitted = yes + 1 + 1 + 2
    alternative = no + 3
    homo480 = 1 + 15 + 2*8 + 16
    homo_other = 3
    a, b = alternative + homo_other, transmitted + homo480
    c, d = transmitted + homo_other, alternative + homo480
    chi = (a+b+c+d)*(a*d-b*c)**2 / ((a+b)*(c+d)*(a+c)*(b+d))
    return (a,b,c,d), chi, erfc(sqrt(chi/2)), exact(yes,no), exact(yes-2,no)


def kessler():
    # Table 5, ascending strata. Normalize printed percentages separately.
    cases = [0,35.1,59.8,5.1]
    controls = [58.8,35.1,5.8,0.2]
    auc = sum(c*(sum(controls[:i])+controls[i]/2) for i,c in enumerate(cases))
    auc /= sum(cases)*sum(controls)
    sensitivity = sum(cases[2:])/sum(cases)
    specificity = sum(controls[:2])/sum(controls)
    return auc, sensitivity, specificity, (sensitivity+specificity)/2


if __name__ == '__main__':
    print('Table 4 cells, chi-square, p, trio p, conservative bound', cook())
    print('Four-band AUC, sensitivity and specificity at 14, binary AUC', kessler())
