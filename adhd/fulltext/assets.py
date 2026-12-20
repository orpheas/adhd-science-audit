"""Enumerate XML-linked assets. Download tabular supplements and sampled figures."""
import csv
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from fetch import CACHE, download, cf

HREF='{http://www.w3.org/1999/xlink}href'


def files(root):
    names={}
    for fig in root.findall('.//fig'):
        for node in fig.iter('graphic'):
            names[node.get(HREF,'')]='figure'
    for tag in ('supplementary-material','inline-supplementary-material','media','supplement'):
        for node in root.iter(tag):
            for item in node.iter():
                name=item.get(HREF,'')
                if name:
                    names.setdefault(name,'supplement')
    return {k:v for k,v in names.items() if re.fullmatch(r'[\w .()+-]+\.\w{1,8}',k)}


def collect():
    included={r['pmc'] for r in csv.DictReader(open('coverage.csv')) if r['status']=='ok'}
    queue=set()
    rows=[]
    for i, paper in enumerate(csv.DictReader(open('sample.csv'))):
        pmc=paper['pmc']
        xml=CACHE/pmc/(pmc+'.1.xml')
        if pmc not in included:
            continue
        if not xml.exists():
            xml=CACHE/pmc/'europe.xml'
        if not xml.exists():
            continue
        for name,kind in files(ET.parse(xml)).items():
            selected = (kind=='figure' and i%8==0 and name.lower().endswith(('.jpg','.png','.jpeg'))) or (
                kind=='supplement' and name.lower().endswith(('.xlsx','.csv','.tsv')))
            rows.append([pmc,name,kind,int(selected)])
            if selected:
                queue.add((pmc,name))
    with open('assets.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['pmc','file','kind','selected'])
        writer.writerows(rows)
    print(len(rows),len(queue),flush=True)
    import sys
    if '--inventory' in sys.argv:
        return
    with cf.ThreadPoolExecutor(8) as pool:
        list(pool.map(download,sorted(queue)))


if __name__=='__main__':
    collect()
