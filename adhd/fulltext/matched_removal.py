"""Sensitivity to removing the same number of unrelated second runs by class."""
import csv
import numpy as np
from imaging_folds import Document, records, URL, get, BytesIO
from leakage_control import inputs
from voxel_screen import keys,sample,ThreadPoolExecutor

def matched(table,people,runs,folds,x,y,draws=1000):
    rng=np.random.default_rng(2026)
    corr=np.corrcoef(x)
    results=np.zeros(draws,dtype=int)
    total=0
    removed=0
    for fold in range(5):
        test=np.flatnonzero((folds==fold)&(runs=='1'))
        total+=len(test)
        train=folds!=fold
        repeat=train&np.isin(people,people[test])
        assert (runs[repeat]=='2').all()
        removed+=int(repeat.sum())
        keep=np.tile(train,(draws,1))
        for label in np.unique(y):
            n=int((repeat&(y==label)).sum())
            pool=np.flatnonzero(train&~repeat&(runs=='2')&(y==label))
            assert n<=len(pool)
            chosen=rng.random((draws,len(pool))).argsort(axis=1)[:,:n]
            keep[np.arange(draws)[:,None],pool[chosen]]=False
            assert np.all(keep[:,y==label].sum(axis=1)==(train&~repeat&(y==label)).sum())
        assert np.all(keep[:,repeat])
        for i in test:
            nearest=np.where(keep,corr[i],-np.inf).argmax(axis=1)
            results+=y[nearest]==y[i]
    pct=100*results/total
    return dict(table=table,tests=total,removed=removed,draws=draws,
                mean=round(pct.mean(),3),minimum=round(pct.min(),3),maximum=round(pct.max(),3))

def run(data,files,results):
    labels={}
    for row in records(Document(BytesIO(data)).tables[0],1):
        for p,_,dx,_ in zip(*[iter(row)]*4):
            if p:labels[int(p)]=int(dx)
    rows=[]
    for table,people,runs,folds,x in inputs(data,files,results):
        y=np.array([labels[p] for p in people])
        if table in ('S2','S3'):y=(y!=0).astype(int)
        rows.append(matched(table,people,runs,folds,x,y))
    with open('matched_removal.csv','w') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

if __name__=='__main__':
    data=get(URL)
    files=list(keys('NYU'))
    with ThreadPoolExecutor(4) as pool:
        run(data,files,list(pool.map(sample,files)))
