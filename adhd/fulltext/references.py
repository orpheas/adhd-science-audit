"""Cross-check the historical index against individual structured citations."""
import csv
import re
from collections import defaultdict
from history import citations, ET, Path, read

def words(title):
    return set(re.findall(r'\w+',title.casefold()))

def compare(base, year, title):
    a,b=words(base['title']),words(title)
    reasons=[]
    if len(a & b)*2<len(a | b):
        reasons.append('title overlap below 50%')
    if abs(int(base['year'])-int(year))>1:
        reasons.append('year gap over one')
    return ', '.join(reasons)

def main():
    archive={r['pmid']:r for r in read('history')}
    seen=defaultdict(set)
    with open('reference_flags.csv','w') as stream:
        out=csv.writer(stream,lineterminator='\n')
        out.writerow('pmid pmc reason year title'.split())
        for paper in read('coverage'):
            if paper['status']!='ok':
                continue
            root=ET.parse(Path('cache')/paper['pmc']/paper['source_file'])
            for key,year,title,*_ in citations(root):
                seen[key].add(paper['pmc'])
                reason=compare(archive[key],year,title)
                if reason:
                    out.writerow([key,paper['pmc'],reason,year,title])
    assert seen=={k:set(r['sources'].split()) for k,r in archive.items()}
    print(len(seen),sum(len(s) for s in seen.values()),sum(len(s)>1 for s in seen.values()))

if __name__=='__main__':
    main()
