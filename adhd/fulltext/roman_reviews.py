"""Check Table 1 male percentages in two ADHD imaging meta-analyses."""
from pathlib import Path
import re
import zipfile
import sys
import xml.etree.ElementTree as ET
from caudate import write


def compatible(n,pct):
    # Allow either direction at an exact half percentage point.
    return any(abs(100*k-pct*n)*2<=n for k in range(n+1))


def review_rows(folder):
    for review,pmc,cols in [('Gao','PMC8281314',(2,4)), ('Yu','PMC9853532',(3,6))]:
        root = ET.parse(folder/(pmc+'.romxml'))
        section = None
        for tr in root.find(".//table-wrap[@id='T1']").iter('tr'):
            fields = [' '.join(''.join(i.itertext()).split()) for i in tr]
            if len(fields)==1:
                section = fields[0]
                continue
            if not section or 'in ADHD' not in section:
                continue
            for col,group in zip(cols,['ADHD','controls']):
                value = fields[col]
                match = re.fullmatch(r'(\d+)\s*\((\d+)\)',value)
                status = 'unscored'
                if match:
                    n,pct = map(int,match.groups())
                    status = 'possible' if compatible(n,pct) else 'incompatible'
                yield dict(review=review,pmc=pmc,modality=section.split(' studies')[0].split()[-1],
                           study=fields[0],group=group,printed=value,rounding=status)


def check_zip(path):
    from caudate import studies
    with zipfile.ZipFile(path) as archive:
        for folder,file,f,prefix in [('ADHD','Roman',7,'Roman-'),('Dyslexia','Tamboer',6,'Tamboer')]:
            data = archive.read(f'Supplementary_Materials_Data/{folder}_data/{file}.fsl_mni.txt')
            rows = [list(map(float,line.split(','))) for line in data.decode().splitlines()]
            expected, = [points for name,_,points,_ in studies(f) if name.startswith(prefix)]
            assert [tuple(row[:3]) for row in rows if row[3]<0] == expected
            print(file,len(expected),'reduced gray matter coordinates matched')


if __name__=='__main__':
    check_zip(Path(sys.argv[1])/'dysrom.zip')
    write('roman_reviews.csv', review_rows(Path(sys.argv[1])))
