"""Public ADHD-200 BIDS inventory. Export aggregate counts only."""
import csv
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlencode
from xml.etree import ElementTree as ET
from fetch import get

BASE='https://fcp-indi.s3.amazonaws.com/'
ROOT='data/Projects/ADHD200/RawDataBIDS/'
SITES='KKI NeuroIMAGE NYU OHSU Peking_1 Peking_2 Peking_3'.split()

def site(name):
    prefix=ROOT+name+'/'
    query={'list-type':2,'prefix':prefix}
    runs=Counter()
    tags=[]
    while True:
        root=ET.fromstring(get(BASE+'?'+urlencode(query)))
        for item in root.findall('{*}Contents'):
            key=item.findtext('{*}Key')
            if key.endswith(('_bold.nii.gz','_T1w.nii.gz')):
                sub=key[len(prefix):].split('/')[0]
                tags.append((item.findtext('{*}ETag'),item.findtext('{*}Size')))
                if key.endswith('_bold.nii.gz'):runs[sub]+=1
        token=root.findtext('{*}NextContinuationToken')
        if not token:break
        query['continuation-token']=token
    return dict(site=name,rest_folders=len(runs),rest_files=sum(runs.values()),
                multiple_runs=sum(v>1 for v in runs.values()),T1_files=len(tags)-sum(runs.values())),tags

if __name__=='__main__':
    with ThreadPoolExecutor(4) as pool:
        results=list(pool.map(site,SITES))
    counts=Counter(t for _,tags in results for t in tags)
    print(sum(counts.values()),'files,',sum(n>1 for n in counts.values()),'repeated ETag and size combinations')
    with open('adhd200_inventory.csv','w') as stream:
        writer=csv.DictWriter(stream,fieldnames=results[0][0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(r for r,_ in results)
