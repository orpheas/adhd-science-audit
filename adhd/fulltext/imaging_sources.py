"""Build the figure audit manifest from frozen indices and PMC files."""
import csv
import hashlib
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image
from assets import files, HREF
from fetch import CACHE, download, get
from report import read

def collect():
    sources = {}
    recent = {r['pmc']:r for r in read('sample')}
    coverage = {r['pmc']:r for r in read('coverage')}
    historical = {r['pmid']:r['pmc'] for r in read('older_coverage')}
    for r in read('impact')[:1000]:
        if r['source']=='full text' and re.search(r'brain|neuroimag|fMRI|magnetic resonance|SPECT\b|positron|cortex|cortical|dopamine|connectivity',r['title'],re.I):
            sources[historical[r['pmid']]] = r
    for k,r in recent.items():
        if coverage[k]['status']=='ok' and re.search(r'\b(?:f?MRI|SPECT|PET|DTI)\b|magnetic resonance|positron emission|diffusion tensor|rat model|mouse model',r['title'],re.I):
            sources[k]=r
    baseline={(r['pmc'],r['file']) for r in read('asset_checks') if r['kind']=='figure' and r['status']=='ok'}
    for k,f in sorted(baseline):
        sources[k]=recent[k]
    for k,r in sources.items():
        path=CACHE/k/(coverage[k]['source_file'] if k in coverage else k+'.1.xml')
        root=ET.parse(path)
        for f,kind in files(root).items():
            if kind!='figure' or not f.lower().endswith(('.jpg','.jpeg','.png')):continue
            base=(k,f) in baseline
            if not (base or r.get('rank') or re.search(r'\b(?:f?MRI|SPECT|PET|DTI)\b|magnetic resonance|positron emission|diffusion tensor|rat model|mouse model',r['title'],re.I)):continue
            fig=next(t for t in root.iter('fig') if any(g.get(HREF)==f for g in t.iter('graphic')))
            yield dict(pmc=k,file=f,pmid=r['pmid'],rank=r.get('rank',''),baseline=int(base),figure=fig.get('id',''),title=r['title'])

def recover(k):
    try:
        page=get(f'https://pmc.ncbi.nlm.nih.gov/articles/{k}/').decode()
        for url in re.findall(r'https://cdn.ncbi.nlm.nih.gov/pmc/blobs/[^" ]+?\.(?:jpg|jpeg|png)',page):
            name=url.rsplit('/',1)[1]
            if (k,name) in missing and re.fullmatch(r'[\w.+()-]+',name):
                path=CACHE/k/name
                if not path.exists():
                    path.write_bytes(get(url))
    except OSError as e:
        print(k,e,flush=True)

def obtain(r):
    path=CACHE/r['pmc']/r['file']

    try:
        with Image.open(path) as im:im.verify()
        return dict(r,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    except (OSError,ValueError):return dict(r,sha256='')

if __name__=='__main__':
    rows=list(collect())
    print(len(rows),sum(r['baseline'] for r in rows),flush=True)
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(download,[(r['pmc'],r['file']) for r in rows]))
        missing={(r['pmc'],r['file']) for r in rows if not (CACHE/r['pmc']/r['file']).exists()}
        list(pool.map(recover,sorted({k for k,_ in missing})))
    with ThreadPoolExecutor(6) as pool, open('imaging_sources.csv','w') as f:
        for i,r in enumerate(pool.map(obtain,rows)):
            if not i:
                writer=csv.DictWriter(f,fieldnames=r,lineterminator='\n')
                writer.writeheader()
            writer.writerow(r)
