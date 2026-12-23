"""Trace and remove individual inputs at the reported right caudate peak."""
import sys
import xml.etree.ElementTree as ET
import numpy as np
from caudate import PEAK, continuous, studies, fit, write, blocks, ROOT
from caudate_extent import extent

TARGETS = {6: ('Tamboer et al. 2015', (10,14,8)), 7: ('Yang et al. 2007', (10,12,7))}


def check_table(path):
    table = ET.parse(path).find(".//table-wrap[@id='Tab2']")
    assert 'not significant' in ''.join(table.find('caption').itertext())
    coords = []
    for row in table.iter('tr'):
        cells = [''.join(c.itertext()).strip().replace('−','-') for c in row]
        if len(cells)==5:
            coords.append(tuple(map(int,cells[1:4])))
    assert len(coords)==11
    for f,expected in [(5,coords[:3]),(6,coords[3:])]:
        src = next((ROOT/'cache/PMC6873566').glob(f'*MOESM{f}_ESM.txt'))
        (n,points), = [(n,p) for label,n,p in blocks(src) if 'Tamboer' in label]
        assert n==37 and list(map(tuple,points))==expected
    print('Matched all 11 coordinates in both directions.')


def drop_focus(f):
    name,xyz = TARGETS[f]
    data = studies(f)
    result = [(s,n,[p for p in pts if s!=name or p!=xyz],v) for s,n,pts,v in data]
    assert sum(len(a[2])-len(b[2]) for a,b in zip(data,result))==1
    assert all(r[2] for r in result)
    return result


def results():
    full = {f:fit(studies(f)) for f in TARGETS}
    for f in TARGETS:
        ref = full[13-f][1]
        base = continuous(studies(f),np.array([PEAK]))[0]
        for label,data in [('all',studies(f)),('omit one focus',drop_focus(f))]:
            _,p,center = full[f] if label=='all' else fit(data)
            value = continuous(data,np.array([PEAK]))[0]
            common = set(map(tuple,np.argwhere((p<.005)&(ref<.005)).tolist()))
            yield dict(file=f,scenario=label,blocks=len(data),foci=sum(len(r[2]) for r in data),
                       score=value,percent_drop=100*(1-value/base),peak_p=p[center],
                       **extent(common,center,6))


if __name__=='__main__':
    if len(sys.argv)>1:
        check_table(sys.argv[1])
    write('caudate_focus.csv',results())
