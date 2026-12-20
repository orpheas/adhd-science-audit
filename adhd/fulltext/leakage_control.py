"""Random-label control on the NYU public first-volume grids. No diagnostic prediction."""
from collections import Counter, defaultdict
from csv import DictWriter
from imaging_folds import Document, records, URL, get, BytesIO, sha256
from voxel_screen import np, keys, sample, ThreadPoolExecutor

def inputs(data,files,results):
    assert sha256(data).hexdigest()=='810399f41d3203c387e4be6777ae6c14f4dc74dc8604311cdec34b8dcce1d9ee'
    tables=Document(BytesIO(data)).tables
    grids={}
    for k,r in zip(files,results,strict=True):
        assert r is not None
        person=int(k.split('/sub-')[1].split('/')[0])
        run=k.split('_run-')[1].split('_')[0]
        grids[person,run]=r[2]
    subjects={}
    for row in records(tables[0],1):
        for p,code,_,scans in zip(*[iter(row)]*4):
            if p:subjects[p]=(int(code),scans)
    for j,t in enumerate(tables[1:],2):
        pairs=[]
        for row in records(t,2):
            for i,(p,s,_) in enumerate(zip(*[iter(row)]*3)):
                if p:pairs.append((int(p),s,i))
        counts=Counter((p,s) for p,s,_ in pairs)
        bad=set()
        for (p,s),n in counts.items():
            code,valid=subjects[str(p)]
            if n>1 or s not in valid or (code,s) not in grids:bad.add(p)
        clean=[(p,s,i) for p,s,i in pairs if p not in bad]
        x=np.stack([grids[subjects[str(p)][0],s] for p,s,i in clean])
        yield 'S'+str(j),np.array([p for p,s,i in clean]),np.array([s for p,s,i in clean]),np.array([i for p,s,i in clean]),x

def control(table,people,runs,folds,x):
    corr=np.corrcoef(x)
    assert np.isfinite(corr).all()
    # Independent fair bits per participant and repetition. Keep both runs together.
    ids=np.unique(people,return_inverse=True)[1]
    labels=np.random.default_rng(2026).integers(0,2,(10000,ids.max()+1),dtype=np.int8)
    hits=defaultdict(list)
    overlap=0
    for fold in range(5):
        test=np.flatnonzero((folds==fold)&(runs=='1'))
        other=folds!=fold
        protected=other&~np.isin(people,people[test])
        overlap+=np.isin(people[test],people[other]).sum()
        for name,mask in [('other_folds',other),('exclude_test_people',protected),
                          ('first_runs_only',other&(runs=='1'))]:
            train=np.flatnonzero(mask)
            nearest=train[corr[np.ix_(test,train)].argmax(axis=1)]
            if name!='other_folds':assert not np.isin(people[test],people[train]).any()
            hits[name].extend(zip(ids[test],ids[nearest]))
    for name,pairs in hits.items():
        a,b=np.array(pairs).T
        assert len(np.unique(a))==len(a)
        same=int((a==b).sum())
        scores=(labels[:,a]==labels[:,b]).mean(axis=1)
        expected=.5+.5*same/len(a)
        assert abs(scores.mean()-expected)<.003
        yield dict(table=table,training=name,tests=len(a),potential_pairs=int(overlap),
                   same_person_nearest=same,expected_pct=round(100*expected,3),
                   simulated_pct=round(100*scores.mean(),3))

def run(data,files,results):
    rows=[r for args in inputs(data,files,results) for r in control(*args)]
    # Recheck on the central half of each sampled axis to reduce border effects.
    for table,people,runs,folds,x in inputs(data,files,results):
        center=x.reshape(-1,24,24,24)[:,6:18,6:18,6:18].reshape(len(x),-1)
        for row in control(table,people,runs,folds,center):
            row['training']='center_'+row['training']
            rows.append(row)
    with open('leakage_control.csv','w') as stream:
        writer=DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

if __name__=='__main__':
    data=get(URL)
    files=list(keys('NYU'))
    with ThreadPoolExecutor(4) as pool:
        run(data,files,list(pool.map(sample,files)))
