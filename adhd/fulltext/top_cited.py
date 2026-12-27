"""Recalculate selected claims for the first 14 papers in the historical index."""
from scipy.stats import chi2
from caudate import write, load


def calculations():
    papers = load('impact')[:14]

    def row(rank, source, check, value, unit):
        return dict(rank=rank, pmid=papers[rank-1]['pmid'], source=source,
                    check=check, value=round(value,6), unit=unit)

    # Kessler Table 1. Keep the rounded weights as printed (sum 99.9%).
    for low in (0,.5,1):
        estimate = sum(w*p/100 for w,p in zip([85.8,7.5,4,2.6],[low,7.3,36.6,84.8]))
        yield row(3,'PMC2859678 T1',f'Weighted approximation if lowest stratum={low}%',
                  estimate,'percent')
    yield row(3,'PMC2859678 T1','Reappraisal fraction',154/3199*100,'percent')
    for informant,only,full in [('parent',8.8,6.1),('teacher',13.3,7.1)]:
        yield row(11,'PMC3441936 Tab1',informant+' symptom-only minus full',only-full,'points')
    scans = [223+223,111+119,59+59,15+15]
    yield row(13,'PMC2148343 T2','Total scans',sum(scans),'scans')
    yield row(13,'PMC2148343 T2','One scan only',100*(scans[0]-scans[1])/scans[0],'percent')
    for df in (1,6):
        yield row(14,'PMC4817588 T2',f'Geography LRT 13.01 with df={df}',chi2.sf(13.01,df),'p')
    yield row(14,'PMC4817588 T2','Symmetric upper endpoint from 3.32 and 1.50',2*3.32-1.50,'points')
    for label,v in [('lower',-.16),('estimate',.02),('upper',.20)]:
        yield row(14,'PMC4817588 T2',f'Publication decade {label}',10*v,'points')


def loci():
    import xml.etree.ElementTree as ET
    from imaging_inputs import ROOT
    table = ET.parse(ROOT/'cache/PMC6481311/PMC6481311.1.xml').find(".//table-wrap[@id='T1']")
    for tr in table.iter('tr'):
        cells = [''.join(cell.itertext()).strip() for cell in tr.findall('td')]
        if not cells:
            continue
        odds = float(cells[-2])
        p = float(cells[-1].replace(' × 10−','e-'))
        yield dict(locus=cells[0],variant=cells[3],printed_or=odds,
                   risk_or=round(max(odds,1/odds),6),p=p,below_5e_8=p<5e-8)


if __name__=='__main__':
    write('top_cited_checks.csv',sorted(calculations(),key=lambda x:x['rank']))
    write('top_cited_loci.csv',loci())
