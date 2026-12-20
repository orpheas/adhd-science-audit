"""Recalculate selected published aggregate statistics for ranks 103 and 115."""
from math import erfc, sqrt
from pathlib import Path
import csv
import re


def sleep_checks():
    """Two-sided normal probabilities allowing half a printed unit of rounding."""
    with Path(__file__).with_name('older_checks.csv').open() as stream:
        for row in csv.reader(stream):
            if row[0] != '19625983' or row[2] != 'p:z':
                continue
            z, op, p = re.fullmatch(r'z = (\d+\.\d{2}), p ([<=])(\.\d{3})', row[3]).groups()
            low, high = (erfc((float(z) + shift) / sqrt(2)) for shift in (.005, -.005))
            target = float(p)
            compatible = low < target if op == '<' else low < target + .0005 and high >= target - .0005
            yield row[3], low, high, compatible


def snap_checks():
    """Study I counts from PMC4618695, using expected minus observed."""
    n, p = 847, .05
    for label, count, published in [('combined', 71, -4.53), ('inattention', 78, -5.86),
                                    ('hyperactivity/impulsivity', 64, -3.47)]:
        z = (n * p - count) / sqrt(n * p * (1 - p))
        yield label, count / n, published, z, erfc(abs(z) / sqrt(2))


if __name__ == '__main__':
    for statement, low, high, compatible in sleep_checks():
        print(statement, f'possible p range [{low:.6g}, {high:.6g}]', compatible)
    for label, fraction, published, z, p in snap_checks():
        print(label, f'{fraction:.1%}, published z={published}, calculated z={z:.3f}, p={p:.4g}')
