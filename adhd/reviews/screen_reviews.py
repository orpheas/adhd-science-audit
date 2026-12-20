"""Audit explicitly labelled interval triples in Europe PMC abstracts."""
import csv
import json
import re
from html import unescape
from pathlib import Path

TOPICS = {
    'diagnosis': r'diagnos|screening|rating scale|diagnostic accuracy',
    'neuroscience': r'neuroimag|brain|mri|white matter|electroenceph|\beeg\b|connectivity',
    'genetics': r'genetic|polygenic|genome.wide|heritability|polymorphism',
    'environment': r'environment|smoking|prenatal|pregnan|pollution|exposure|pesticide|heavy metal',
    'behavior': r'parent training|behavio[u]?ral|school.based|psychosocial|psychotherap|\bcbt\b',
    'outcomes': r'long.term|longitudinal|mortality|academic|occupational|employment|follow.up|educational attainment'
}
NUMBER = r'-?(?:\d+\.\d+|\d+|\.\d+)'
TRIPLE = re.compile(
    rf'\b(OR|RR|HR|aOR|aHR|SMD|MD|WMD|Hedges.? g|r|AUC|odds ratio|risk ratio|hazard ratio|standardized mean difference)'
    rf'\s*[=:,]?\s*({NUMBER})\s*[,;(\[]*\s*95\s*%\s*(?:confidence intervals?(?:\s*\[CI\])?|CI)'
    rf'\s*[=:,\[(]*\s*({NUMBER})\s*(?:to|,|-|;)\s*({NUMBER})(?![\deE]|\.\d|\s*%)', re.I)


def extract(abstract):
    text = unescape(re.sub(r'</?[a-zA-Z][^>]*>', ' ', abstract))
    text = ' '.join(text.translate(str.maketrans('−–—·', '---.')).split())
    for match in TRIPLE.finditer(text):
        estimate, low, high = map(float, match.groups()[1:])
        yield [match.group(1), estimate, low, high, int(low <= estimate <= high), match[0]]


def write_csv(name, fields, rows):
    with open(name,'w', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(fields)
        writer.writerows(rows)


def run(records):
    papers, intervals = [], []
    for key, r in sorted(records.items()):
        title = r['title']
        abstract = r.get('abstractText','')
        topics = [name for name, pattern in TOPICS.items() if re.search(pattern,title,re.I)]
        links = r.get('commentCorrectionList',{}).get('commentCorrection',[])
        notices = [x['type']+' '+x.get('id','') for x in links if re.search(
            'erratum|retract|concern|correct', x['type'], re.I)]
        hits = list(extract(abstract))
        intervals.extend([[key]+x for x in hits])
        papers.append([key,r['pubYear'],title,r.get('doi',''),'; '.join(topics),int(bool(abstract)),
                       len(hits),'; '.join(notices),'https://pubmed.ncbi.nlm.nih.gov/'+key+'/'])
    write_csv('papers.csv',['pmid','year','title','doi','topics','abstract','checks','notices','url'],papers)
    write_csv('intervals.csv',['pmid','metric','estimate','low','high','inside','match'],intervals)


if __name__ == '__main__':
    run(json.loads(Path('raw.json').read_text()))
