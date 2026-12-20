"""Index structured references in the audited XML sample by PubMed ID."""
import re
import csv
from collections import Counter, defaultdict
from xml.etree import ElementTree as ET
from pathlib import Path
from report import read

TITLE = re.compile(r'\bADHD\b|\bAD/HD\b|attention[ -]deficit|hyperkinetic (?:syndrome|reaction|disorder|child)|hyperactive (?:children|child|boys|girls)|minimal brain dysfunction',re.I)


def citations(root):
    for ref in root.findall('.//ref-list/ref'):
        key=ref.findtext(".//pub-id[@pub-id-type='pmid']",'').strip()
        title=ref.find('.//article-title')
        year=ref.findtext('.//year','').strip()
        if title is None or not key.isdigit() or not re.fullmatch(r'19\d\d|20[01]\d',year):
            continue
        name=' '.join(''.join(title.itertext()).split())
        if TITLE.search(name):
            yield key,year,name,ref.findtext('.//surname',''),ref.findtext('.//source','')


def main():
    variants=defaultdict(Counter)
    sources=defaultdict(set)
    for paper in read('coverage'):
        if paper['status']!='ok':
            continue
        root=ET.parse(Path('cache')/paper['pmc']/paper['source_file'])
        for key,*fields in citations(root):
            variants[key][tuple(fields)]+=1
            sources[key].add(paper['pmc'])
    with open('history.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['pmid','year','title','author','journal','citing_papers','sources'])
        for key in sorted(variants,key=lambda k:(-len(sources[k]),k)):
            writer.writerow([key,*variants[key].most_common(1)[0][0],len(sources[key]),' '.join(sorted(sources[key]))])


if __name__=='__main__':
    main()
