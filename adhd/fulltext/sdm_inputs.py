"""Audit signed values and experiment counts in Liloia et al. Table S1."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import zipfile
from scipy.stats import t
from caudate import write

# Table S1 pp. 3–5. Experiment stems follow the accompanying archive.
# Format: name, number of reductions, number of increases.
TABLE = {
    'ADHD': """Ahrendts 2 0
Bonath 12 0
Bralten 5 0
Brieber 9 6
Carmona 17 0
He 4 0
Iannaccone 3 2
Johnston 12 0
Kappel_adults 4 0
Kappel_children 1 4
Kaya 0 7
Kobel 1 0
Kumar 4 0
Lim 6 0
McAlonan 8 0
Montes 2 0
Moreno 3 1
Overmeyer 9 0
Roman 2 0
Sasayama 14 0
VanWingen 2 2
Villemonteix_unmed 2 0
Villemonteix_med 2 0
Yang 6 0""",
    'Dyslexia': """Brambati 9 0
Brown 8 0
Eckert 5 1
Evans_admen 2 0
Evans_adwomen 2 0
Evans_childboys 1 0
Evans_childgirls 3 0
Hoeft 6 0
Jednorog 1 0
Kronbichler 11 8
Liu 8 0
Silani 1 1
Siok 3 0
Steinbrink 2 0
Tamboer 8 3
Vinckenbosch 1 1
Xia 3 0
Yang 7 3"""
}


def archive_data(path):
    data = {}
    with zipfile.ZipFile(path) as z:
        for path in z.namelist():
            if path.startswith('Supplementary_Materials_Data/') and path.endswith('.txt'):
                _,folder,file = path.split('/')
                rows = [tuple(map(float,line.split(','))) for line in z.read(path).decode().splitlines()
                        if line.strip()]
                if rows:
                    key = (folder.split('_')[0],file.split('.')[0])
                    assert key not in data and all(len(r)==4 and r[3] for r in rows)
                    data[key] = rows
    return data


def counts(data):
    remaining = data.copy()
    for group,table in TABLE.items():
        for line in table.splitlines():
            name,neg,pos = line.split()
            values = [r[3] for r in remaining.pop((group,name))]
            yield dict(group=group,study=name,table_down=int(neg),table_up=int(pos),
                       file_down=sum(v<0 for v in values),file_up=sum(v>0 for v in values),
                       unique_magnitudes=len(set(map(abs,values))))
    assert not remaining


def lim_rows(path):
    table = ET.parse(path).find(".//table-wrap[@id='pone-0063660-t003']")
    assert 'Talairach Coordinates' in ''.join(table.itertext())
    for row in table.findall('.//tbody/tr'):
        cells = row.findall('td')
        xyz = ''.join(cells[2].itertext()).replace('−','-')
        yield tuple(map(int,xyz.split(';'))), ''.join(cells[4].itertext()).strip(), cells[0].find('bold') is not None


def comparisons(data, lim):
    for group,name,df in [('ADHD','Lim',56),('ADHD','Roman',81),('Dyslexia','Tamboer',92)]:
        for x,y,z,value in data[group,name]:
            if name=='Lim':
                p,corrected = lim[x,y,z]
                source = 'cluster p' if not p.startswith('<') else 'cluster bound'
            else:
                p,corrected = '<0.05',name=='Roman'
                source = 'reporting threshold'
            estimated = t.isf(float(p.lstrip('<')),df)
            yield dict(study=name,x=x,y=y,z=z,archive_t=value,source=source,p=p,
                       corrected=corrected,assumed_df=df,one_tail_t=round(estimated,5),
                       absolute_gap=round(abs(abs(value)-estimated),5))


if __name__=='__main__':
    data = archive_data(Path(sys.argv[1]))
    lim = {xyz:(p,corrected) for xyz,p,corrected in lim_rows(sys.argv[2])}
    write('sdm_counts.csv',counts(data))
    write('sdm_values.csv',comparisons(data,lim))
