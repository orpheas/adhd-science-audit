"""Trace retracted and replaced records into the archived citing texts."""
from audit import CACHE, ET, clean
from report import read
import csv
import re

def trace():
    archive={r['pmid']:r for r in read('history')}
    files={r['pmc']:r['source_file'] for r in read('coverage')}
    for notice in read('linked'):
        if 'retract' not in notice['relationship'].lower():
            continue
        key=notice['pmid']
        for pmc in archive[key]['sources'].split():
            root=ET.parse(CACHE/pmc/files[pmc])
            dates=[]
            for d in root.findall('./front/article-meta/pub-date'):
                if (d.get('pub-type') in ('epub','ppub','collection') or d.get('date-type')=='pub') and d.findtext('year'):
                    dates.append('-'.join(d.findtext(k).zfill(2) for k in ('year','month','day') if d.findtext(k)))
            refs=[x for x in root.findall('.//ref-list/ref') if x.findtext(".//pub-id[@pub-id-type='pmid']")==key]
            ids={r.get('id') for r in refs}
            paragraphs=[clean(p) for p in root.findall('./body//p') if any(ids.intersection(x.get('rid','').split()) for x in p.iter('xref'))]
            marked=any(re.search(r'retract|withdraw|replacem|republish',s,re.I) for s in paragraphs+[clean(x) for x in refs])
            yield [key,notice['linked_pmid'],notice['date'],pmc,min(dates,default=''),len(paragraphs),int(marked)]

if __name__=='__main__':
    with open('citation_timing.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('pmid notice date citing_pmc earliest_listed_date linked_paragraphs keyword'.split())
        writer.writerows(trace())
