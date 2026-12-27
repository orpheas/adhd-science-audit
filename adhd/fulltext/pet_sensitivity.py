"""Sensitivity checks for Volkow et al. (2009), PMC2958516, Tables 1–2 and Fig 3."""
from math import sqrt
from scipy.stats import t

# Results order. Magnitudes only because the archived signs conflict.
# Label, |r|, PET mean and SD for controls, PET mean and SD for ADHD.
ROWS = [
    ("Accumbens D2/D3", .35, 2.85, .31, 2.68, .28),
    ("Midbrain D2/D3", .35, .28, .14, .18, .19),
    ("Caudate D2/D3", .32, 2.80, .49, 2.47, .61),
    ("Hypothalamus D2/D3", .31, .12, .13, .04, .12),
    ("Midbrain DAT", .37, .16, .10, .09, .11),
]
C, A = 38, 46  # SWAN completers
DF = C + A - 2


def pvalue(r):
    return 2 * t.sf(r * sqrt(DF / (1 - r*r)), DF)


def between_only(xc, sc, xa, sa):
    # Hypothetical SWAN subset with Table 2 PET moments, zero covariance
    # within each group and Table 1 attention means and SDs.
    w = C*A / (C+A)
    dx, dy = xa-xc, 1.6-(-1.5)
    xx = (C-1)*sc**2 + (A-1)*sa**2 + w*dx**2
    yy = (C-1)*1**2 + (A-1)*1**2 + w*dy**2
    return w*dx*dy / sqrt(xx*yy)


if __name__ == "__main__":
    for label, r, *moments in ROWS:
        low, high = pvalue(r+.005), pvalue(r-.005)
        assert high < .006
        status = "passes" if high < .05/16 else "fails" if low >= .05/16 else "uncertain"
        print(f"{label:20} {r:.2f} {low:.7f}–{high:.7f} {status:10} {between_only(*moments):.3f}")
