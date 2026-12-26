"""Nagashima oddball trial, PMC4478726. Aggregate checks only."""
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
from PIL import Image
from scipy.stats import t
from caudate import write

N = 15
# Table 4 pre average, post-placebo, post-ATX, corresponding post SDs, Table 6 change
DATA = {10: (.005, -.012, .074, .079, .080, .127),
        22: (.009, .048, .050, .113, .077, .048)}


def decompose(ch):
    avg, placebo, drug, sp, sd, delta = DATA[ch]
    post = drug-placebo
    pre = post-delta
    # Lower limit of paired SD over all correlations and half-unit rounding.
    floor = max(0, round(abs(sp-sd)-.001, 6))
    bound = (abs(post)+.001)*np.sqrt(N)/floor if floor else None
    return dict(channel=ch, pre_placebo=round(avg-pre/2,5), pre_drug=round(avg+pre/2,5),
                post_placebo=placebo, post_drug=drug, pre_gap=round(pre,5),
                post_gap=round(post,5), change_gap=delta, post_sd_floor=floor,
                post_abs_t_ceiling=round(bound,6) if bound else '',
                post_p_floor=round(2*t.sf(bound,N-1),6) if bound else '')


def screen():
    for source, ch, mean, sd, d in [('Results controls',10,.065,.056,1.172),
                                    ('Results controls',22,.067,.062,1.081),
                                    ('Appendix controls',10,.074,.080,.915),
                                    ('Appendix controls',22,.050,.077,.658)]:
        stat = d*np.sqrt(N)
        p = 2*t.sf(stat,N-1)
        yield dict(source=source, channel=ch, mean=mean, sd=sd, d=d,
                   t=round(stat,4), raw=round(p,7), two=round(min(1,2*p),6),
                   full=round(min(1,44*p),6),
                   full_from_mean_sd=round(min(1,88*t.sf(mean*np.sqrt(N)/sd,N-1)),6))


def traces(path):
    assert sha256(path.read_bytes()).hexdigest() == '37455c838de3c9f66d9955065da8a978994392c2189c1793aee59836b7e2aa68'
    image = np.array(Image.open(path),float)
    for ch, xs in [(10,[397,290,402,290,402]),(22,[246,54,162,54,162])]:
        estimates = decompose(ch)
        estimates['control'] = .065 if ch==10 else .067
        for cond,x,y in zip(['control','pre_placebo','pre_drug','post_placebo','post_drug'],
                            xs,[113,281,281,366,366],strict=True):
            r,g,b = image[y-24:y+24,x:x+85].transpose(2,0,1)
            line = (24-(r-(g+b)/2).argmax(axis=0))*(.30/32)
            yield dict(channel=ch, condition=cond, x=x, zero_y=y, table=estimates[cond],
                       axis_reading=round(line[28:64].mean(),5),
                       recentered=round(line[28:64].mean()-line[4:21].mean(),5))


if __name__ == '__main__':
    write('atomoxetine_gaps.csv',map(decompose, DATA))
    write('atomoxetine_screen.csv',screen())
    write('atomoxetine_traces.csv',traces(Path(sys.argv[1])))
