"""Sensitivity to coordinate space and source-level thresholds in published lists."""
import numpy as np
from caudate import fit, studies, load, write
from caudate_extent import components, PEAKS, extent
from cross_inputs import project
from peak_omissions import measure


def convert(point):
    # Invert the SPM MNI-to-Talairach map used in the cross-review comparison.
    def forward(x):
        return np.array(project('', 'spm_tal', x)[1])
    offset = forward(np.zeros(3))
    matrix = np.column_stack([forward(e)-offset for e in np.eye(3)])
    return tuple(np.linalg.solve(matrix, np.array(point)-offset))


def displacements():
    for row in load('cross_inputs'):
        if row['status'] != 'raw Tal label':
            continue
        sign,*xyz = map(float,row['mcgrath'].split())
        transformed = convert(xyz)
        yield dict(study=row['study'],direction=int(sign),x=xyz[0],y=xyz[1],z=xyz[2],
                   mni_x=round(transformed[0],3),mni_y=round(transformed[1],3),
                   mni_z=round(transformed[2],3),mm=round(np.linalg.norm(np.array(transformed)-xyz),3))


def select(f, move=(), strict=False):
    data = []
    for name,n,pts,adj in studies(f):
        key = name.split()[0]
        if strict and key=='Lim':
            pts = pts[:2]
        if key in move:
            pts = [convert(p) for p in pts]
        data.append((name,n,pts,adj))
    return data


def maps():
    scenarios = {6:[('original',()),('Brown',('Brown',)),('Silani',('Silani',)),
                    ('Vinckenbosch',('Vinckenbosch',)),('all three',('Brown','Silani','Vinckenbosch'))],
                 7:[('original',()),('Lim',('Lim',)),('two only',()),('Lim two only',('Lim',))]}
    fitted = {}
    for f,variants in scenarios.items():
        for label,move in variants:
            _,p,center = fit(select(f,move,'two only' in label))
            fitted[f,label] = p
            groups = components(set(map(tuple,np.argwhere(p<.001).tolist())),6)
            kept = [g for g in groups if len(g)>=7]
            for row in measure(p,PEAKS[f]):
                if row['neighbors']==6:
                    yield dict(file=f,scenario=label,clusters=len(kept),**row)
    pairs=[]
    for (f,label),p in fitted.items():
        other = fitted[13-f,'original']
        for cutoff in (.001,.005):
            shared = set(map(tuple,np.argwhere((p<cutoff)&(other<cutoff)).tolist()))
            pairs.append(dict(file=f,scenario=label,p=cutoff,**extent(shared,center,6)))
    for label in ('Lim','Lim two only'):
        for cutoff in (.001,.005):
            shared = set(map(tuple,np.argwhere((fitted[7,label]<cutoff)&
                                               (fitted[6,'all three']<cutoff)).tolist()))
            pairs.append(dict(file='both',scenario=label,p=cutoff,**extent(shared,center,6)))
    write('space_overlap.csv',pairs)


if __name__=='__main__':
    write('space_points.csv',displacements())
    write('space_maps.csv',maps())
