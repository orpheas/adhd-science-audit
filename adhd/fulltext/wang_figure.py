"""Reconstruct Table II test statistics from Wang et al. Figure 4 (307 × 262)."""
from math import sqrt

# Region, x, red cap y pair (ADHD), black cap y pair (control), Table II t.
# Origin at upper left. Cap centers rounded to half a pixel on the source JPEG.
ROWS = [
    ('IFGtriang.L', 51, 77, 96, 123.5, 145, -3.26),
    ('IFGtriang.R', 72, 64.5, 89, 112, 142.5, -2.57),
    ('PAL.L', 93, 121, 141, 154, 182.5, -2.16),
    ('ORBmed.R', 136, 161, 190, 87.5, 118.5, 3.41),
    ('REC.L', 157, 175.5, 206.5, 129, 155.5, 2.38),
    ('CAL.L', 179, 123, 159, 73, 106, 2.10),
    ('LING.L', 200, 120, 149, 68.5, 102.5, 2.18),
    ('MTG.L', 221, 78, 105, 41, 61, 2.37),
    ('MTG.R', 242, 90, 119.5, 46, 74.5, 2.16),
    ('TPOmid.L', 264, 180, 205, 127.5, 157.5, 2.22),
    ('ITG.R', 285, 94, 131, 48, 74.5, 2.24),
]


def reconstruct(row, tolerance=1):
    _, _, a, b, c, d, _ = row
    gap = (a+b-c-d)/2  # Image y increases downward.
    red, black = (b-a)/2, (d-c)/2
    def se(x, y):
        return sqrt(((18*19*x*x+19*20*y*y)/37)*(1/19+1/20))
    # Conservative outer bounds. Midpoint and half-height errors are dependent.
    lo = max(0, abs(gap)-2*tolerance) / se(red+tolerance, black+tolerance)
    hi = (abs(gap)+2*tolerance) / se(red-tolerance, black-tolerance)
    return gap/se(red, black), lo, hi


def report():
    lines = ['region,printed_t,plot_t,abs_lower,abs_upper,inside_outer_bounds']
    for row in ROWS:
        estimate, lo, hi = reconstruct(row)
        lines.append(f'{row[0]},{row[-1]:.2f},{estimate:.2f},{lo:.2f},{hi:.2f},{lo<=abs(row[-1])<=hi}')
    return '\n'.join(lines)+'\n'


if __name__ == '__main__':
    print(report(), end='')
