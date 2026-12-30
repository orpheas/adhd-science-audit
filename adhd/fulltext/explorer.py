"""Build a self-contained, searchable local inspection report."""
import json
import re
import html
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
from citation_review import reviewed
citation_checks=reviewed()
for check in citation_checks.values():
    if check['label']=='Citation mismatch':
        papers[check['citing_pmc']]['citationIssue']=check
payload=json.dumps(list(papers.values()),ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')

# Keep the historical publication index and NICE contrasts separate. A study
# label is not a unique identifier and a plot can contain many comparisons.
import csv
archive={r['pmid']:r for r in read('history')}
notes=json.loads(Path('context.json').read_text())
insights=json.loads(Path('impact_notes.json').read_text())
from hundred import reviews as hundred_reviews
from fulltext_scope import FULL
for key,check in citation_checks.items():
    archive[key]['citationCheck']=check
for key,review in hundred_reviews().items():
    archive[key]['deepReview']=review
for row in read('impact'):
    key=row['pmid']
    archive[key].update(rank=int(row['rank']),citations=int(row['citations']))
    if key in insights:
        archive[key]['insight']=insights[key]
for row in read('reference_flags'):
    archive[row['pmid']].setdefault('refs',[]).append([row[k] for k in ('pmc','reason','year','title')])
for row in read('older_coverage'):
    p=archive[row['pmid']]
    p.update(row)
    p.pop('sha256',None)
    p['note']=notes.get(row['pmid'],'')
for row in read('linked'):
    if not row['linked_pmid']:
        archive[row['pmid']].setdefault('references',[]).append(row['reference'])
ranges={(r['pmid'],r['location'],r['printed']):r for r in read('thresholds')}
for row in read('older_checks'):
    p=archive[row['pmid']]
    result=row['status']
    if row['metric'].startswith('p:'):
        result+=' · recalculated p = '+row['estimate_or_recomputed_p']
    t=ranges.get((row['pmid'],row['location'],row['printed']))
    if t:
        p['cross']=True
        result='review · 0.05 crossing · unadjusted p range '+t['p_min']+' to '+t['p_max']
    p.setdefault('historical_tests',[]).append([row['location'],row['printed'],result])
for record in read('extended_evidence'):
    if record['review_section']:
        p=archive[record['pmid']]
        assert p['rank']==int(record['rank'])>100
        p.update(extendedURL=record['full_text'],checkedSection=record['review_section'])
for p in archive.values():
    if p.get('rank',201)<=100:
        evidence=FULL.get(str(p['rank']))
        p['pending']=evidence is None
        p['source']='Full text pending' if not evidence else 'Full text'
        for field in ('historical_tests','cross','refs','note','insight','references'):
            p.pop(field,None)
        if evidence:
            p['checkedSection']=evidence['section']
    tests=p.get('historical_tests',[])
    tests.sort(key=lambda t:not t[2].startswith('review'))
    p['flags']=sum(t[2].startswith('review') for t in tests)
pooled={r['figure']:dict(r,omissions=[]) for r in read('pooled')}
for r in read('models'):
    pooled[r['figure']]['comparison']=r
for r in read('sensitivity'):
    pooled[r['figure']]['omissions'].append(r)
parts=read('forest')+read('binary')
for p in pooled.values():
    p['parts']=[r for r in parts if r['figure']==p['figure']]
plots=list(pooled.values())+parts
extra=json.dumps([list(archive.values()),plots],ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
# Render the six paired review summaries from the maintained audit report.
report=Path('../reviews/README.md').read_text().split('## What the reviews found')[1].split('## What the numerical')[0]
summaries=[]
for section in report.split('### ')[1:]:
    title,body=section.strip().split('\n',1)
    body=html.escape(body.strip()).replace('**','')
    body=re.sub(r'\[([^\]]+)\]\((https://pubmed.ncbi.nlm.nih.gov/\d+/)\)',r'<a href="\2" target="_blank" rel="noopener">\1</a>',body)
    summaries.append('<details><summary>'+html.escape(title)+'</summary><p>'+body.replace('\n\n','</p><p>')+'</p></details>')
assert len(summaries)==6
with Path('../reviews/papers.csv').open() as stream:
    reviews={r['pmid']:dict(r,historical_tests=[],flags=0) for r in csv.DictReader(stream)}
with Path('../reviews/intervals.csv').open() as stream:
    for row in csv.DictReader(stream):
        paper=reviews[row['pmid']]
        flag=row['inside']=='0'
        paper['flags']+=int(flag)
        paper['historical_tests'].append(['abstract',row['match'],'review' if flag else 'inside'])
review_data=json.dumps(list(reviews.values())[::-1],ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
from imaging_report import render_images
from inflammation_index import records as inflammation_records
Path('explorer.html').write_text(Path('template.html').read_text()
    .replace('/*INFLAMMATION*/', json.dumps(inflammation_records()))
    .replace('<!--IMAGE_REPORT-->',render_images())
    .replace('/*FINDINGS*/',Path('findings.js').read_text())
    .replace('<!--SUMMARIES-->',''.join(summaries)).replace('/*REVIEWS*/',review_data)
    .replace('/*DATA*/',payload).replace('/*OLDER*/',extra))
