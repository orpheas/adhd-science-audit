"""Supplement the frozen imaging scan without modifying its source list."""
from concurrent.futures import ThreadPoolExecutor
import csv
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import imaging_sources as sources
from fetch import CACHE, download
from report import read

REPORTS = ['ADHD200','DIFFUSION','RESTING','REWARD','STRUCTURAL','TASK_FMRI']

def inventory():
    pmcs = {k for doc in REPORTS for k in re.findall(r'PMC\d+',Path(doc+'.md').read_text())}
    original = {(r['pmc'],r['file']) for r in read('imaging_sources') if r['sha256']}
    # PMC now serves publisher versions of these two manuscripts.
    replacements={'PMC3350870':('PMC6621161','22262882',3),
                  'PMC4562390':('PMC6869759','26109476',5)}
    for k in sorted(pmcs):
        if k in replacements:
            new,pmid,count=replacements[k]
            page=sources.get('https://pmc.ncbi.nlm.nih.gov/articles/'+k+'/').decode()
            assert f'name="citation_pmid" content="{pmid}"' in page
            figs=re.findall(r'<figure [^>]*id="([^"]+)"[^>]*>.*?<img [^>]*src="(https://cdn.ncbi.nlm.nih.gov/pmc/blobs/[^"]+?\.jpg)"',page,re.S)
            assert len(figs)==count
            for fid,url in figs:
                name=url.rsplit('/',1)[1]
                assert '/'+new[3:]+'/' in url and re.fullmatch(r'[\w.-]+',name)
                path=CACHE/new/name
                path.parent.mkdir(exist_ok=True)
                if not path.exists():
                    path.write_bytes(sources.get(url))
                yield dict(pmc=new,file=name,figure=fid,prior=0)
            continue
        root=ET.parse(CACHE/k/(k+'.1.xml'))
        for fig in root.iter('fig'):
            for g in fig.iter('graphic'):
                name=g.get(sources.HREF,'')
                if re.fullmatch(r'[\w.+()-]+\.(?:jpg|jpeg|png)',name,re.I):
                    yield dict(pmc=k,file=name,figure=fig.get('id',''),prior=int((k,name) in original))

def acquire():
    rows=list(inventory())
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(download,[(r['pmc'],r['file']) for r in rows]))
        sources.missing={(r['pmc'],r['file']) for r in rows if not sources.obtain(r)['sha256']}
        list(pool.map(sources.recover,sorted({k for k,_ in sources.missing})))
    with open('followup_sources.csv','w') as stream:
        writer=csv.DictWriter(stream,fieldnames=[*rows[0],'sha256'],lineterminator='\n')
        writer.writeheader()
        writer.writerows(map(sources.obtain,rows))

if __name__=='__main__':
    acquire()
