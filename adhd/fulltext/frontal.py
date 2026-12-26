"""Sensitivity of published within-child contrasts to starting values and deletions."""
from hashlib import sha256
from math import sqrt
from pathlib import Path
import sys

import numpy as np
from PIL import Image
from scipy.stats import t
from caudate import load, write

# PMC figure, x origins, zero lines, scale, task columns (half-open), JPEG checksum
PANELS = {
    '3757725': ('go3757725gr2.jpg',(111,242),(234,323),.2/22.5,38,85,
                '929f989eb14fbec3ba235786bb52721974c85e1eb50111f429a822396c526310'),
    '4215398': ('go4215398gr3.jpg',(87,253),(377,500),.3/48,43,94,
                '10c237637e645eaf6d0047e0d225e9dc35628ac05a54e64e060435c1cb8a0458'),
    '4478959': ('4478959f3.jpg',(463,633),(491,622),.25/42,45,101,
                '8d69c05aadb2b9f9f021234c6fccebf71bf9eb766fd8b29dcf02b2428116cd8d'),
    '4478726': ('4478726f3.jpg',(290,402),(281,366),.3/32,28,64,
                '37455c838de3c9f66d9955065da8a978994392c2189c1793aee59836b7e2aa68')
}


def digitize(folder):
    for pmc,(file,xs,ys,scale,start,end,digest) in PANELS.items():
        path = folder/file
        assert sha256(path.read_bytes()).hexdigest() == digest
        pixels = np.array(Image.open(path),float)
        for period,y in zip(('pre','post'),ys):
            values = []
            for x in xs:
                r,g,b = pixels[y-24:y+24,x+start:x+end].transpose(2,0,1)
                values.append((24-(r-(g+b)/2).argmax(axis=0)).mean()*scale)
            a,b = values
            yield dict(pmc=pmc, period=period, placebo=round(a,6), drug=round(b,6),
                       gap=round(b-a,6))


def deletion_bound(n, stat, k):
    if not 0 <= k <= n-2:
        raise ValueError('Need at least two observations left')
    m = n-k
    lower = sqrt((m-1)/n*max(0,m*stat**2/(n-1)-k))
    return lower, 2*t.sf(lower,m-1)


def results():
    go = load('crossover_tests')
    for row in go + load('oddball_tests'):
        if row['outcome'] not in ('CH10','CH22') or row.get('contrast','drug-placebo change') != 'drug-placebo change':
            continue
        pmc = row['pmc']
        n = int(row.get('n',row.get('n_per_condition')))
        change = float(row.get('printed_change',row.get('mean')))
        if 'contrast' in row:
            post = {r['contrast']:float(r['mean']) for r in go
                    if r['pmc']==pmc and r['outcome']=='CH10'}
            placebo, drug = post['control minus post-placebo'], post['control minus post-drug']
        elif pmc=='4478959':
            placebo, drug = -.002,.047  # Table 3
        else:
            r = next(r for r in load('atomoxetine_gaps') if 'CH'+r['channel']==row['outcome'])
            placebo, drug = float(r['post_placebo']),float(r['post_drug'])
        stat = float(row['printed_t'])
        bounds = [deletion_bound(n,stat-.0005,k)[1] for k in range(1,n-1)]
        yield dict(pmc=pmc, channel=row['outcome'], n=n, t=stat, change=change,
                   pre_gap=round(drug-placebo-change,5),post_placebo=placebo,post_drug=drug,
                   post_gap=round(drug-placebo,5),one_removed_p_upper=round(bounds[0],6),
                   guaranteed_removals=next(i for i,p in enumerate(bounds) if p>=.05))


if __name__ == '__main__':
    write('frontal_checks.csv',results())
    write('frontal_traces.csv',digitize(Path(sys.argv[1])))
