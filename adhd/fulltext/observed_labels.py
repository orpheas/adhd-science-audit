"""Aggregate NYU label sensitivity. Diagnostic labels never enter similarity calculations."""
import csv
from collections import Counter
import numpy as np
from leakage_control import inputs
from imaging_folds import Document, records, URL, get, BytesIO
from voxel_screen import keys, sample, ThreadPoolExecutor

def evaluate(table,people,runs,folds,x,y,grid):
    corr=np.corrcoef(x)
    assert np.isfinite(corr).all()
    results=[]
    for fold in range(5):
        test=np.flatnonzero((folds==fold)&(runs=='1'))
        other=folds!=fold
        separate=other&~np.isin(people,people[test])
        first=other&(runs=='1')
        def nearest(mask):
            train=np.flatnonzero(mask)
            return train[corr[np.ix_(test,train)].argmax(axis=1)]
        original=nearest(other)
        grouped=nearest(separate)
        one=nearest(first)
        assert not np.isin(people[test],people[grouped]).any()
        assert not np.isin(people[test],people[one]).any()
        # Counterfactual for each test entry: remove only that person's own runs.
        independent=np.array([np.where(other&(people!=people[i]),corr[i],-np.inf).argmax() for i in test])
        majority=Counter(y[first]).most_common(1)[0][0]
        for j,i in enumerate(test):
            results.append((fold,y[i],people[i]==people[original[j]],y[original[j]],
                            y[independent[j]],y[grouped[j]],y[one[j]],majority))
    f,truth,self_match,*predictions=np.asarray(results).T
    for name,pred in zip(('other_folds','remove_own','separate_people','first_only','majority'),predictions):
        correct=pred==truth
        base=predictions[0]==truth
        pct=lambda a:round(float(100*np.mean(a)),3)
        yield dict(table=table,grid=grid,training=name,tests=len(truth),correct=int(correct.sum()),
                   accuracy=pct(correct),balanced=pct([correct[truth==k].mean() for k in np.unique(truth)]),
                   fold_mean=pct([correct[f==i].mean() for i in range(5)]),
                   repeat_nearest=int(self_match.sum()),lost=int((base&~correct).sum()),
                   gained=int((~base&correct).sum()))

def run(data,files,results):
    labels={}
    for row in records(Document(BytesIO(data)).tables[0],1):
        for p,_,dx,_ in zip(*[iter(row)]*4):
            if p:labels[int(p)]=int(dx)
    rows=[]
    for table,people,runs,folds,x in inputs(data,files,results):
        y=np.array([labels[p] for p in people])
        if table in ('S2','S3'):y=(y!=0).astype(int)
        assert len(np.unique(y))==(3 if table=='S5' else 2)
        center=x.reshape(-1,24,24,24)[:,6:18,6:18,6:18].reshape(len(x),-1)
        for grid,features in [('full',x),('center',center)]:
            rows.extend(evaluate(table,people,runs,folds,features,y,grid))
    with open('observed_labels.csv','w') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

if __name__=='__main__':
    data=get(URL)
    files=list(keys('NYU'))
    with ThreadPoolExecutor(4) as pool:
        run(data,files,list(pool.map(sample,files)))
