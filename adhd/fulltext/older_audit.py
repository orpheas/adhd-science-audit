"""Look up early and frequently cited records. Prefer PMC text to abstracts."""
from fetch import CACHE, cf, get, json, urlencode, asset
from report import read
from audit import ET,checks,scan_text,extract,clean
import re
import csv
import html
from pathlib import Path
import odds
import hashlib


def batch(ids):
    path=CACHE/('historical-'+ids[0]+'.json')
    query='SRC:MED AND ('+' OR '.join('EXT_ID:'+p for p in ids)+')'
    args=dict(query=query,format='json',resultType='core',pageSize=100)
    if not path.exists():
        path.write_bytes(get('https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urlencode(args)))
    records=json.loads(path.read_text())['resultList']['result']
    return [r for r in records if r['id'] in ids]


def download(r):
    key=r.get('pmcid')
    if not key:
        return
    try:
        asset((key,key+'.1.xml'))
    except OSError:
        pass


def screen(r):
    pmid=r['id']
    pmc=r.get('pmcid','')
    links=r.get('commentCorrectionList',{}).get('commentCorrection',[])
    notices=' | '.join(x['type']+' '+x.get('id','') for x in links if re.search(
            'erratum|retract|concern|correct',x['type'],re.I))
    status='metadata'
    hits=[]
    path=CACHE/pmc/(pmc+'.1.xml')
    types=r.get('pubTypeList',{}).get('pubType',[])
    excluded=[t for t in types if re.fullmatch('Retracted Publication|Published Erratum|correction|Retraction of Publication|Expression of Concern',t,re.I)]
    digest=''
    if excluded or re.search('retract|concern|erratum for',notices,re.I):
        if not notices:
            notices=' | '.join(excluded)
        status='excluded'
    elif path.exists():
        xml=path.read_bytes()
        root=ET.fromstring(xml)
        if root.findtext("./front/article-meta/article-id[@pub-id-type='pmid']")==pmid and root.find('.//body//p') is not None:
            status='full text'
            digest=hashlib.sha256(xml).hexdigest()
            for i,table in enumerate(root.iter('table-wrap'),1):
                for row,pair,b,ratio,value,ok in odds.screen(table):
                    hits.append([f'table {i} row {row} pair {pair}','exp(B)',
                        f'B = {b}, OR = {ratio}',value,'','','compatible' if ok else 'review'])
            hits.extend(checks(root))
    if status=='metadata' and r.get('abstractText'):
        status='abstract'
        text=html.unescape(re.sub(r'</?[a-zA-Z][^>]*>', ' ',r['abstractText']))
        digest=hashlib.sha256(r['abstractText'].encode()).hexdigest()
        for metric,value,lo,hi,inside,raw in extract(text):
            hits.append(['abstract',metric,raw,value,lo,hi,'inside' if inside else 'review'])
        for h in scan_text(text):
            flag='compatible' if h['consistent_two_tailed'] else 'possible one-tail' if h['consistent_one_tailed'] else 'review'
            hits.append(['abstract','p:'+h['test_type'],h['raw'],h['computed_p_two_tailed'],'','',flag])
    return [pmid,pmc,status,notices,len(hits),digest],hits


def metadata():
    records={}
    fallback=Path('../reviews/raw.json')
    if fallback.exists():
        records.update(json.loads(fallback.read_text()))
    for path in sorted(CACHE.glob('historical-*.json')):
        for r in json.loads(path.read_text())['resultList']['result']:
            if r.get('source')=='MED':
                records[r['id']]=r
    return records

def rebuild():
    index=read('history')
    records=metadata()
    with open('older_coverage.csv','w') as f,open('older_checks.csv','w') as g:
        out=csv.writer(f,lineterminator='\n')
        ledger=csv.writer(g,lineterminator='\n')
        out.writerow(['pmid','pmc','source','notices','count','sha256'])
        ledger.writerow('pmid location metric printed estimate_or_recomputed_p low high status'.split())
        for item in index:
            r=records.get(item['pmid'])
            if not r:
                out.writerow([item['pmid'],'','citation','',0,''])
                continue
            meta,hits=screen(r)
            out.writerow(meta)
            ledger.writerows([r['id'],*hit] for hit in hits)


if __name__=='__main__':
    rebuild()
