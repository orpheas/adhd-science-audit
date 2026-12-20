"""Generate coverage counts from the frozen audit ledgers."""
from pathlib import Path
import csv
from collections import Counter


def read(name):
    with Path(__file__).with_name(name+'.csv').open() as stream:
        return list(csv.DictReader(stream))


def count(rows):
    return len(rows),len({r['pmc'] for r in rows})


def summary():
    sample=read('sample')
    papers=read('coverage')
    included=[r for r in papers if r['status']=='ok']
    ids={r['pmc'] for r in included}
    print('Sample',len(sample),'Status',dict(Counter(r['status'] for r in papers)))
    print('Included by year',dict(Counter(r['year'] for r in sample if r['pmc'] in ids)))
    print('Europe PMC fallback in analysis',sum(r['source_file']=='europe.xml' for r in included))
    print('Included with erratum links',sum('Erratum in' in r['linked_notices'] and r['pmc'] in ids for r in read('notices')))
    for name in ['tables','figures','checks']:
        print(name,sum(int(r[name]) for r in included),'in',sum(int(r[name])>0 for r in included),'papers')
    for name in ['funding_marker','funding_sources','conflict_marker','funding_name_hits']:
        print(name,sum(r[name] not in ('','0') for r in included))
    print('Pairs below are counts of items and distinct papers')
    checks=read('checks')
    for name,group in [('Table CI',[r for r in checks if r['location'].startswith('table')]),
                       ('Prose CI',[r for r in checks if r['location'].startswith('paragraph') and not r['metric'].startswith('p:')]),
                       ('P values',[r for r in checks if r['metric'].startswith('p:')])]:
        print(name,count(group),'review',count([r for r in group if r['status']=='review']))
    print('Possible one-tail',count([r for r in checks if r['status']=='possible one-tail']))
    odds=read('odds')
    print('Odds',count(odds),'review',count([r for r in odds if r['compatible']=='0']))
    inventory=read('assets')
    files=read('asset_checks')
    for kind in ('figure','supplement'):
        subset=[r for r in files if r['kind']==kind]
        ok=[r for r in subset if r['status']=='ok']
        print(kind,'listed',count([r for r in inventory if r['kind']==kind]),'selected',count(subset),'read',count(ok))
        field='rgba_sha256' if kind=='figure' else 'sha256'
        print('Repeated hash groups',sum(v>1 for v in Counter(r[field] for r in ok).values()))
        if kind=='supplement':
            for field in ('rows','repeat_rows','error_cells','formulas'):
                print(field,sum(int(r[field]) for r in ok),'in',sum(int(r[field])>0 for r in ok),'files')


if __name__=='__main__':
    summary()
