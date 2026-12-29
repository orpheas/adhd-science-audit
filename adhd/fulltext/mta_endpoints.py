"""Recalculate unadjusted endpoint gaps from MTA Table 4, pp. 1080–81."""
from math import sqrt
from scipy.stats import t

# 14 months, mean/SD/n by combined, medication, behavioral, community
DATA = {
    'Inattention teacher': [(1.12,.75,134),(1.11,.77,120),(1.47,.81,119),(1.48,.82,128)],
    'Inattention parent': [(1.02,.66,133),(1.12,.70,121),(1.40,.68,129),(1.49,.67,130)],
    'Hyperactivity teacher': [(.75,.71,134),(.82,.69,120),(1.10,.77,119),(1.25,.84,128)],
    'Hyperactivity parent': [(1.85,.63,133),(.91,.65,121),(1.24,.72,129),(1.35,.72,130)],
}


def interval(left, right):
    x, s, n = left
    y, z, m = right
    a, b = s*s/n, z*z/m
    df = (a+b)**2 / (a*a/(n-1)+b*b/(m-1))
    half = t.ppf(.975, df)*sqrt(a+b)
    return x-y, x-y-half, x-y+half


if __name__ == '__main__':
    for label, arms in DATA.items():
        print(label, *(f'{d:+.2f} [{lo:+.2f}, {hi:+.2f}]'
                       for d, lo, hi in (interval(arms[i], arms[j])
                                         for i,j in [(0,1),(0,2),(0,3),(1,2),(1,3)])))
