"""Rank historical MED records by Europe PMC citations and trace selected claims."""
from collections import Counter
import csv
import re
from older_audit import metadata, read, CACHE, ET, clean

def rank():
    records=metadata()
    archive={r['pmid']:r for r in read('history')}
    coverage={r['pmid']:r for r in read('older_coverage')}
    flags=Counter(r['pmid'] for r in read('older_checks') if r['status']=='review')
    crossings=Counter(r['pmid'] for r in read('thresholds'))
    keys=sorted(archive,key=lambda k:(-int(records[k]['citedByCount']),k))
    with open('impact.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('rank pmid citations sample_citers source checks flags crossings notices title'.split())
        for i,k in enumerate(keys,1):
            p=coverage[k]
            writer.writerow([i,k,records[k]['citedByCount'],archive[k]['citing_papers'],p['source'],
                             p['count'],flags[k],crossings[k],p['notices'],records[k]['title']])

def passages(key):
    files={r['pmc']:r['source_file'] for r in read('coverage')}
    for pmc in next(p['sources'] for p in read('history') if p['pmid']==key).split():
        root=ET.parse(CACHE/pmc/files[pmc])
        ids={ref.get('id') for ref in root.findall('.//ref-list/ref')
             if ref.findtext(".//pub-id[@pub-id-type='pmid']")==key}
        for x in root.findall('./body//xref'):
            if ids.intersection(x.get('rid','').split()):
                x.text='@@'+(x.text or '')
        yield pmc,[(i,clean(p)) for i,p in enumerate(root.findall('./body//p'),1)
                   if any(ids.intersection(x.get('rid','').split()) for x in p.iter('xref'))]

if __name__=='__main__':
    rank()

# These expressions identify candidate passages. They cannot determine whether
# a number belongs to this particular reference in a multi-citation sentence.
PROBES={'16420712':r'(?<![\d.])(?:15|65)\s*%', '18024590':r'\b(?:3|three).{0,6}year','17541055':r'(?<!\d)5\.29(?!\d)'}

def trace():
    with open('impact_trace.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('pmid citing_pmc linked_paragraphs candidate_paragraphs'.split())
        for key,pattern in PROBES.items():
            for pmc,ps in passages(key):
                hits=[str(i) for i,t in ps if any(re.search(pattern,t[max(0,x.start()-165):x.start()],re.I)
                                                    for x in re.finditer('@@',t))]
                writer.writerow([key,pmc,len(ps),' '.join(hits)])

if __name__=='__main__':
    trace()
