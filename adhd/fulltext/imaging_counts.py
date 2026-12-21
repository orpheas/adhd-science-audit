"""Reconcile comparison rows with publication counts in archived reviews."""
import csv
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

LEDGER = Path(__file__).with_name('imaging_counts.csv')
TABLES = {'Cortese':('3879048','T1'), 'Rubia':('4183380','t0020'),
          'Ellison-Wright':('2453122','T1'), 'McGrath':('6873566','Tab1')}


def extract():
    for author,(pmc,table) in TABLES.items():
        doc=ET.parse(f'cache/PMC{pmc}/PMC{pmc}.1.xml')
        refs=list(doc.iter('ref'))
        for i,tr in enumerate(doc.find(f'.//table-wrap[@id="{table}"]').iter('tr')):
            cells=[' '.join(' '.join(x.itertext()).split()) for x in tr]
            label=' '.join(''.join(tr[0].itertext()).split())
            if author=='Cortese' and i>=2:
                groups=cells[1].rstrip('†').split()
                controls=cells[6].split()
            elif author=='Rubia' and len(cells)>3 and re.match(r'^\d+ \(',cells[2]):
                label+=' / '+cells[1]
                groups=[cells[2].split()[0]]
                controls=['']
            elif author=='Ellison-Wright' and 1<=i<=7:
                groups,controls=[cells[3]],[cells[4]]
            elif author=='McGrath' and 3<=i<=26:
                groups,controls=[cells[3]],[cells[6]]
                assert int(cells[1])==int(cells[3])+int(cells[6])
            else:
                continue
            number=int(re.search(r'[\[(](\d+)[\])]',label).group(1))
            pmid=''
            if author in ('Ellison-Wright','McGrath'):
                pmid=refs[number-1].findtext('.//pub-id[@pub-id-type="pmid"]','')
            for j,(a,b) in enumerate(zip(groups,controls,strict=True),1):
                yield (author,number,pmid,label,j,int(a),int(b) if b else '')


def records():
    with LEDGER.open() as stream:
        return list(csv.DictReader(stream))


def totals(data):
    return (len(data),len(set(r['ref'] for r in data)),
            sum(int(r['cases']) for r in data),
            sum(int(r['controls'] or 0) for r in data))


def shared(data):
    def index(author):
        return {r['pmid']:(int(r['cases']),int(r['controls']))
                for r in data if r['review']==author and r['pmid']}
    a,b=index('Ellison-Wright'),index('McGrath')
    return {i:a[i] for i in sorted(a.keys()&b.keys()) if a[i]==b[i]}


if __name__=='__main__':
    if '--extract' in sys.argv:
        rows=list(extract())
        with LEDGER.open('w') as stream:
            out=csv.writer(stream,lineterminator='\n')
            out.writerow('review ref pmid label part cases controls'.split())
            out.writerows(rows)
    data=records()
    for name in TABLES:
        subset=[r for r in data if r['review']==name]
        print(name,'entries, publications, case and control slots',totals(subset))
        if name=='Rubia':
            print('one entry per reference',totals(list({r['ref']:r for r in subset}.values())))
    print('shared primary reports',shared(data))
    print('McGrath control slots after one known repeat',763-24)
    print('Samea modality sum and implied directional remainder',92+6+32,98-57)
