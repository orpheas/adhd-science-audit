"""Cross-check supplementary assignments against public NYU BIDS metadata."""
from collections import Counter, defaultdict
from csv import DictReader, DictWriter
from io import BytesIO
from hashlib import sha256
from pathlib import Path
import sys
from imaging_folds import Document, records, URL
from voxel_screen import keys, BASE, ROOT, get

LABELS={'0':'Typically Developing Children','1':'ADHD-Combined','2':'ADHD-Inattentive'}

def reconcile(data,files,metadata):
    assert sha256(data).hexdigest()=='810399f41d3203c387e4be6777ae6c14f4dc74dc8604311cdec34b8dcce1d9ee'
    tables=Document(BytesIO(data)).tables
    labels=defaultdict(set)
    for row in DictReader(metadata.splitlines(),delimiter='\t'):
        labels[int(row['participant_id'].split('-')[-1])].add(row['dx'])
    available=defaultdict(set)
    for k in files:
        person=int(k.split('/sub-')[1].split('/')[0])
        available[person].add(k.split('_run-')[1].split('_')[0])
    valid=set()
    participants={}
    for row in records(tables[0],1):
        for p,code,dx,scans in zip(*[iter(row)]*4):
            if not p:continue
            person=int(code)
            assert labels[person]=={LABELS[dx]}
            participants[p]=person
            for s in ('1','2'):
                if s in scans and s in available[person]:valid.add((p,s))
    assert len(set(participants.values()))==len(participants)==176
    print('Confirmed subjects, scans:',len(participants),len(valid))
    for j,t in enumerate(tables[1:],2):
        folds=[[] for _ in range(5)]
        for row in records(t,2):
            for i,(p,s,dx) in enumerate(zip(*[iter(row)]*3)):
                if p:folds[i].append((p,s))
        counts=Counter(pair for fold in folds for pair in fold)
        bad={p for (p,s),n in counts.items() if n>1 or (p,s) not in valid}
        for i,test in enumerate(folds):
            others=set(pair for fold in folds if fold is not test for pair in fold)
            kept=[p for p,s in test if s=='1' and p not in bad]
            yield dict(table='S'+str(j),fold=i+1,retained=len(kept),
                       other_run_in_training_folds=sum((p,'2') in others for p in kept))

if __name__=='__main__':
    data=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else get(URL)
    rows=list(reconcile(data,keys('NYU'),get(BASE+ROOT+'NYU/participants.tsv').decode()))
    with open('public_folds.csv','w') as stream:
        writer=DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    for j in ('S2','S3','S4','S5'):
        print(j,[sum(r[k] for r in rows if r['table']==j) for k in list(rows[0])[2:]])
