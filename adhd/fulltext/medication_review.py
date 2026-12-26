"""Crosswalk the fNIRS review and check possible paired-test denominators."""
import re
from xml.etree import ElementTree as ET
from caudate import ROOT, write
from diagnostic_checks import table

# Primary reports, manually checked against abstracts and participant sections.
# PMID keyed by (drug, task, ADHD sample, comparison sample).
SOURCES = {
    ('MPH','Go/No-Go',16,16): '24179746',
    ('ATX','Go/No-Go',16,16): '25379431',
    ('MPH','Oddball',22,22): '26157971',
    ('ATX','Oddball',15,15): '26157979',
}


def review():
    root=ET.parse(ROOT/'cache/PMC10078617/PMC10078617.1.xml')
    refs={}
    for ref in root.iter('ref'):
        text=''.join(ref.itertext())
        m=re.match(r'(Monden|Nagashima).*?\((201[24][abc])\)',text)
        if m:
            refs[m[1]+' '+m[2]]=ref.findtext('.//pub-id[@pub-id-type="pmid"]')
    meds={r[0].rstrip(')'):r for r in table(10078617,'T2')[2:] if r[0]}
    for study,count,age,sex,controls,comorbid in table(10078617,'T1')[2:]:
        med=meds[study.rstrip(')')]
        n=0 if controls=='None' else int(controls.split()[0])
        key=study.replace(' et al. (',' ').rstrip(')')
        source=SOURCES.get((med[1],med[-1],int(count),n),'') if key in refs else ''
        yield dict(study=study,adhd_arm=int(count),comparison_n=n,review_label=controls.split()[-1],
                   medication=med[1],task=med[-1],reference_pmid=refs.get(key,''),
                   matched_pmid=source,verified_comparator='healthy controls' if source else '')


def exact(n,w):
    """Two-sided signed-rank probability for untied nonzero differences."""
    total=n*(n+1)//2
    if w>total:
        return None
    counts=[1]+[0]*total
    for rank in range(1,n+1):
        for i in range(total,rank-1,-1):
            counts[i]+=counts[i-rank]
    return min(1.,2*sum(counts[:min(w,total-w)+1])/2**n)


def paired():
    for region,_,_,stat,p in table(8623097,'children-08-01008-t002')[-4:]:
        w=int(float(stat.split()[0]))
        for n in range(1,25):
            value=exact(n,w)
            if value is not None:
                yield dict(region=region,W=w,printed=p,nonzero_pairs=n,exact_p=value,
                           fits=abs(value-float(p))<.0005)


if __name__=='__main__':
    write('medication_review.csv',review())
    write('grazioli_pairs.csv',paired())
