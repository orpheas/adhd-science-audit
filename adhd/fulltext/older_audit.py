"""Look up early and frequently cited records. Prefer PMC text to abstracts."""
from fetch import CACHE, cf, get, json, urlencode, asset
from report import read
from audit import ET,checks,scan_text,extract,clean
import re
import csv
import html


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
    if re.search('retract|concern|erratum for',notices,re.I):
        status='excluded'
    elif path.exists():
        root=ET.parse(path).getroot()
        if root.findtext("./front/article-meta/article-id[@pub-id-type='pmid']")==pmid and root.find('.//body//p') is not None:
            status='full text'
            hits=list(checks(root))
    if status=='metadata' and r.get('abstractText'):
        status='abstract'
        text=html.unescape(re.sub(r'</?[a-zA-Z][^>]*>', ' ',r['abstractText']))
        for metric,value,lo,hi,inside,raw in extract(text):
            hits.append(['abstract',metric,raw,value,lo,hi,'inside' if inside else 'review'])
        for h in scan_text(text):
            flag='compatible' if h['consistent_two_tailed'] else 'possible one-tail' if h['consistent_one_tailed'] else 'review'
            hits.append(['abstract','p:'+h['test_type'],h['raw'],h['computed_p_two_tailed'],'','',flag])
    return [pmid,pmc,status,notices,len(hits)],hits


if __name__=='__main__':
    rows=read('history')
    ids=[r['pmid'] for r in rows if int(r['year'])<2000]
    for d in ['200','201']:
        ids.extend([r['pmid'] for r in rows if r['year'].startswith(d)][:500])
    with cf.ThreadPoolExecutor(4) as pool:
        records=[r for group in pool.map(batch,[ids[i:i+80] for i in range(0,len(ids),80)]) for r in group]
    print('records',len(records),'PMC',sum(bool(r.get('pmcid')) for r in records),flush=True)
    with cf.ThreadPoolExecutor(8) as pool:
        list(pool.map(download,records))
    with open('older_coverage.csv','w') as f,open('older_checks.csv','w') as g:
        out=csv.writer(f,lineterminator='\n')
        ledger=csv.writer(g,lineterminator='\n')
        out.writerow(['pmid','pmc','source','notices','count'])
        ledger.writerow('pmid location metric printed estimate_or_recomputed_p low high status'.split())
        for r in records:
            meta,hits=screen(r)
            out.writerow(meta)
            ledger.writerows([r['id'],*hit] for hit in hits)
