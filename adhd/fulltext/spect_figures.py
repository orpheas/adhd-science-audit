"""Related Amen SPECT series. Freeze version 1 PMC assets separately."""
import csv
from concurrent.futures import ThreadPoolExecutor
from xml.etree import ElementTree as ET
from fetch import CACHE, download
from imaging_sources import obtain, HREF
from imaging_scan import compare, load

ids = '11148018 11513356 3125099 3149839 3309501 4488529 4575682 4942725 7683049 8653781 8702964'.split()

def manifest():
    for num in ids:
        k='PMC'+num
        name=k+'.1.xml'
        download((k,name))
        root=ET.parse(CACHE/k/name)
        for f in root.iter('fig'):
            for g in f.iter('graphic'):
                yield dict(pmc=k,figure=f.get('id'),file=g.get(HREF))

def write(name,rows):
    with open(name+'.csv','w') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

if __name__=='__main__':
    rows=list(manifest())
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(download,[(r['pmc'],r['file']) for r in rows]))
    sources=list(map(obtain,rows))
    write('spect_sources',sources)
    images=[load(r) for r in sources if r['sha256']]
    print(len(images),len(sources),flush=True)
    hits=[h for h in compare(images) if h['left']!=h['right']]
    write('spect_hits',hits)
