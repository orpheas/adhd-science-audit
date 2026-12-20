"""Reproduce the coverage of the historical explorer, including prior reviews."""
from report import read
from collections import Counter
import csv
from pathlib import Path


def summarize():
    archive={r['pmid']:r for r in read('history')}
    coverage={r['pmid']:r for r in read('older_coverage')}
    with Path('../reviews/papers.csv').open() as stream:
        for r in csv.DictReader(stream):
            if r['pmid'] in archive and r['year']<'2020' and r['abstract']=='1':
                coverage.setdefault(r['pmid'],dict(source='abstract',count=r['checks']))
    print('Decade | Indexed | Full texts | Abstracts only | With numerical checks | Checks')
    for decade in ['197','198','199','200','201','']:
        records=[coverage.get(k,{}) for k,r in archive.items() if r['year'].startswith(decade)]
        sources=Counter(r.get('source') for r in records)
        counts=[int(r.get('count',0)) for r in records]
        print(decade+'0s' if decade else 'Total',len(records),sources['full text'],
              sources['abstract'],sum(n>0 for n in counts),sum(counts),sep=' | ')


if __name__=='__main__':
    summarize()
