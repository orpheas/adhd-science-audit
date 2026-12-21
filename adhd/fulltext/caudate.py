"""Fixed peak sensitivity audit for McGrath & Stoodley, supplements 6 and 7."""
import csv
from itertools import product
import math
import sys
import numpy as np
from imaging_inputs import ROOT, PEAK, load, blocks


def source_data():
    for f in (6,7):
        path=next((ROOT/'cache/PMC6873566').glob(f'*MOESM{f}_ESM.txt'))
        metadata=[r for r in load('ale_inputs') if r['file']==str(f)]
        for row,(label,n,points) in zip(metadata,blocks(path),strict=True):
            assert row['block']==label and int(row['subjects'])==n
            for x,y,z in points:
                yield dict(file=f,block=row['excel_row'],x=x,y=y,z=z)


def write(name,rows):
    rows=list(rows)
    with (ROOT/name).open('w') as stream:
        out=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def studies(f):
    result=[]
    coords=load('caudate_points')
    for r in load('ale_inputs'):
        if r['file']!=str(f):
            continue
        points=[tuple(float(c[k]) for k in 'xyz') for c in coords
                if c['file']==str(f) and c['block']==r['excel_row']]
        assert len(points)==int(r['foci'])
        result.append((r['source'].split(' (')[0],int(r['subjects']),points,r['volume_subset']=='yes'))
    return result


def continuous(data,grid):
    # Gaussian density scaled by 8 cubic mm, evaluated without coordinate rounding.
    log_survival=np.zeros(len(grid))
    for _,n,pts,_ in data:
        sigma=math.sqrt((5.7**2+11.6**2/n)*math.pi/8)
        d2=np.sum((grid[:,None,:]-np.asarray(pts))**2,axis=2).min(axis=1)
        weight=8*np.exp(-d2/(2*sigma**2))/(sigma*math.sqrt(2*math.pi))**3
        log_survival+=np.log1p(-weight)
    return -np.expm1(log_survival)


def fit(data):
    from nimare.dataset import Dataset
    from nimare.meta.cbma.ale import ALE
    from nimare.utils import get_template,mm2vox
    mask=get_template('ale_2mm','brain')
    idx=tuple(mm2vox(np.array([PEAK]),mask.affine)[0])
    assert np.allclose((mask.affine@[*idx,1])[:3],PEAK)
    inputs={}
    for i,(_,n,pts,_) in enumerate(data):
        coords=dict(zip('xyz',map(list,zip(*pts))))
        inputs[str(i)]={'contrasts':{'1':{'coords':dict(space='MNI',**coords),'metadata':{'sample_sizes':[n]}}}}
    ds=Dataset(inputs,mask=mask)
    res=ALE(null_method='approximate').fit(ds)
    probs=res.get_map('p').get_fdata()
    probs[~mask.get_fdata().astype(bool)]=1
    return float(res.get_map('stat').get_fdata()[idx]),probs,idx


def scenarios(data):
    yield 'all',data
    yield 'volume-adjusted subset',[row for row in data if row[3]]
    for name in sorted({row[0] for row in data}):
        yield 'omit '+name,[row for row in data if row[0]!=name]


def results():
    offsets=np.array([v for v in product(range(-10,11,2),repeat=3) if np.dot(v,v)<=100])
    grid=offsets+PEAK
    center=np.flatnonzero((offsets==0).all(axis=1)).item()
    both={f:studies(f) for f in (6,7)}
    full={f:continuous(data,grid) for f,data in both.items()}
    maps={f:fit(data) for f,data in both.items()}
    volumes={f:fit([r for r in data if r[3]]) for f,data in both.items()}
    for f,data in both.items():
        for label,subset in scenarios(data):
            score=continuous(subset,grid)
            other=full[13-f] if label!='volume-adjusted subset' else continuous(
                [r for r in both[13-f] if r[3]],grid)
            paired=np.minimum(score,other)
            if label=='volume-adjusted subset':
                stat,probs,idx=volumes[f]
                reference=volumes[13-f][1]
            else:
                stat,probs,idx=maps[f] if label=='all' else fit(subset)
                reference=maps[13-f][1]
            common=(probs<.005)&(reference<.005)
            nearby=tuple((offsets//2+idx).T)
            p=probs[idx]
            yield dict(file=f,scenario=label,blocks=len(subset),foci=sum(len(r[2]) for r in subset),
                       local_score=score[center],paired_min=paired[center],
                       max_paired_min_10mm=paired.max(),nimare_ale=stat,uncorrected_p=p,
                       both_below_005_10mm=int(common[nearby].sum()),
                       both_below_005_whole_mask=int(common.sum()))


if __name__=='__main__':
    if '--extract' in sys.argv:
        write('caudate_points.csv',source_data())
    write('caudate_checks.csv',results())
