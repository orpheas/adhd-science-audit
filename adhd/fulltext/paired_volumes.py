"""Check both first-volume grids for the S3 candidate pairs, without exporting IDs."""
from collections import Counter, defaultdict
from imaging_folds import Document, records, URL, get, BytesIO, sha256
from voxel_screen import np, scans

def compare(data,files,results):
    assert sha256(data).hexdigest()=='810399f41d3203c387e4be6777ae6c14f4dc74dc8604311cdec34b8dcce1d9ee'
    tables=Document(BytesIO(data)).tables
    grids=defaultdict(dict)
    for k,r in zip(files,results):
        assert r is not None
        person=int(k.split('/sub-')[1].split('/')[0])
        grids[person][k.split('_run-')[1].split('_')[0]]=r[2]
    subjects={}
    for row in records(tables[0],1):
        for p,code,dx,s in zip(*[iter(row)]*4):
            if p:subjects[p]=(int(code),s)
    folds=[[] for _ in range(5)]
    for row in records(tables[2],2):
        for i,(p,s,dx) in enumerate(zip(*[iter(row)]*3)):
            if p:folds[i].append((p,s))
    counts=Counter(pair for fold in folds for pair in fold)
    assert max(counts.values())==1
    corr=[]
    for f in folds:
        others={p for g in folds if g is not f for p,s in g if s=='2'}
        for p,s in f:
            c,scans_available=subjects[p]
            if s=='1' and p in others and '2' in scans_available and '2' in grids[c]:
                corr.append(np.corrcoef(grids[c]['1'],grids[c]['2'])[0,1])
    print('S3 pairs, median correlation, number above .99:',len(corr),np.median(corr),sum(v>.99 for v in corr))

if __name__=='__main__':
    data=get(URL)
    for site,files,results in scans():
        if site=='NYU':compare(data,files,results)
