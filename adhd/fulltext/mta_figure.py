"""Cross-check MTA 1999 Table 4 against Fernández de la Cruz et al. Figure 2.

Run with python mta_figure.py. Coordinates refer to the 743 x 928 PMC JPEG.
"""
from itertools import product
from math import ceil
from mta_endpoints import DATA

# y at 2.5 and 0.5 followed by visually read 14-month marker centers
# in order combined, medication, behavioral, community. Markers overlap
# for the two medication arms in the upper panel.
PANELS = [(50, 435, (325, 322, 262, 238)),
          (521, 900, (847, 829, 763, 760))]


def score(top, bottom, point):
    return 2.5 - 2 * (point - top) / (bottom - top)


def compare(arm, tolerance=3):
    ina, _, n = DATA['Inattention parent'][arm]
    hyp, _, m = DATA['Hyperactivity parent'][arm]
    assert n == m
    printed = (ina + hyp) / 2
    centers = [score(a, b, points[arm]) for a, b, points in PANELS]
    bounds = [score(a+i, b+j, points[arm]+k)
              for a, b, points in PANELS
              for i, j, k in product((-tolerance, tolerance), repeat=3)]
    low, high = min(bounds), max(bounds)
    # Sensitivity only: suppose a subset was graphed and all omitted
    # respondents had the maximum score. Allow rounding of both means.
    omitted = max(0, ceil(n * (printed - .005 - high) / (3 - high)))
    return printed, *centers, low, high, omitted


if __name__ == '__main__':
    for i, arm in enumerate(('combined', 'medication', 'behavioral', 'community')):
        print(arm, *(round(x, 4) for x in compare(i)))
