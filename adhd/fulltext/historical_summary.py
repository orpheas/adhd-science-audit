"""Reproduce the coverage of the historical explorer, including prior reviews."""
from report import read
from collections import Counter



def summarize():
    archive={r['pmid']:r for r in read('history')}
    coverage={r['pmid']:r for r in read('older_coverage')}
    flags=Counter(r['pmid'] for r in read('older_checks') if r['status']=='review')
    refs=Counter(r['pmid'] for r in read('reference_flags'))
    print('Decade | Indexed | Full texts | Abstracts only | With numerical checks | Checks | Flagged papers | Reference differences (papers)')
    for decade in ['197','198','199','200','201','']:
        records=[coverage.get(k,{}) for k,r in archive.items() if r['year'].startswith(decade)]
        sources=Counter(r.get('source') for r in records)
        counts=[int(r.get('count',0)) for r in records]
        print(decade+'0s' if decade else 'Total',len(records),sources['full text'],
              sources['abstract'],sum(n>0 for n in counts),sum(counts),
              sum(r['pmid'] in flags for r in records),sum(r['pmid'] in refs for r in records),sep=' | ')


if __name__=='__main__':
    summarize()
