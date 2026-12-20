"""Candidate retrieval only. Run with opencv-python-headless 4.11.0.86 and numpy."""
import csv
import hashlib
from collections import defaultdict
from pathlib import Path
import cv2 as cv
import numpy as np

cv.setNumThreads(1)

def features(im):
    keys, desc=cv.SIFT_create(nfeatures=450).detectAndCompute(im,None)
    if not keys:
        return np.empty((0,2),np.float32),np.empty((0,128),np.float32)
    return np.float32([k.pt for k in keys]),desc

def load(r):
    path=Path('cache')/r['pmc']/r['file']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
    im=cv.imread(str(path),cv.IMREAD_GRAYSCALE)
    scale=min(1,1000/max(im.shape))
    return cv.resize(im,None,fx=scale,fy=scale,interpolation=cv.INTER_AREA)

def compare(images):
    cv.setRNGSeed(102)
    feat=[features(x) for x in images]
    desc=np.vstack([d for _,d in feat])
    ids=np.repeat(np.arange(len(images)),[len(d) for _,d in feat])
    xy=np.vstack([q for q,_ in feat])
    index=cv.flann_Index(desc,dict(algorithm=1,trees=4))
    for i,im in enumerate(images):
        for flip in (0,1):
            q,d=features(cv.flip(im,1)) if flip else feat[i]
            if not len(q):continue
            neighbors,dist=index.knnSearch(d,5,params=dict(checks=64))
            groups=defaultdict(list)
            for pt,near,ds in zip(q,neighbors,dist):
                if flip:pt[0]=im.shape[1]-1-pt[0]
                good=[(n,v) for n,v in zip(near,ds) if ids[n]!=i or np.linalg.norm(pt-xy[n])>40]
                if len(good)<2:continue
                n,v=good[0]
                if v>180**2 or v>=.76**2*good[1][1]:continue
                other=xy[n]
                if i==ids[n] and tuple(pt)>tuple(other):continue
                groups[int(ids[n])].append([pt,other])
            for j,pairs in groups.items():
                if len(pairs)<9:continue
                src,dst=map(np.ascontiguousarray,np.float32(pairs).transpose(1,0,2))
                if flip:src[:,0]*=-1
                mat,mask=cv.estimateAffinePartial2D(src,dst,ransacReprojThreshold=3)
                if mat is None:continue
                if flip:src[:,0]*=-1
                a,b=src[mask.ravel()==1],dst[mask.ravel()==1]
                distinct=min(len(np.unique(np.round(t/5),axis=0)) for t in (a,b))
                if distinct<9 or min(cv.contourArea(cv.convexHull(t)) for t in (a,b))<1200:continue
                def bounds(t,k):
                    size=np.array(images[k].shape[::-1])
                    return ' '.join(str(round(v,4)) for v in (np.r_[t.min(0)/size,t.max(0)/size]).tolist())
                yield dict(left=i,right=j,mirror=flip,points=distinct,box1=bounds(a,i),box2=bounds(b,j))

if __name__=='__main__':
    rows=[r for r in csv.DictReader(open('imaging_sources.csv')) if r['sha256']]
    images=[load(r) for r in rows]
    print('loaded',len(images),flush=True)
    found={}
    for hit in compare(images):
        k=tuple(sorted([hit['left'],hit['right']]))
        if k not in found or found[k]['points']<hit['points']: found[k]=hit
    with open('imaging_hits.csv','w') as f:
        out=csv.DictWriter(f,fieldnames=['left','right','mirror','points','box1','box2'],lineterminator='\n')
        out.writeheader()
        out.writerows(sorted(found.values(),key=lambda h:-h['points']))
