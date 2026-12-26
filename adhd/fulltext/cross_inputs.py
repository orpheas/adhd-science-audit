from caudate import ROOT,load,blocks
from collections import defaultdict
import zipfile,sys
def read_inputs(path):
    points=defaultdict(list)
    for f in (4,5,6,7):
        meta=[r for r in load('ale_inputs') if r['file']==str(f)]
        src=next((ROOT/'cache/PMC6873566').glob(f'*MOESM{f}_ESM.txt'))
        for r,(label,n,xyz) in zip(meta,blocks(src),strict=True):
            assert r['block']==label
            s=r['source']
            name=s.split(' et al')[0].replace(' ','').split('-')[0]
            if '(' in s:
                group=s.split('(')[1][:-1]
                name+='_'+{'male adults':'admen','female adults':'adwomen','male children':'childboys','female children':'childgirls','med naïve group':'unmed','med group':'med'}.get(group,group)
            key=('ADHD' if f in (4,7) else 'Dyslexia',name)
            points[key].extend((1 if f<6 else -1,*pt) for pt in xyz)
    with zipfile.ZipFile(path) as archive:
        for path in archive.namelist():
            if not path.startswith('Supplementary_Materials_Data/') or not path.endswith('.txt'):
                continue
            _,folder,filename=path.split('/')
            name,space,_=filename.split('.')
            key=(folder.split('_')[0],name)
            new=[]
            for line in archive.read(path).decode().strip().splitlines():
                x,y,z,t=map(float,line.split(','))
                assert t
                new.append((1 if t>0 else -1,x,y,z))
            yield key,space,points.pop(key,[]),new
    assert not points


def project(name,space,xyz):
    if not space.endswith('_tal'):
        return 'raw',xyz
    if name.startswith('Evans'):
        x,y,z=xyz
        return 'Brett',(.99*x,.9688*y+(.046 if z>=0 else .042)*z,-.0485*y+(.9189 if z>=0 else .839)*z)
    if space=='other_tal':
        matrix=[[.9357,.0029,-.0072,-1.0423],[-.0065,.9396,-.0726,-1.3940],[.0103,.0752,.8967,3.6475]]
    else:
        matrix=[[.9254,.0024,-.0118,-1.0207],[-.0048,.9316,-.0871,-1.7667],[.0152,.0883,.8924,4.0926]]
    return 'Lancaster',tuple(sum(v*w for v,w in zip(row,(*xyz,1))) for row in matrix)


def compare(path):
    import math
    for (group,name),space,old,new in read_inputs(path):
        remaining=list(new)
        def record(status,first=(),second=(),error=''):
            return dict(group=group,study=name,space=space,status=status,
                        mcgrath=' '.join(map(str,first)),liloia=' '.join(map(str,second)),
                        residual_mm=error)
        if not old and not new:
            yield record('no peaks')
        unmatched=[]
        for pt in old:
            if pt in remaining:
                remaining.remove(pt)
                yield record('raw Tal label' if space.endswith('_tal') else 'raw',pt,pt)
            else:
                unmatched.append(pt)
        for pt in unmatched:
            method,expected=project(name,space,pt[1:])
            options=[(math.dist(expected,q[1:]),q) for q in remaining if q[0]==pt[0]]
            if options:
                distance,q=min(options)
                remaining.remove(q)
                yield record(method if distance<=.02 else 'different',pt,q,round(distance,4))
            else:
                yield record('earlier only',pt)
        for q in remaining:
            yield record('later only',(),q)


if __name__=='__main__':
    from caudate import write
    write('cross_inputs.csv',compare(sys.argv[1]))
