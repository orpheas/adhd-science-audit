"""Visser et al. Table 2. Run with a directory of original CDC survey ZIPs."""
from hashlib import sha256
from pathlib import Path
import sys
import csv
import numpy as np
import pandas as pd
from nsch2011 import SHA

FILES={
    2003:('nschpuf3.zip','b18ba53a8be61aa1fc2b4e85962314944f2f1e85c61a001e57c2abe1f7443d6c'),
    2007:('nsch_2007_puf.zip','f2bdff8644199a87e80409b52dc9a5ca510acc259f6867b1dd88eda73b4c57da'),
    2011:('nsch_2011_2012_puf.zip',SHA),
}


def read(root,year):
    name,digest=FILES[year]
    source=root/name
    if sha256(source.read_bytes()).hexdigest()!=digest:
        raise ValueError(f'Check version of {source}')
    d=pd.read_sas(source,format='sas7bdat',compression='zip')
    if year==2003:
        d=d.rename(columns={'WEIGHT_I':'NSCHWT','S1Q01':'SEX','S2Q21':'K2Q31A'})
    keys=['STATE','AGEYR_CHILD','SEX','NSCHWT','K2Q31A','RACER']
    keys+=['EDUCATIONR'] if year==2003 else ['EDUC_MOMR','EDUC_DADR','EDUC_RESR']
    if year!=2003:
        keys+=['K2Q31B','K2Q31D']
    if year==2011:
        keys+=['SAMPLE']
    d=d[keys].copy()
    if year!=2011:
        d['SAMPLE']=1
    return d


def domains(d,year):
    base=d.AGEYR_CHILD.between(4,17)&d.SEX.isin([1,2])&d.K2Q31A.isin([0,1])
    ever=base&d.K2Q31A.eq(1)
    yield 'ever',base,ever
    if year!=2003:
        current=ever&d.K2Q31B.eq(1)
        yield 'current',base&(~ever|d.K2Q31B.isin([0,1])),current
        yield 'medication',base&(~current|d.K2Q31D.isin([0,1])),current&d.K2Q31D.eq(1)


def estimate(d,domain,event):
    w=d.NSCHWT*domain
    p=w[event].sum()/w.sum()
    linear=w*(event.astype(float)-p)/w.sum()
    strata=linear.groupby([d.STATE,d.SAMPLE])
    assert strata.size().min()>1
    return p,np.sqrt((strata.var()*strata.size()).sum())


def cells(d,mask):
    return d.loc[mask].groupby(['STATE','SEX','age_group']).NSCHWT.sum()


def ratios(data):
    for year in FILES:
        d=data[year]
        age=d.AGEYR_CHILD
        d['age_group']=np.where(age<=10,0,np.where(age<=14,1,2))
    reference=data[2007]
    targets={k:cells(reference,b) for k,b,_ in domains(reference,2007)}
    for year,d in data.items():
        age=d.AGEYR_CHILD
        groups={'all':age>=4,'boys':d.SEX==1,'girls':d.SEX==2,
                '4-10':age<=10,'11-14':age.between(11,14),'15-17':age>=15}
        if year==2011:
            groups.update(landline=d.SAMPLE==1,cell=d.SAMPLE==2)
        for k,b,y in domains(d,year):
            for name,group in groups.items():
                mask=b&group
                p,se=estimate(d,mask,y)
                std=None
                if name in ('all','landline'):
                    target=targets[k]
                    totals=cells(d,mask).reindex(target.index)
                    assert len(target)==306 and (totals>0).all()
                    rates=cells(d,mask&y).reindex(target.index,fill_value=0)/totals
                    std=np.average(rates,weights=target)
                yield dict(year=year,group=name,outcome=k,n=int(mask.sum()),events=int((mask&y).sum()),
                           percent=100*p,se=100*se,standardized=None if std is None else 100*std)


def contrasts(rows):
    by={(r['year'],r['group'],r['outcome']):r for r in rows}
    for r in rows:
        if r['year']!=2011 or r['group']=='cell':
            continue
        for year in ([2003,2007] if r['outcome']=='ever' else [2007]):
            baseline=by[year,'all' if r['group']=='landline' else r['group'],r['outcome']]
            ratio=r['percent']/baseline['percent']
            margin=1.96*np.hypot(r['se']/r['percent'],baseline['se']/baseline['percent'])
            yield dict(group=r['group'],outcome=r['outcome'],base=year,ratio=ratio,
                       lower=ratio*np.exp(-margin),upper=ratio*np.exp(margin))



def age_interactions(data):
    """Nine annual age-specific estimates and their design covariance."""
    from scipy.linalg import block_diag
    from scipy.stats import f
    from scipy.special import logit
    groups=['4-10','11-14','15-17','highest education HS','combined other race']
    counts=np.zeros(len(groups),dtype=int)
    strata=0
    values=[]
    blocks=[]
    for year,d in data.items():
        _,base,y=next(domains(d,year))
        scores=[]
        education=d.filter(regex='^EDUC').where(lambda a:a.isin([1,2,3])).max(axis=1)
        masks=[d.AGEYR_CHILD.between(lo,hi) for lo,hi in [(4,10),(11,14),(15,17)]]
        masks.extend([education==2,d.RACER.isin([3,4])])
        for i,mask in enumerate(masks):
            counts[i]+=int((base&mask).sum())
            w=d.NSCHWT*base*mask
            p=w[y].sum()/w.sum()
            values.append(p)
            scores.append(w*(y.astype(float)-p)/w.sum())
        matrix=pd.concat(scores,axis=1)
        cov=np.zeros((len(groups),len(groups)))
        for _,group in matrix.groupby([d.STATE,d.SAMPLE]):
            strata+=1
            cov+=len(group)*np.cov(group.to_numpy().T)
        blocks.append(cov)
    p=np.asarray(values)
    cov=block_diag(*blocks)
    # Differences between successive years crossed with adjacent age bands.
    gap=np.array([[-1,1,0],[0,-1,1]])
    interaction=np.kron(gap,np.pad(gap,((0,0),(0,2))))
    joint_df=counts[:3].sum()-strata
    assert joint_df==228198
    for scale,mean,gradient in [('proportion',p,np.ones_like(p)),('log',np.log(p),1/p),
                                ('logit',logit(p),1/(p*(1-p)))]:
        var=cov*np.outer(gradient,gradient)
        diff=interaction@mean
        stat=diff@np.linalg.solve(interaction@var@interaction.T,diff)/4
        yield dict(scale=scale,contrast='age by year',df=joint_df,F=stat,p=f.sf(stat,4,joint_df))
        for i,name in enumerate(groups):
            weights=np.kron([1,-2,1],np.eye(len(groups))[i])
            stat=(weights@mean)**2/(weights@var@weights)
            df=counts[i]-strata
            yield dict(scale=scale,contrast=name,df=df,F=stat,p=f.sf(stat,1,df))


if __name__=='__main__':
    data={year:read(Path(sys.argv[1]),year) for year in FILES}
    rows=list(ratios(data))
    for filename,results in [('nsch_age.csv',list(age_interactions(data))),('nsch_rates.csv',rows),('nsch_ratios.csv',list(contrasts(rows)))]:
        with open(filename,'w') as stream:
            out=csv.DictWriter(stream,fieldnames=results[0],lineterminator='\n')
            out.writeheader()
            for row in results:
                out.writerow({k:round(v,7) if isinstance(v,float) else v for k,v in row.items()})
