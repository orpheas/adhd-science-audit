"""One reviewed downstream use of each historically ranked source."""
from collections import Counter
import csv
from fulltext_scope import FULL
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path(__file__).parent
LABELS={'Fits':'Consistent','Scope':'Scope matters','Open':'Unresolved','Mismatch':'Citation mismatch'}


def rows(name):
    with (ROOT/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


def reviewed():
    source=rows('hundred_sources')
    selected=rows('citation_selection')
    notes=(ROOT/'citation_checks.txt').read_text().splitlines()
    result={}
    source=[s for s in source if s['rank'] in FULL]
    selected=[c for c in selected if c['rank'] in FULL]
    for s,c,line in zip(source,selected,notes,strict=True):
        rank,status,note=line.split('|')
        assert rank==s['rank']==c['rank']
        result[s['pmid']]=dict(**s,**{k:c[k] for k in ('citing_pmc','paragraph','rid')},
                               label=LABELS[status],note=note)
    assert len(result)==len(FULL)
    return result


def verify_archive():
    files={r['pmc']:r['source_file'] for r in rows('coverage')}
    for pmid,r in reviewed().items():
        pmc=r['citing_pmc']
        root=ET.parse(ROOT/'cache'/pmc/files[pmc])
        p=root.findall('./body//p')[int(r['paragraph'])-1]
        assert any(x.get('rid')==r['rid'] for x in p.iter('xref')), r
        targets={ref.findtext(".//pub-id[@pub-id-type='pmid']") for ref in root.findall('.//ref-list/ref')
                 if ref.get('id') in r['rid'].split()}
        assert pmid in targets,r


def report():
    data=list(reviewed().values())
    counts=Counter(r['label'] for r in data)
    text=['# Full-text citation checks in the historical top 100','',
          'One citation per eligible full-text original was checked across '+str(len({r['citing_pmc'] for r in data}))+' later papers. Five passages differ from the source. These findings concern what the later authors wrote. They do not by themselves undermine the cited studies or the main results of the citing papers.','',
          '**The largest changes in meaning** involve a prevalence difference treated as an absolute rate (14), symptom-triggered evaluation recast as universal screening (17), a confidence interval excluding its own estimate (18), a medication change assigned to the wrong age range (46), and outcomes counted as studies (83).','',
          '## What was checked','',
          'From [5,565 linked paragraphs](hundred_trace.csv) we prioritized explicit author attribution, numerical statements, single references and reporting verbs. We reviewed the selected claim against the [original evidence available for that rank](TOP_100.md). The sample deliberately favors specific claims. Do not extrapolate a citation error rate from it. Grouped references may support different parts of a sentence.','',
          'Only references with both full texts qualify. The [selection file](citation_selection.csv) identifies the paragraph (one-based body paragraph order in archived PMC XML) and reference ID. The links go to the corresponding reference in the citing article. The notes paraphrase the issue and do not reproduce the source paragraph.','',
          ' · '.join(f'**{label}** {counts[label]}' for label in LABELS.values()),'',
          'Consistent means the checked point agrees. Scope matters identifies a condition or limit on interpretation. Unresolved means the accessible evidence does not settle the point. Citation mismatch marks a specific discrepancy.','',
          '| Rank | Original evidence | Later article and paragraph | Assessment | What the comparison shows |',
          '|---:|---|---|---|---|']
    for r in data:
        pmc=r['citing_pmc']
        text.append(f"| {r['rank']} | [{r['scope']}]({r['source']}) | [{pmc} ¶{r['paragraph']}](https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/#{r['rid']}) | {r['label']} | {r['note']} |")
    return '\n'.join(text)+'\n'


if __name__=='__main__':
    import sys
    if '--verify-archive' in sys.argv:
        verify_archive()
    (ROOT/'CITATION_REVIEW.md').write_text(report())
