"""Reconstruct Table 3 assuming the reported one-way ANOVA and full group sizes."""
import csv
from itertools import product
from pathlib import Path
import xml.etree.ElementTree as ET
from scipy.stats import f

def bounds(s):
    v=float(s)
    half=0.05 if '.' in s else 0.5
    return (v-half,v+half)

def statistic(x,s,y,t,n=129,m=1006):
    pooled=((n-1)*s*s+(m-1)*t*t)/(n+m-2)
    return (x-y)**2/(pooled*(1/n+1/m))

def calculate():
    root=ET.parse(next(Path('cache/PMC8653781').glob('*.xml')))
    for row in root.findall('.//table-wrap[@id="T3"]//tr'):
        cells=[''.join(cell.itertext()).strip() for cell in row]
        if len(cells)!=4 or '±' not in cells[1]:continue
        region,a,b,result=cells
        values=[x.strip() for v in (a,b) for x in v.split('±')]
        printed,p=result.split(', ')
        # Mean intervals are disjoint, so extrema occur at endpoints.
        limits=list(map(bounds,values))
        assert limits[0][1]<limits[2][0] or limits[2][1]<limits[0][0]
        estimates=[statistic(*v) for v in product(*limits)]
        lo,hi=min(estimates),max(estimates)
        l,h=bounds(printed)
        yield dict(region=region,control=a,adhd=b,F=printed,p=p,
                   reconstructed=round(statistic(*map(float,values)),3),
                   minimum=round(lo,3),maximum=round(hi,3),
                   compatible=int(l<=hi and h>=lo),
                   p_from_printed_F=round(f.sf(float(printed),1,1133),7))

if __name__=='__main__':
    rows=list(calculate())
    assert len(rows)==40
    with open('spect_regions.csv','w') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    print(sum(r['compatible'] for r in rows),'compatible')
