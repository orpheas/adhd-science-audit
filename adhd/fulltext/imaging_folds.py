"""Reconstruct five-fold membership from Firouzi et al. supplement, aggregate only."""
from collections import Counter
import csv
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import sys
from docx import Document
from fetch import get

URL='https://pmc-oa-opendata.s3.amazonaws.com/PMC11489689.1/41598_2024_74282_MOESM1_ESM.docx'

def records(table,skip):
    return [[c.text.strip() for c in row.cells] for row in table.rows[skip:]]

def review(data):
    assert sha256(data).hexdigest()=='810399f41d3203c387e4be6777ae6c14f4dc74dc8604311cdec34b8dcce1d9ee'
    tables=Document(BytesIO(data)).tables
    people={}
    for row in records(tables[0],1):
        for i in range(0,12,4):
            person,code,dx,scans=row[i:i+4]
            if not person:continue
            assert scans in ('1','1 and 2') and person not in people
            people[person]=(code,dx,scans)
    assert len(people)==len({p[0] for p in people.values()})==176
    for j,table in enumerate(tables[1:],2):
        folds=[[] for _ in range(5)]
        for row in records(table,2):
            assert len(row)==15
            for i,fold in enumerate(folds):
                person,scan,dx=row[i*3:i*3+3]
                if not person:continue
                assert dx==people[person][1] and scan in ('1','2')
                fold.append((person,scan))
        counts=Counter(pair for fold in folds for pair in fold)
        bad={person for (person,scan),n in counts.items()
             if n>1 or scan not in people[person][2]}
        for i,test in enumerate(folds):
            train=set(pair for k,fold in enumerate(folds) if i!=k for pair in fold)
            first=[p for p,s in test if s=='1']
            clean=[p for p in first if p not in bad]
            yield dict(table='S'+str(j),fold=i+1,rows=len(test),first=len(first),
                       overlap=sum(p in dict(train) for p in first),
                       clean_first=len(clean),clean_overlap=sum((p,'2') in train for p in clean),
                       same_scan=len(set(test)&train))

if __name__=='__main__':
    data=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else get(URL)
    rows=list(review(data))
    with open('imaging_folds.csv','w') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    for name in ('S2','S3','S4','S5'):
        print(name,[sum(r[k] for r in rows if r['table']==name) for k in list(rows[0])[2:]])
