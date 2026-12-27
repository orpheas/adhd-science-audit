"""Find explicit body citations to the top 100, counting each paragraph once per PMID."""
from collections import defaultdict
from contextlib import nullcontext
from older_audit import read, CACHE, ET, clean
from caudate import write
import json
import sys


def trace(dest=None):
    ranks={r['pmid']:int(r['rank']) for r in read('impact')[:100]}
    by_source=defaultdict(set)
    for r in read('history'):
        if r['pmid'] in ranks:
            for pmc in r['sources'].split():
                by_source[pmc].add(r['pmid'])
    files={r['pmc']:r['source_file'] for r in read('coverage')}
    for pmc in sorted(by_source):
        xml=ET.parse(CACHE/pmc/files[pmc])
        refs={ref.get('id'):ref.findtext(".//pub-id[@pub-id-type='pmid']") for ref in xml.findall('.//ref-list/ref')}
        for index,p in enumerate(xml.findall('./body//p'),1):
            hits=defaultdict(list)
            for x in p.iter('xref'):
                for rid in x.get('rid','').split():
                    key=refs.get(rid)
                    if key in by_source[pmc]:
                        hits[key].append(rid)
            for key,ids in sorted(hits.items()):
                if dest:
                    dest.write(json.dumps([ranks[key],pmc,index,clean(p)])+'\n')
                yield dict(rank=ranks[key],pmid=key,citing_pmc=pmc,paragraph=index,refs=' '.join(ids))


if __name__=='__main__':
    with open(sys.argv[1],'w') if len(sys.argv)>1 else nullcontext() as out:
        write('hundred_trace.csv',sorted(trace(out),key=lambda r:r['rank']))
