"""Recalculate NICE NG87 review C continuous contrasts from forest plot rows."""
import csv
from math import sqrt
from pathlib import Path
import re
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'medication'))
from reproduce import effect, Z

N=r'(-?\d+(?:\.\d+)?)'
ROW=re.compile(r'^(.+?\b((?:19|20)\d\d)[a-z]?) '+(N+' '+N+r' (\d+) ')*2+
               r'\d+(?:\.\d+)?% '+N+r' \['+N+', '+N+r'\]$')


def extract(text):
    for page,block in enumerate(text.split('\f'),1):
        if not 529<=page<=594:
            continue
        for match in re.finditer(r'Figure (\d+):([\s\S]+?)(?=Figure \d+:|\Z)',block):
            fig,body=match.groups()
            heading=body.split('Study or Subgroup')[0].strip().splitlines()
            title=' '.join(' '.join(heading[:-1]).split())
            arms=' '.join(re.split(r'(?:Std\.\s*)?Mean Difference',heading[-1])[0].split())
            if not re.search(r'Mean\s+SD\s+Total\s+Mean\s+SD\s+Total',body):
                continue
            metric='SMD' if re.search(r'Std\.\s*Mean Difference',body) else 'MD'
            for line in body.splitlines():
                m=ROW.fullmatch(' '.join(line.split()))
                if m:
                    arms=arms.removeprefix('Favours ').replace('Methyphenidate','Methylphenidate').replace('Methylpheindate','Methylphenidate')
                    yield [page,fig,title,arms,metric,*m.groups()]


def recompute(metric,values):
    x,v=effect(tuple(map(float,values)),metric=='SMD')
    return [x,x-Z*sqrt(v),x+Z*sqrt(v)]


if __name__=='__main__':
    with open('forest.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('page figure caption arms metric study year mean1 sd1 n1 mean2 sd2 n2 printed low high calc calc_low calc_high max_gap'.split())
        for row in extract(Path(sys.argv[1]).read_text()):
            values=recompute(row[4],row[7:13])
            gap=max(abs(x-float(y)) for x,y in zip(values,row[13:]))
            writer.writerow([*row,*[round(x,6) for x in values],round(gap,6)])
