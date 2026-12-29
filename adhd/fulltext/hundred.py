"""Generate the evidence index and reuse the same adjudications in the explorer."""
from pathlib import Path
from collections import Counter
import json
from report import read
from fulltext_scope import FULL

ROOT = Path(__file__).parent
EXTRA = {
    8: [('Endpoint calculations','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/MTA_PRIMER.md')],
    18: [('Prevalence and follow-up checks','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/MTA_PRIMER.md#rank-18--what-the-2015-primer-actually-reports')],
    2: [('Prevalence plot and regional comparisons','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/POLANCZYK.md')],
    1: [('Model and data checks','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/BARKLEY.md'),
        ('Later impairment study','PMC6204311/#F1'), ('Training comparison','PMC9763728/')],
    6: [('Image and peak checks','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/ZANG_ALFF.md'),
        ('2012 erratum','https://doi.org/10.1016/j.braindev.2012.01.002')],
    15: [('Working memory citation','PMC10466945'),('Variability citation','PMC10749351'),
         ('ABCD mediation analysis','PMC9763105')],
    29: [('Correction record','https://pubmed.ncbi.nlm.nih.gov/32111626/')],
    46: [('Later age claim','PMC9966311/#B72-medicina-59-00338')],
    47: [('Site and age checks','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/ENIGMA.md'),('Corrected appendix','https://ars.els-cdn.com/content/image/1-s2.0-S2215036617300494-mmc1.pdf'),('Age strata','PMC5933934/#T4'),('Correction record','https://pubmed.ncbi.nlm.nih.gov/28506628/')],
    48: [('Figure 4','PMC2745053/#F4')],
    49: [('Page 1783 erratum record','https://doi.org/10.1097/00004583-199712000-00033')],
    55: [('Eight pooled analyses','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/SUBSTANCE.md'),('Original alcohol data','PMC2680082/#T1')],
    83: [('Figure 5','PMC3520745/#F5')],
    90: [('Figure 3','PMC2958516/#F3'),('JAMA correction record','https://doi.org/10.1001/jama.302.13.1420-a')]
}
STATUS = {8:'verify',15:'context',43:'risk',16:'verify',20:'verify',23:'verify',29:'verify',36:'context',45:'risk',46:'verify',47:'risk',48:'verify',
          49:'verify',53:'match',55:'verify',76:'verify',78:'risk',83:'context',90:'risk'}


def reviews():
    sources = read('hundred_sources')
    traces = Counter(r['rank'] for r in read('hundred_trace'))
    result = {}
    for row in (ROOT/'hundred_reviews.txt').read_text().splitlines():
        number,links,headline,analysis = row.split('|')
        if number not in FULL:
            continue
        rank = int(number)
        source = sources[rank-1]
        assert int(source['rank'])==rank
        related = [int(x) for x in links.split(',') if x in FULL]
        extra = [[name, 'https://pmc.ncbi.nlm.nih.gov/articles/'+url if url.startswith('PMC') else url]
                 for name,url in EXTRA.get(rank,[])]
        if rank in (15,27,43,59):
            extra.append(['Publisher checks','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/PUBLISHER.md'])
        if rank in (20,22,32,46,76):
            extra.append(['Tables and calculations','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/COMPARISONS.md'])
        if rank in (36,41):
            extra.append(['Public survey data replication','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/SURVEY_REPLICATION.md'])
        if rank in (4,68,93):
            extra.append(['Screening and survey data','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/SCREENING_SURVEYS.md'])
        if rank in (28,92):
            extra.append(['Prevalence and response time checks','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/PREVALENCE_TIMING.md'])
        if rank in (21,24,34,62):
            extra.append(['Review and figure checks','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/TRAINING_AND_GUIDANCE.md'])
        if rank in (22,46,83):
            extra.append(['Treatment data checks','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/TREATMENT_CHECKS.md'])
        if rank in (53,71):
            extra.append(['Table checks','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/FAMILY_SCREENING.md'])
        if rank in (48,78,90):
            extra.append(['Sensitivity calculations','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/HUNDRED_SENSITIVITY.md'])
        result[source['pmid']] = dict(headline=headline,analysis=analysis,level=STATUS.get(rank,'context'),
             scope=source['scope'],url=source['source'],paragraphs=traces[number],related=related,extra=extra)
    return result


def generate():
    data = reviews()

    papers=read('impact')[:100]
    sources=read('hundred_sources')
    traces=Counter(r['rank'] for r in read('hundred_trace'))
    text=['# The 100 most cited papers in the historical ADHD index','',
          (ROOT/'hundred_intro.md').read_text().strip(),'','## Evidence index','',
          '| Rank | Report | Citations | Original source checked | Linked paragraphs |',
          '|---:|---|---:|---|---:|']
    for i,(p,s) in enumerate(zip(papers,sources,strict=True),1):
        assert p['pmid']==s['pmid'] and p['rank']==s['rank']==str(i)
        if str(i) not in FULL:
            text.append(f"| {i} | [{p['title']}]({s['source']}) | {int(p['citations']):,} | Full text pending | — |")
            continue
        link=('TOP_CITED.md' if i<=14 else '')+'#rank-'+str(i)
        text.append(f"| {i} | [{p['title']}]({link}) | {int(p['citations']):,} | [{s['scope']}]({s['source']}) | {traces[str(i)]} |")
    for p in papers[14:]:
        if p['rank'] not in FULL: continue
        r=data[p['pmid']]
        links=[f"[Rank {j}]({'TOP_CITED.md' if j<=14 else ''}#rank-{j})" for j in r['related']]
        links.extend(f'[{name}]({url})' for name,url in r['extra'])
        text.extend(['',f"## Rank {p['rank']}",'',f"### {p['title']}",'',
            f"[{r['scope']}]({r['url']}) · PMID {p['pmid']} · {int(p['citations']):,} citations",'',
            '**'+r['headline']+'**','','Checked in the original · '+FULL[p['rank']]['section'],
            '',r['analysis'],'' ,('Related evidence · '+' · '.join(links)) if links else ''])
    return '\n'.join(text).rstrip()+'\n'


if __name__=='__main__':
    (ROOT/'TOP_100.md').write_text(generate())
