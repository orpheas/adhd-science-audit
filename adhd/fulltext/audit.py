"""Run table, paragraph and disclosure checks on the frozen sample."""
import csv
import hashlib
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter

from fetch import CACHE
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'python'))
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'reviews'))
from tools.verifiers.statcheck import scan_text
from screen_reviews import extract

NUM=r'-?(?:\d+\.\d+|\d+|\.\d+)'
CELL=re.compile(rf'({NUM})\s*[(\[]\s*({NUM})\s*(?:to|,|;|-)\s*({NUM})\s*[)\]]\s*[*†‡]*',re.I)


def clean(node):
    return ' '.join(''.join(node.itertext()).translate(str.maketrans('−–—·','---.')).split())


def intervals(root):
    for i,table in enumerate(root.iter('table-wrap'),1):
        header=' '.join(clean(x) for x in table.findall('.//th'))
        if not re.search(r'95\s*%\s*(?:CI|confidence interval)',header,re.I):
            continue
        for j,tr in enumerate(table.findall('.//tr'),1):
            for k,cell in enumerate(tr,1):
                m=CELL.fullmatch(clean(cell))
                if m:
                    value,lo,hi=map(float,m.groups())
                    yield [f'table {i} row {j} cell {k}','CI candidate',m[0],value,lo,hi,
                           'review' if not lo<=value<=hi else 'inside']


def checks(root):
    yield from intervals(root)
    body=root.find('body')
    for parent in body.iter():
        for child in list(parent):
            if child.tag in ('fig','table-wrap','supplementary-material'):
                parent.remove(child)
    for i,p in enumerate(body.iter('p'),1):
        text=clean(p)
        loc=f'paragraph {i}'
        for metric,value,lo,hi,inside,raw in extract(text):
            yield [loc,metric,raw,value,lo,hi,'inside' if inside else 'review']
        for hit in scan_text(text):
            status='compatible'
            if not hit['consistent_two_tailed']:
                status='possible one-tail' if hit['consistent_one_tailed'] else 'review'
            yield [loc,'p:'+hit['test_type'],hit['raw'],hit['computed_p_two_tailed'],'','',status]


def analyze(pmc):
    if not re.fullmatch(r'PMC[0-9]+',pmc): raise ValueError('invalid identifier')
    path=CACHE/pmc/(pmc+'.1.xml')
    if not path.exists():
        path=CACHE/pmc/'europe.xml'
    xml=path.read_bytes()
    root=ET.fromstring(xml)
    if path.name=='europe.xml':
        if root.findtext("./front/article-meta/article-id[@pub-id-type='pmcid']")!=pmc:
            raise ValueError('wrong article')
    elif root.findtext("./front/article-meta/article-id[@pub-id-type='pmcid-ver']")!=pmc+'.1':
        raise ValueError('wrong version')
    if root.find('body') is None or root.find('.//body//p') is None:
        raise ValueError('no body paragraphs')
    if root.get('article-type') in ('correction','retraction','expression-of-concern'):
        raise ValueError('notice')
    sections=[s for s in root.iter('sec') if re.search(r'funding|financial support|financial disclosure',
              s.findtext('title',''),re.I)]
    funding=list(root.iter('funding-statement'))+sections
    sources=sorted(set(clean(x) for x in root.iter('funding-source') if clean(x)))
    conflict=any(f.get('fn-type')=='conflict' for f in root.iter('fn')) or any(
        re.search(r'competing interest|conflict.*interest|declaration of interest',x.text or '',re.I)
        for x in root.iter('title'))
    funding_text=' '.join(clean(x) for x in funding)+' '+' '.join(sources)
    companies=sorted(set(x.lower() for x in re.findall(
        r'\b(?:Shire|Takeda|Novartis|Janssen|Lilly|Pfizer|Medice|Sunovion|Supernus|AstraZeneca|Otsuka|Lundbeck|Neos Therapeutics)\b',funding_text,re.I)))
    meta=[root.get('article-type'),path.name,hashlib.sha256(xml).hexdigest(),
          len(list(root.iter('table-wrap'))),len(list(root.iter('fig'))),
          int(bool(funding or sources)), ' | '.join(sources),int(conflict),' | '.join(companies)]
    return meta,list(checks(root))


def main():
    excluded={r['pmc'] for r in csv.DictReader(open('notices.csv')) if 'Retraction in' in r['linked_notices']}
    with open('coverage.csv','w') as f, open('checks.csv','w') as g:
        papers=csv.writer(f,lineterminator='\n')
        ledger=csv.writer(g,lineterminator='\n')
        papers.writerow('pmc status type source_file sha256 tables figures funding_marker funding_sources conflict_marker funding_name_hits checks'.split())
        ledger.writerow('pmc location metric printed estimate_or_recomputed_p low high status'.split())
        for r in csv.DictReader(open('sample.csv')):
            pmc=r['pmc']
            if pmc in excluded:
                papers.writerow([pmc,'retracted']+['']*10)
                continue
            try:
                meta,hits=analyze(pmc)
            except (OSError,ValueError,ET.ParseError,AssertionError) as e:
                papers.writerow([pmc,str(e) if isinstance(e, ValueError) else type(e).__name__]+['']*10)
                continue
            papers.writerow([pmc,'ok',*meta,len(hits)])
            ledger.writerows([pmc,*h] for h in hits)


if __name__=='__main__':
    main()
