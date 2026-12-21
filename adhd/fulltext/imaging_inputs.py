"""Cross-check published coordinate files and supplemental tables."""
import csv
from collections import Counter
from pathlib import Path
import math
import re
import sys

ROOT=Path(__file__).parent
# Matched by author and subgroup in file order. Zero-based worksheet rows.
MATCHES={
    4:[7,24,14,10,13],
    5:[41,39,45,44,47],
    6:[30,31,32,37,39,41,43,42,45,38,33,34,35,36,44,46,40,47],
    7:[4,7,8,15,17,18,21,23,24,27,5,6,9,22,25,26,16,19,20,10,11,12,13],
}
PEAK=(10,14,8)


def blocks(path):
    for group in re.split(r'\n\s*\n',path.read_text().strip()):
        lines=group.splitlines()
        count=next(i for i,s in enumerate(lines) if 'Subjects' in s)
        points=[tuple(map(float,s.split())) for s in lines[count+1:] if s.strip()]
        assert points and all(len(p)==3 for p in points)
        yield lines[count-1].lstrip('/ '),int(lines[count].split('=')[1]),points


def inputs():
    import openpyxl
    base=ROOT/'cache/PMC6873566'
    sheet=list(openpyxl.load_workbook(next(base.glob('*ESM.xlsx')),data_only=True).active.values)
    for num,indices in MATCHES.items():
        path=next(base.glob(f'*MOESM{num}_ESM.txt'))
        for idx,(label,n,points) in zip(indices,blocks(path),strict=True):
            row=sheet[idx]
            near=min(points,key=lambda x:math.dist(x,PEAK))
            yield dict(file=num,block=label,excel_row=idx+1,source=row[0],cases=row[3],
                       controls=row[11],subjects=n,volume_subset=row[19],foci=len(points),
                       nearest=' '.join(map(str,near)),distance_mm=round(math.dist(near,PEAK),3))


def samea():
    from docx import Document
    path=ROOT/'cache/PMC7966818/1-s2.0-S0149763418306626-mmc1.docx'
    table=Document(path).tables[1]
    for i,row in enumerate(table.rows):
        if i in (0,1,2,9,78,103,104):
            continue
        cells=[' '.join(x.text.split()) for x in row.cells]
        ref=re.search(r'al\.\s*(\d{2,3}?)(?:\s*20\d\d)',cells[0])
        if not ref:
            raise ValueError(cells[0])
        yield dict(row=i+1,ref=int(ref[1]),paper=cells[0],modality='rest' if i<9 else 'task' if i<78 else 'VBM',
                   adhd=cells[3],controls=cells[7],directions=cells[-1])


def load(name,extract=False):
    path=ROOT/(name+'.csv')
    if extract:
        rows=list({'ale_inputs':inputs,'samea_s2':samea}[name]())
        with path.open('w') as stream:
            out=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
            out.writeheader()
            out.writerows(rows)
    with path.open() as stream:
        return list(csv.DictReader(stream))


def directions(rows):
    return len(rows),sum('CON>ADHD' in r['directions'] for r in rows),sum('ADHD>CON' in r['directions'] for r in rows)


if __name__=='__main__':
    data=load('ale_inputs','--extract' in sys.argv)
    print('Blocks, foci',len(data),sum(int(r['foci']) for r in data))
    for r in data:
        if int(r['subjects'])!=min(int(r['cases']),int(r['controls'])):
            print('Different from smaller group',r['block'],r['subjects'],r['cases'],r['controls'])
    for num in ['6','7']:
        subset=[r for r in data if r['file']==num]
        print('Nearest to caudate peak',[(r['source'],r['distance_mm']) for r in sorted(subset,key=lambda r:float(r['distance_mm']))[:3]])
    table=load('samea_s2','--extract' in sys.argv)
    print('Repeated references',[(k,v) for k,v in Counter(r['ref'] for r in table).items() if v>1])
    for m in ['rest','task','VBM']:
        print(m,directions([r for r in table if r['modality']==m]))
