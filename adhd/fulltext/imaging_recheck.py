"""Audit reported group sizes and test sensitivity. No participant-level inference."""
from resting import tomasi
from wang_figure import ROWS, reconstruct


def medication_counts():
    # Tomasi & Volkow P8, P13, P15 and F5 in PMC3479644.
    enrolled, excluded = 255, 8
    naive, treated, missing = 115, 67, 73
    unmed_fig, treated_fig = 119, 68
    assert naive + treated + missing == enrolled
    retained = sum(tomasi()[0])
    assert enrolled - excluded == retained
    known = naive + treated
    plotted = unmed_fig + treated_fig
    return (known-excluded, known), plotted, retained-plotted


def output():
    (low, high), plotted, implied = medication_counts()
    lines = [
        f'246 known status after exclusions if labels unchanged: {low} to {high}',
        f'246 Figure 5 known status: {plotted}',
        f'246 excess relative to possible totals: {plotted-high} to {plotted-low}',
        f'246 implied missing if retained cohort used: {implied}',
        '160 Bonferroni sensitivity for smallest local efficiency p (.016)',
    ]
    for m in (1, 2, 3, 4, 10):
        lines.append(f'{m} thresholds: {min(1,m*.016):.3f}')
    for tolerance in (1, 2):
        outside = []
        for row in ROWS:
            est, lo, hi = reconstruct(row, tolerance)
            if not lo-.005 <= abs(row[-1]) <= hi+.005:
                outside.append(row[0])
        lines.append(f'160 outside conservative {tolerance}px bounds: {outside}')
    return '\n'.join(lines)+'\n'


if __name__ == '__main__':
    print(output(), end='')
