"""Aggregate checks for historical citation ranks 20, 32 and 76."""
import csv
from pathlib import Path
import numpy as np
from scipy.special import logit
from scipy.stats import t
from scipy.optimize import minimize_scalar

# Simon et al., Tables 1 and 3. Last column is read from Figure 1.
DATA = [
    ('Murphy',720,35,60,4.7,4.57),
    ('Heiligenstein',448,20.6,56,4,3.78),
    ('DuPaul Italy',197,21.6,14,1.01,.51),
    ('DuPaul NZ',213,19.4,17,2.81,2.33),
    ('DuPaul USA',799,21.3,51,3.39,3.36),
    ('Kooij',1815,44.9,45,1,.99),
    ('Faraone',966,35.9,48,2.9,2.91),
    ('Almeida',149,28.5,32.9,5.37,None),
]


def interaction(source, omit=()):
    n,age,male,rate=np.array([(r[1],r[2],r[3],r[source]) for r in DATA
                              if r[source] is not None and r[0] not in omit]).T
    p=rate/100
    y=logit(p)
    var=1/(n*p*(1-p))
    x=np.column_stack([np.ones(len(n)),age-30,male-50,(age-30)*(male-50)])
    def fit(tau2):
        v=var+tau2
        w=1/v
        cov=np.linalg.inv((x.T*w)@x)
        beta=cov@(x.T@(w*y))
        dev=np.sum(np.log(v)+w*(y-x@beta)**2)
        return dev,beta,cov
    result=minimize_scalar(lambda z:fit(z)[0],bounds=(0,5),method='bounded')
    tau2=0 if fit(0)[0]<=result.fun else result.x
    _,beta,cov=fit(tau2)
    statistic=beta[3]/np.sqrt(cov[3,3])
    return len(n),tau2,beta[3],statistic,2*t.sf(abs(statistic),len(n)-4)


def surveys():
    with Path(__file__).with_name('wmh_overlap.csv').open() as f:
        rows=list(csv.reader(f))[1:]
    for name,n,old,*values in rows:
        a,b,c,d,adult=map(float,values)
        def combine(delta):
            return ((a+delta)*(c+delta)+(b+delta)*(d+delta))/100
        assert combine(-.05)<=adult+.05 and combine(.05)>=adult-.05, name
    return rows[:-1],rows[-1]


if __name__=='__main__':
    for source, omit in [(4,()),(4,('Almeida',)),(5,())]:
        print(source,omit,interaction(source,omit))
    print('Italian alternative components',8.82+23.42+98.68)
    rows,total=surveys()
    shared=[r for r in rows if r[2]]
    print('Shared n',sum(int(r[1]) for r in shared))
    print('Changed',[(r[0],r[2],r[-1]) for r in shared if r[2]!=r[-1]])
    a,b,c,d,adult=map(float,total[3:])
    print('Contributions',a*c/100,b*d/100,'subthreshold share',b*d/(a*c+b*d))
