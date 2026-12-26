"""Isolate two changes in MNI inputs while holding the ALE method fixed."""
from caudate import fit, studies, write
from caudate_extent import PEAKS, components
import numpy as np


def inputs(kappel, sasayama, omit_moreno=False):
    data = studies(7)
    for i,(name,n,pts,v) in enumerate(data):
        if kappel and name.startswith('Kappel') and pts==[(48,-23,9)]:
            data[i] = name,n,[(41,-27,11)],v
        if sasayama and name.startswith('Sasayama'):
            extra = [pt for bit,pt in [(1,(6,18,-16)),(2,(12,54,-22))] if sasayama & bit]
            data[i] = name,n,pts+extra,v
    return [r for r in data if not (omit_moreno and r[0].startswith("Moreno"))]


def results():
    _,dyslexia,_ = fit(studies(6))
    for k,s,m in [(0,0,0),(1,0,0),(0,1,0),(0,2,0),(0,3,0),(1,3,0),(0,1,1)]:
        _,p,center = fit(inputs(k,s,m))
        for threshold in (.001,.005):
            common = set(map(tuple,np.argwhere((p<threshold)&(dyslexia<threshold)).tolist()))
            overlap = next((len(g) for g in components(common,6) if center in g),0)
            groups = components(set(map(tuple,np.argwhere(p<threshold).tolist())),6)
            clusters = [np.array(list(g))*[-2,2,2]+[90,-126,-72] for g in groups if len(g)>=7]
            for i,xyz in enumerate(PEAKS[7]+[(6,18,-16)],1):
                matches = [len(g) for g in clusters if np.linalg.norm(g-xyz,axis=1).min()<=2]
                yield dict(kappel=int(k),sasayama=int(s),omit_moreno=m,threshold=threshold,
                           location=i if i<12 else 'extra',cluster_size=max(matches,default=0),
                           total_clusters=len(clusters),shared_caudate=overlap)


if __name__=='__main__':
    write('cross_refit.csv',results())
