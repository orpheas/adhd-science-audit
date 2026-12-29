"""Reproduce selected Danielson et al. estimates with two Census NSCH releases.
Usage: python nsch2016.py DIRECTORY_WITH_BOTH_ZIP_FILES > nsch2016.csv
"""
import csv
from hashlib import sha256
from pathlib import Path
import sys
import zipfile

import numpy as np
import pandas as pd

BASE = 'https://www2.census.gov/programs-surveys/nsch/datasets/2016/'
FILES = {
    'original': ('nsch_2016_topical.zip','dbf80bc9e5d367fe4ca1c74ea01c90838d97abecb620535455d6de7afa826036'),
    'revised': ('nsch_2016_topical_Stata.zip','76d8546fc10698225d363b4b48b2242ea74b33fdcceb5f6a1918504a6028ce71'),
}
COLS = 'HHID FIPSST STRATUM FWC SC_AGE_YEARS SC_SEX SC_RACER SC_HISPANIC_R HHLANGUAGE K2Q31A K2Q31B K2Q31D ADDTREAT'.split()


def read(root,release):
    name,digest=FILES[release]
    path=root/name
    if sha256(path.read_bytes()).hexdigest()!=digest:
        raise ValueError(f'Unexpected file version for {BASE}{name}')
    with zipfile.ZipFile(path) as archive:
        if release=='original':
            with archive.open('nsch_2016_topical.sas7bdat') as f:
                data=pd.read_sas(f,format='sas7bdat',encoding='latin1')
        else:
            with archive.open('nsch_2016e_topical.dta') as f:
                data=pd.read_stata(f,convert_categoricals=False)
    data.columns=data.columns.str.upper()
    d=data[COLS].astype(float).set_index('HHID').sort_index()
    assert len(d)==50212 and d.index.is_unique and (d.FWC>0).all()
    return d


def analyze(d):
    w=d.FWC
    age=d.SC_AGE_YEARS
    base=age.between(2,17)&d.K2Q31A.isin([1,2])
    ever=base&d.K2Q31A.eq(1)
    current=ever&d.K2Q31B.eq(1)
    med=current&d.K2Q31D.isin([1,2])
    beh=current&d.ADDTREAT.isin([1,2])
    both=med&beh
    taking=d.K2Q31D.eq(1)
    treated=d.ADDTREAT.eq(1)
    strata=[d.FIPSST,d.STRATUM]

    def mean(domain,y):
        weight=w*domain
        p=(weight*y).sum()/weight.sum()
        return p,weight*(y.astype(float)-p)/weight.sum()

    def se(influence):
        # One selected child per household. Keep zero rows outside domains.
        groups=influence.groupby(strata)
        assert groups.size().min()>1
        return np.sqrt((groups.var()*groups.size()).sum())

    outcomes=[('ever',base,ever),('current',base,current),
              ('medication',med,taking),('behavior',beh,treated)]
    for name,domain,y in outcomes+[
        ('current among ever',ever,current),
        ('medication all ages 2-17',age.between(2,17),current&taking),
        ('medication analytic sample',base,current&taking),
        ('current complete cases',base&(~ever|d.K2Q31B.notna()),current),
        ('both',both,taking&treated),('medication alone',both,taking&~treated),
        ('behavior alone',both,~taking&treated),('neither',both,~taking&~treated)]:
        p,_=mean(domain,y)
        yield 'percent',name,domain.sum(),(domain&y).sum(),p*100,None,None

    for name,i,j in [('boys vs girls',d.SC_SEX==1,d.SC_SEX==2),
                     ('2-5 vs 6-11',age<6,age.between(6,11)),
                     ('12-17 vs 6-11',age>=12,age.between(6,11)),
                     ('Black vs White',d.SC_RACER==2,d.SC_RACER==1),
                     ('Other vs White',d.SC_RACER==3,d.SC_RACER==1),
                     ('Hispanic vs non-Hispanic',d.SC_HISPANIC_R==1,d.SC_HISPANIC_R==2),
                     ('Spanish vs English',d.HHLANGUAGE==2,d.HHLANGUAGE==1),
                     ('other language vs English',d.HHLANGUAGE==3,d.HHLANGUAGE==1)]:
        for outcome,domain,y in outcomes:
            p,u=mean(domain&i,y)
            q,v=mean(domain&j,y)
            margin=1.96*se(u/p-v/q)
            yield ('ratio',name+' '+outcome,(domain&i).sum(),(domain&j).sum(),
                   p/q,p/q*np.exp(-margin),p/q*np.exp(margin))

    # Signed within-child contrast of the two largest Table 3 categories.
    for name,mask,x,y in [
            ('2-5 behavior alone minus neither',age<6,~taking&treated,~taking&~treated),
            ('6-11 both minus medication alone',age.between(6,11),taking&treated,taking&~treated),
            ('12-17 medication alone minus both',age>=12,taking&~treated,taking&treated)]:
        domain=both&mask
        delta,inf=mean(domain,x.astype(float)-y.astype(float))
        margin=1.96*se(inf)
        yield 'points',name,domain.sum(),None,100*delta,100*(delta-margin),100*(delta+margin)


if __name__=='__main__':
    root=Path(sys.argv[1])
    old,new=(read(root,k) for k in FILES)
    assert old.index.equals(new.index)
    changed={k:int((old[k].fillna(-1)!=new[k].fillna(-1)).sum()) for k in old}
    assert {k:v for k,v in changed.items() if v}=={'FWC':50212,'SC_RACER':1340,'SC_HISPANIC_R':9}
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['release','unit','measure','domain_n','events_or_reference_n','estimate','lower95','upper95'])
    for release,data in zip(FILES,(old,new)):
        for row in analyze(data):
            out.writerow([release,*row[:4],*['' if x is None else f'{x:.6f}' for x in row[4:]]])
