"""Recompute descriptive checks using the local extract and published values."""
import csv
from pathlib import Path
from statistics import NormalDist

HERE = Path(__file__).parent
# PMID 37576338, Figure 3, in display order. Weights are percentages.
EXERCISE = [(-.31, 11.13), (-.81, 7.50), (-2.19, 6.97), (0, 11.17),
            (-.51, 10.83), (-1.48, 9.39), (.25, 7.22), (.15, 13.03),
            (-.06, 14.15), (-.52, 8.62)]


def weighted(pairs):
    return sum(x*w for x,w in pairs)/sum(w for _,w in pairs)


def check():
    with (HERE/'papers.csv').open() as stream:
        papers = {r['pmid']:r for r in csv.DictReader(stream)}
    with (HERE/'intervals.csv').open() as stream:
        intervals = list(csv.DictReader(stream))
    flags = []
    for r in intervals:
        if not float(r['low']) <= float(r['estimate']) <= float(r['high']):
            flags.append(r['pmid'])
    print('Records, abstracts, papers with matches, intervals, flags')
    print(len(papers),sum(int(p['abstract']) for p in papers.values()),
          len({r['pmid'] for r in intervals}),len(intervals),len(flags))
    print('Flagged PMIDs', *flags)
    print('Exercise SMD from Figure 3 weights',round(weighted(EXERCISE),4))
    print('Polygenic score variance percentages',*[round(100*r*r,1) for r in (.190,.201)])
    for name, effect, lo, hi in [('waiting list',.76,.21,1.31),('active control',.43,.14,.71)]:
        normal = NormalDist()
        se = (hi-lo)/(2*normal.inv_cdf(.975))
        print('CBT',name,'approximate two-sided p',round(2*normal.cdf(-abs(effect/se)),4))


if __name__ == '__main__':
    check()
