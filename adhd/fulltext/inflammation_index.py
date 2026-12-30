"""Combine the two full-text audits into the explorer's inflammation view."""
import csv
import re
from pathlib import Path

# Keep the three detailed case reviews first.
HEADLINES = {
    '41062488': ('risk', 'Three reported microglial sites are missing from the downloaded results.'),
    '33936305': ('risk', 'Both groups’ mean TNF-α levels fall below their reported minimums.'),
    '34413283': ('risk', 'Blood TNF-α gives p ≈ 0.044, versus 0.004 in the text. Dropping any one study removes statistical significance.'),
    '30350094': ('verify', 'Two immune marker tests disagree with their printed p values.'),
    '37511467': ('verify', 'Higher TNF-α was reported, but the variability labels need checking.'),
    '35887652': ('verify', 'The reported test details need clarification. The overall TNF-α comparison remains inconclusive.'),
    '35935444': ('verify', 'Higher TNF-α during pregnancy has different p values in the text and table.'),
    '31103523': ('context', 'The proposed inflammatory pathway remains a hypothesis.'),
    '29170646': ('context', 'Two reports share participants and the subgroup counts need correction.'),
    '33114154': ('context', 'Human blood measures provide only indirect evidence about brain inflammation.'),
    '20509936': ('context', 'Serum S100B showed no clear group difference.'),
    '20534153': ('context', 'Symptom analyses reused the earlier Oades sample.'),
    '34680430': ('context', 'Stress and anxiety complicate interpretation of inflammatory markers.'),
    '28405874': ('context', '49 of 945 overlapping comparisons reached nominal significance.'),
    '35197458': ('context', 'TNF-α was lower, but the groups differed in age.'),
    '32707260': ('context', 'Prenatal markers predicted symptom ratings in a small follow-up sample.'),
    '26542774': ('context', 'Several metabolites differed while the kynurenine ratio was similar.'),
    '30737597': ('context', 'Rat brain staining assessed dopamine structures, leaving microglial activation unresolved.'),
    '32098021': ('context', 'Clinical benefit through reduced brain inflammation remains unproven.'),
    '31745072': ('context', 'EPA showed no clear effect on the blood inflammation marker hs-CRP.'),
    '32256407': ('context', 'TNF-α declined similarly with probiotic and placebo.'),
    '31312974': ('context', 'Early pregnancy CRP showed no clear association with offspring ADHD.'),
}

SPECIAL = {
    '41062488': ('Meijer M', '2025', '10.1038/s41598-025-18724-1',
                 'Table 2 shows a negative false discovery rate for DGAT1. The publisher and PMC copies of supplement 7 match, but neither contains the three reported sites. A damaged export could explain the missing rows. This human brain tissue study measured DNA methylation and cannot establish active inflammation.'),
    '33936305': ('Elsadek AE', '2020', '10.4103/jpn.jpn_1_20',
                 'Table 2 reports means of 1.13 and 1.18 pg/mL against minimums of 1.14 and 1.48. Both groups’ quartiles also conflict with their medians. Exclude these TNF-α summaries from pooling pending clarification. Only the full-text XML was available.'),
    '34413283': ('Chang JP', '2021', '10.1038/s41398-021-01550-0',
                 'Figure 3 gives Z = 2.01 across three studies. Recalculation from 257 participants gives g = 0.324 (95% CI 0.008 to 0.639). Each omission leaves the same direction but a confidence interval crossing zero. Confidence in this blood marker is weaker than the abstract suggests.'),
}
DOIS = {'31745072':'10.1038/s41398-019-0633-0', '32256407':'10.3389/fpsyt.2020.00181',
        '31312974':'10.1007/s00787-019-01372-y', '35887652':'10.3390/jpm12071155',
        '35935444':'10.3389/fpsyt.2022.855265'}


def records():
    papers = {}
    for manifest, report in [('inflammation_sources.csv','NEUROINFLAMMATION.md'),
                             ('inflammation_extension.csv','INFLAMMATION_FOLLOWUP.md')]:
        table = [line for line in Path(report).read_text().splitlines() if line.startswith('| [')]
        with open(manifest) as stream:
            for r in csv.DictReader(stream):
                if r.get('status','full text') != 'full text' or r.get('kind','article') != 'article':
                    continue
                key = r['pmid']
                pmc = re.search(r'PMC\d+', r['url'])
                url = f'https://pmc.ncbi.nlm.nih.gov/articles/{pmc.group()}/' if pmc else r['url']
                if key in SPECIAL:
                    author, year, doi, detail = SPECIAL[key]
                else:
                    line, = [line for line in table if '('+url+')' in line]
                    author, year = line.split('[')[1].split(']')[0].split(',')[0].rsplit(' ',1)
                    author = r.get('first_author',author)
                    doi = r.get('doi') or DOIS[key]
                    detail = line.split('|')[2].strip().replace('**','')
                papers[key] = dict(pmid=key, author=author, year=year, doi=doi, url=url,
                                   title=re.sub('<[^>]+>', '', r['title']), citations=int(r['citations']),
                                   report=report, finding=[*HEADLINES[key], detail])
    assert papers.keys() == HEADLINES.keys()
    return [papers[k] for k in HEADLINES]
