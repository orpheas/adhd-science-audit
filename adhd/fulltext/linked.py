"""Resolve linked MED notices for the historical index without inferring their scope."""
from older_audit import CACHE,metadata,get,urlencode,json,read,re,csv

def links():
    records=metadata()
    for item in read('history'):
        key=item['pmid']
        for link in records.get(key,{}).get('commentCorrectionList',{}).get('commentCorrection',[]):
            if re.search('erratum|retract|concern|correct',link['type'],re.I):
                yield key,link

def main():
    rows=list(links())
    ids={x['id'] for _,x in rows if x.get('source')=='MED' and x.get('id')}
    found={}
    for path in CACHE.glob('linked-*.json'):
        for r in json.loads(path.read_text())['resultList']['result']:
            found[r['id']]=r
    todo=sorted(ids-found.keys())
    for i in range(0,len(todo),60):
        subset=todo[i:i+60]
        query='SRC:MED AND ('+' OR '.join('EXT_ID:'+p for p in subset)+')'
        args=dict(query=query,format='json',resultType='core',pageSize=100)
        data=get('https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urlencode(args))
        for r in json.loads(data)['resultList']['result']:
            found[r['id']]=r
        (CACHE/('linked-'+subset[0]+'.json')).write_bytes(data)
    with open('linked.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('pmid relationship linked_pmid date title reference'.split())
        for key,x in rows:
            other=x.get('id','') if x.get('source')=='MED' else ''
            r=found.get(other,{})
            writer.writerow([key,x['type'],other,r.get('firstPublicationDate',''),r.get('title',''),x.get('reference','')])

if __name__=='__main__':
    main()
