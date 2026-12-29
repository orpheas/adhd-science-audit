"""Kessler 2005 and Froehlich 2007. Aggregate checks plus CDC public records."""
from pathlib import Path
import sys
import hashlib


def prediction(prevalence, sensitivity, false_positive):
    return prevalence*sensitivity/(prevalence*sensitivity+(1-prevalence)*false_positive)


def asrs():
    # Tables 3 and 4, high stratum. Values are proportions.
    for s,f in [(.563,.017),(.687,.005)]:
        print('AUC', (1+s-f)/2, 'PPV %',
              [round(100*prediction(p,s,f),1) for p in (.01,.03,.06,.09,.12)])
    # Invert the reported diagnostic odds ratio as a rounding check.
    f = .687/(414.1*(1-.687)+.687)
    print('implied false positive rate',f)
    print('PPV %', [round(100*prediction(p,.687,f),1) for p in (.01,.03,.06,.09,.12)])
    print('PPV at 1%, rounding bounds',
          prediction(.01,.6865,.0055), prediction(.01,.6875,.0045))


def combine(weights, prevalences, outcomes):
    cases = [a*b for a,b in zip(weights, prevalences, strict=True)]
    return [sum(cases)] + [sum(a*b for a,b in zip(cases,row,strict=True))/sum(cases)
                           for row in outcomes]


def tables():
    for values in [
        ([.51,.49],[.118,.054],[(.546,.330),(.440,.268),(.356,.237)]),
        ([.475,.525],[.100,.075],[(.326,.671),(.257,.550),(.244,.414)])]:
        print('weighted %', [round(100*x,3) for x in combine(*values)])
    print('observed %', [round(100*n/d,2) for n,d in
          [(3082,3907),(222,3082),(94,222),(79,222),(65,222)]])
    print('sample extremes %', 100*222/3907, 100*(222+3907-3082)/3907)


def public_data(root):
    import pandas as pd
    counts=[]
    for year, cycle in [(2001,'B'), (2003,'C')]:
        frames=[]
        for prefix in ('DEMO','MCQ'):
            f = root/f'{prefix}_{cycle}.xpt'
            print(f'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{f.name}',
                  hashlib.sha256(f.read_bytes()).hexdigest())
            frames.append(pd.read_sas(f))
        demo,mcq = frames
        people = demo[demo.RIDAGEYR.between(8,15)].merge(
            mcq[['SEQN','MCQ060']], how='left', validate='one_to_one')
        counts.append(people)
        print(year,len(people))
    data = pd.concat(counts,ignore_index=True)
    print('sample',len(data),'examined',sum(data.RIDSTATR==2))
    print('ever told',data.MCQ060.value_counts(dropna=False).to_dict())


if __name__ == '__main__':
    asrs()
    tables()
    if len(sys.argv)>1:
        public_data(Path(sys.argv[1]))
