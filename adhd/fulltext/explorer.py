"""Build a self-contained, searchable local inspection report."""
import json
from pathlib import Path
from report import read

papers={r['pmc']:dict(r,tests=[],files=[]) for r in read('sample')}
for name in ['coverage','notices']:
    for r in read(name):
        papers[r['pmc']].update(r)
for r in read('checks'):
    papers[r['pmc']]['tests'].append([r['location'],r['metric'],r['printed'],
        r['estimate_or_recomputed_p'] if r['metric'].startswith('p:') else '',r['status']])
for r in read('odds'):
    papers[r['pmc']]['tests'].append(['table '+r['table']+' row '+r['row'],'exp(B)',
        'B = '+r['coefficient']+', OR = '+r['printed_OR'],r['exp_B'],'compatible' if r['compatible']=='1' else 'review'])
for r in read('asset_checks'):
    papers[r['pmc']]['files'].append(' · '.join([r['kind'],r['file'],r['status']]))
for p in papers.values():
    p['tests'].sort(key=lambda t:t[-1]!='review')
    p['flags']=sum(t[-1]=='review' for t in p['tests'])
payload=json.dumps(list(papers.values()),ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')

# Keep the historical publication index and NICE contrasts separate. A study
# label is not a unique identifier and a plot can contain many comparisons.
import csv
archive={r['pmid']:r for r in read('history')}
with Path('../reviews/papers.csv').open() as stream:
    for row in csv.DictReader(stream):
        if row['pmid'] in archive and int(row['year'])<2020:
            archive[row['pmid']].update(notices=row['notices'],abstract=row['abstract'])
with Path('../reviews/intervals.csv').open() as stream:
    for row in csv.DictReader(stream):
        p=archive.get(row['pmid'])
        if p and p.get('abstract')=='1':
            p.setdefault('intervals',[]).append([row['match'],row['inside']])
for row in read('older_coverage'):
    p=archive[row['pmid']]
    p.update(row)
    p.pop('intervals',None)
for row in read('older_checks'):
    p=archive[row['pmid']]
    result=row['status']
    if row['metric'].startswith('p:'):
        result+=' · recalculated p = '+row['estimate_or_recomputed_p']
    p.setdefault('historical_tests',[]).append([row['location'],row['printed'],result])
for p in archive.values():
    if p.get('intervals'):
        p['historical_tests']=[['abstract',raw,'inside' if inside=='1' else 'review'] for raw,inside in p.pop('intervals')]
    if 'source' not in p:
        p['source']='abstract' if p.get('abstract')=='1' else 'citation'
extra=json.dumps([list(archive.values()),read('forest')],ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
Path('explorer.html').write_text(Path('template.html').read_text()
    .replace('/*DATA*/',payload).replace('/*OLDER*/',extra))
