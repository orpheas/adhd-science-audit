"""Recheck Polanczyk et al. 2007, pp. 943–946. No participant-level assumptions."""
from hashlib import sha256
from pathlib import Path
import sys

SHA = '1d053649a84f41d268ac3cbf0d8b1c5010e0fcafddc5292c4c6b671e36be3c2b'
REGIONS = ['Africa','Middle East','Oceania','South America','Asia','North America','Europe']
COUNTS = [4,4,6,9,15,32,32]
P = [.03,.01,.45,.83,.85,.40]


def holm(values):
    out = [0.]*len(values)
    last = 0.
    for i,j in enumerate(sorted(range(len(values)), key=values.__getitem__)):
        last = min(1.,max(last,(len(values)-i)*values[j]))
        out[j] = last
    return out


def checks():
    print('Abstracts, full texts, exclusions, inclusions',6478+2627,239+64,160+41,79+23)
    print('Non-exclusive reasons', sum([44,37,9,16,12,7,33,45,1]))
    for name,rows in [('regions',COUNTS),('sample',[42,60]),('diagnosis',[13,44,36,9]),
                      ('stages',[61,33,8]),('impairment',[44,48]),('informants',[23,6,33,9,15,7])]:
        print(name, sum(rows))
    print('Complete rows with both factors',102-10-9,102-max(10,9))
    print('Six contrasts, adjusted p from printed values',dict(zip([r for r in REGIONS if r!='North America'],holm(P),strict=True)))


def plot(path):
    import fitz
    if sha256(path.read_bytes()).hexdigest()!=SHA:
        raise ValueError('Expected the registered 2007 PDF')
    with fitz.open(path) as doc:
        paths = doc[3].get_drawings()
    # Zero axis and rightmost (20%) grid line in PDF points.
    def percent(x):
        return 20*(x-408.482)/(548.9-408.482)
    bars = sorted((v['rect'].y0,v['rect'].x0,v['rect'].x1)
                  for v in paths if v['type']=='s' and 100<v['rect'].y0<275
                  and v['rect'].x0>408 and 2<v['rect'].height<3)
    labels = ['Male','Female','Children','Adolescents',*REGIONS,'Worldwide']
    for label,(_,x0,x1) in zip(labels,bars,strict=True):
        yield label,percent(x0),percent((x0+x1)/2),percent(x1)


if __name__ == '__main__':
    checks()
    if len(sys.argv)>1:
        for label,lo,mid,hi in plot(Path(sys.argv[1])):
            print(f'{label:16} {lo:6.2f} {mid:6.2f} {hi:6.2f}')
