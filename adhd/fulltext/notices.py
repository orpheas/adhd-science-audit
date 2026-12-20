"""Look up linked publication notices for the sampled PubMed IDs."""
from fetch import csv, get, json, urlencode, cf
import re


def lookup(batch):
    query='SRC:MED AND ('+' OR '.join('EXT_ID:'+p for p in batch)+')'
    args=dict(query=query,format='json',resultType='core',pageSize=100)
    data=json.loads(get('https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urlencode(args)))
    out={}
    for r in data['resultList']['result']:
        links=r.get('commentCorrectionList',{}).get('commentCorrection',[])
        out[r['id']]=' | '.join(x['type']+' https://europepmc.org/article/'+x.get('source','MED')+'/'+x.get('id','')
            for x in links if re.search('erratum|retract|concern|correct',x['type'],re.I))
    return out


if __name__=='__main__':
    rows=list(csv.DictReader(open('sample.csv')))
    ids=[r['pmid'] for r in rows]
    links={}
    with cf.ThreadPoolExecutor(4) as pool:
        for group in pool.map(lookup,[ids[i:i+80] for i in range(0,len(ids),80)]):
            links.update(group)
    with open('notices.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['pmc','pmid','linked_notices'])
        for r in rows:
            writer.writerow([r['pmc'],r['pmid'],links.get(r['pmid'],'unavailable')])
