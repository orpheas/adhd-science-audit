"""Klingberg et al. (2005) Figure 1 and Tables 1–3. Aggregate sensitivity only."""
from math import sqrt
from scipy.stats import fisher_exact, t

# Table 2, treatment and comparison respectively. Entries are n, mean and SD.
SPAN = [
    ((20, 4.40, .95), (24, 4.13, .75)),
    ((20, 5.22, 1.01), (24, 4.28, .81)),
    ((18, 5.31, 1.05), (24, 4.35, .86)),
]
# Table 3, one-sided p in the direction of improvement for both visits.
# Motor and teacher outcomes omitted here because tail conventions are unclear.
P = {'span': (.001, .002), 'digit': (.01, .03), 'Raven': (.01, .12),
     'accuracy': (.004, .44), 'time': (.025, .07),
     'parent inattention': (.002, .04), 'parent hyperactivity': (.03, .03)}


def welch(a, b):
    n, m, sd = a
    k, y, sy = b
    u, v = sd**2/n, sy**2/k
    df = (u+v)**2/(u**2/(n-1)+v**2/(k-1))
    width = t.ppf(.975, df)*sqrt(u+v)
    return m-y, m-y-width, m-y+width, 2*t.sf(abs(m-y)/sqrt(u+v), df)


def tipping(a, b):
    # Mean in excluded treatment children that makes all randomized means tie,
    # assigning excluded comparison children their arm's observed endpoint mean.
    n, m, _ = a
    return (27*b[1] - n*m)/(27-n)


def holm(p):
    adjusted = {}
    last = 0
    for i, key in enumerate(sorted(p, key=p.get)):
        last = min(1., max(last, (len(p)-i)*p[key]))
        adjusted[key] = last
    return adjusted


def results():
    for a, b in SPAN[1:]:
        print('retained', a[0], b[0], 'Fisher',
              round(fisher_exact([[a[0], 27-a[0]], [b[0], 26-b[0]]])[1], 5))
        print('difference, CI, p, tipping mean',
              *(round(v, 5) for v in (*welch(a,b), tipping(a,b))))
    for group in [('span',), ('digit','Raven','accuracy','time'),
                  ('parent inattention','parent hyperactivity')]:
        print(holm({(name, visit+2): round(2*p, 4)
                    for name in group for visit,p in enumerate(P[name])}))


if __name__ == '__main__':
    results()
