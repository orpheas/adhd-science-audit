"""Recalculate selected NICE NG87 review C forest plots from printed inputs."""
from math import sqrt, log, exp
from statistics import NormalDist

Z = NormalDist().inv_cdf(.975)

# (mean, SD, n) in active and control arms. Order follows the PDF.
MPH = [  # Figure 186, p570
    (-19.5, 15.42, 143, -12.5, 15.97, 140),  # Takahashi
    (-17.1, 12.44, 174, -11.7, 13.3, 175),  # Goodman
    (-11.94, 10.39, 304, -7.6, 10.4, 96),  # Medori
    (-14.12, 10.72, 182, -10.4, 11, 97),  # Casas
    (-10.6, 11.43, 110, -6.8, 11.42, 116),  # Adler
    (20.4, 11.07, 15, 38.1, 6.03, 15),  # Ginsberg
    (21.4, 14.1, 47, 31.3, 14.8, 47),  # Reimherr
]
LDX = [  # Figure 208, p574
    (-17.62, 11.44, 358, -8.2, 11.26, 62),  # Adler
    (-21.4, 12, 79, -10.3, 12.34, 75),  # Adler
    (-18.4, 12.6, 31, -5.4, 9.9, 30),  # Biederman
]
COGHILL = (-24.3, 10.73, 113, -5.7, 7.13, 111)  # Figure 52
DOSES = [(-16.2, 119), (-17.4, 117), (-18.6, 122)]  # p255


def effect(row, standardized=False):
    a, sa, n, b, sb, m = row
    if not standardized:
        return a-b, sa**2/n + sb**2/m
    df = n+m-2
    sd = sqrt(((n-1)*sa**2 + (m-1)*sb**2)/df)
    g = (a-b)/sd * (1-3/(4*df-1))
    return g, 1/n + 1/m + g*g/(2*(n+m-3.94))


def pool(pairs):
    weight = sum(1/v for _, v in pairs)
    mean = sum(x/v for x, v in pairs)/weight
    q = sum((x-mean)**2/v for x, v in pairs)
    delta = Z/sqrt(weight)
    return mean, mean-delta, mean+delta, q


def discontinuation():
    # NICE Fig 56, Childress and Coghill. RevMan M-H heterogeneity
    # uses the M-H estimate as the centre for the log-risk-ratio Q.
    rows = [(20, 218, 1, 72), (5, 113, 4, 111)]
    mh = sum(a*m/(n+m) for a,n,b,m in rows)/sum(b*n/(n+m) for a,n,b,m in rows)
    pairs = [(log((a/n)/(b/m)), 1/a-1/n+1/b-1/m) for a,n,b,m in rows]
    q = sum((x-log(mh))**2/v for x,v in pairs)
    w = sum(1/v for _,v in pairs)
    tau2 = max(0, (q-1)/(w-sum(1/v**2 for _,v in pairs)/w))
    result = pool([(x,v+tau2) for x,v in pairs])
    return (*map(exp, result[:3]), q, tau2)


def main():
    adjusted = sum(x*n for x,n in DOSES)/sum(n for _,n in DOSES)
    print(f"Adler weighted mean {adjusted:.5f}")
    print("Estimate, CI low, CI high, Q (plus tau squared for Fig 56)")
    for name, rows, smd in [
        ("Fig 52", [COGHILL], False),
        ("Fig 186 changes", MPH[:5], True),
        ("Fig 186 endpoints", MPH[5:], True),
        ("Fig 208", LDX, False),
        ("Fig 208 mean sensitivity", [(adjusted, *LDX[0][1:]), *LDX[1:]], False),
    ]:
        print(name, *(f"{v:.5f}" for v in pool([effect(r, smd) for r in rows])))
    print("Fig 56", *(f"{v:.5f}" for v in discontinuation()))


if __name__ == "__main__":
    main()
