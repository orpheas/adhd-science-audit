"""Sensitivity of rounded F comparisons to common group sizes and variance model."""
import numpy as np
from report import read
from spect_regions import bounds, statistic

def compatible(r,n,m,welch):
    a,s,b,t=[bounds(x.strip()) for key in ('control','adhd') for x in r[key].split('±')]
    small=max(a[0]-b[1],b[0]-a[1],0)
    large=max(a[1]-b[0],b[1]-a[0])
    def test(d,u,v):
        return d*d/(u*u/n+v*v/m) if welch else statistic(d,u,0,v,n,m)
    lo,hi=bounds(r['F'])
    return (test(small,s[1],t[1])<=hi)&(test(large,s[0],t[0])>=lo)

if __name__=='__main__':
    rows=read('spect_regions')
    n,m=np.ogrid[2:130,2:1007]
    for welch in [False,True]:
        scores=sum(compatible(r,n,m,welch).astype(int) for r in rows)
        best=np.argwhere(scores==scores.max())+2
        print('Welch' if welch else 'Pooled',scores.shape,scores[-1,-1],scores.max(),len(best),best[0],best[-1])
        print('with full ADHD count',scores[:,-1].max(),np.argmax(scores[:,-1])+2)
        print('with full controls',scores[-1,:].max(),np.argmax(scores[-1,:])+2)
