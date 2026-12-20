"""One row per NCT record. No outcome direction is inferred from p-values."""
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent


def classify(values):
    flags = []
    for value in values:
        match = re.fullmatch(r'([=<>]?)\s*(\d*\.?\d+)', value.strip())
        if not match:
            continue
        op, number = match.groups()
        p = float(number)
        if op == '<' and p <= .05 or op in ('', '=') and p < .05:
            flags.append(True)
        elif op == '>' and p >= .05 or op in ('', '=') and p >= .05:
            flags.append(False)
    if not flags:
        return 'unknown'
    return 'any below .05' if any(flags) else 'none below .05'


def row(record, mentions):
    p = record['protocolSection']
    key = p['identificationModule']['nctId']
    design = p['designModule']
    status = p['statusModule']
    sponsor = p['sponsorCollaboratorsModule']['leadSponsor']
    conditions = ' | '.join(p['conditionsModule']['conditions'])
    drugs = [d['name'] for d in p['armsInterventionsModule']['interventions'] if d['type']=='DRUG']
    assert design['designInfo']['allocation']=='RANDOMIZED' and drugs
    assert status['overallStatus']=='COMPLETED' and design['studyType']=='INTERVENTIONAL'
    purpose = design['designInfo'].get('primaryPurpose','')
    included = purpose == 'TREATMENT' and bool(re.search(
        r'\bADHD\b|attention[ -]+deficit.{0,30}hyper|hyperkinetic disorder', conditions, re.I))
    title = p['identificationModule']['briefTitle']
    broad = included
    included = broad and bool(re.search('ADHD|attention.deficit|hyperkinetic', title, re.I))
    refs = p.get('referencesModule', {}).get('references', [])
    direct = sorted({r['pmid'] for r in refs if r.get('pmid') and r['type']=='RESULT'})
    derived = sorted({r['pmid'] for r in refs if r.get('pmid') and r['type']=='DERIVED'})
    measures = record.get('resultsSection', {}).get('outcomeMeasuresModule', {}).get('outcomeMeasures', [])
    primary = [m for m in measures if m['type']=='PRIMARY']
    tests = [a['pValue'] for m in primary for a in m.get('analyses',[]) if a.get('pValue')]
    completed = status['completionDateStruct']['date']
    first = status['studyFirstPostDateStruct']['date']
    return dict(nct=key, included=int(included), broad=int(broad), purpose=purpose, conditions=conditions,
                title=p['identificationModule']['briefTitle'], drugs=' | '.join(drugs),
                sponsor=sponsor['name'], sponsor_class=sponsor['class'],
                enrollment=design.get('enrollmentInfo',{}).get('count',''),
                ages=' '.join(p.get('eligibilityModule',{}).get('stdAges',[])),
                completed=completed, first_post=first, late_month=int(first[:7]>completed[:7]),
                posted=int(record['hasResults']), result_pmids=' '.join(direct),
                derived_pmids=' '.join(derived), mention_pmids=' '.join(sorted(mentions[key])),
                linked=int(bool(direct or derived or mentions[key])),
                protocol_primary=' | '.join(m['measure'] for m in p.get('outcomesModule',{}).get('primaryOutcomes',[])),
                results_primary=' | '.join(m['title'] for m in primary),
                primary_p=' | '.join(tests), screen=classify(tests))


def summary(rows):
    cohort = [r for r in rows if int(r['included'])]
    print('Group | N | Posted | RESULT PMID | Any link | Neither | First public after completion month')
    for label, group in [('Overall',cohort), *[
            (field+' '+v, [r for r in cohort if r[field]==v])
            for field in ('lead','era','screen','ages') for v in sorted({r[field] for r in cohort})],
            *[(era+' '+lead,[r for r in cohort if r['era']==era and r['lead']==lead])
              for era in sorted({r['era'] for r in cohort}) for lead in ('industry','other')]]:
        print(' | '.join(map(str,[label,len(group),sum(int(r['posted']) for r in group),
            sum(bool(r['result_pmids']) for r in group),sum(int(r['linked']) for r in group),
            sum(not (int(r['posted']) or int(r['linked'])) for r in group),
            sum(int(r['late_month']) for r in group)])))
    print('Added by Europe PMC',sum(bool(r['mention_pmids']) and not (r['result_pmids'] or r['derived_pmids']) for r in cohort))
    print('Posted with primary outcome rows',sum(bool(r['results_primary']) for r in cohort))
    broad = [r for r in rows if int(r['broad'])]
    print('Condition only sensitivity N, posted, linked, neither',len(broad),
          sum(int(r['posted']) for r in broad),sum(int(r['linked']) for r in broad),
          sum(r['posted']==r['linked']=='0' for r in broad))
    print('Excluded',len(rows)-len(cohort))


if __name__ == '__main__':
    if len(sys.argv)>1:
        mentions = json.loads((HERE/'mentions.json').read_text())
        rows = [row(r, mentions) for r in json.loads(Path(sys.argv[1]).read_text())]
        assert len(rows)==len(set(r['nct'] for r in rows))==len(mentions)
        with (HERE/'trials.csv').open('w',newline='') as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
            writer.writeheader()
            writer.writerows(sorted(rows,key=lambda r:r['nct']))
    with (HERE/'trials.csv').open() as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r['lead']='industry' if r['sponsor_class']=='INDUSTRY' else 'other'
        year=int(r['completed'][:4])
        r['era']='2005–09' if year<2010 else '2010–14' if year<2015 else '2015–19' if year<2020 else '2020–23'
    summary(rows)
