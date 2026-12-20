"""Small-panel screen on published JPEGs. Use with the frozen imaging_sources.csv."""
import csv
from itertools import combinations
from pathlib import Path
from hashlib import sha256
import cv2 as cv
import numpy as np
from report import read

def figure(k,name):
    row=next(r for r in read('imaging_sources') if r['pmc']=='PMC'+k and r['file']==name+'.jpg')
    p=Path('cache')/row['pmc']/row['file']
    assert sha256(p.read_bytes()).hexdigest()==row['sha256']
    return cv.imread(str(p),0)

def blots():
    for k,name,x,w,ys in [
        ('7026368','fneur-10-01414-g0005',67,199,[58,92,124,156,272,305,331,365]),
        ('7600704','nutrients-12-03027-g002',111,134,[227,258]),
        ('7600704','nutrients-12-03027-g002',394,133,[227,258]),
        ('11539593','gr1',58,60,[146,180]),
        ('11539593','gr3',442,32,[98,113,128,144]),
        ('11539593','gr5',234,173,[260,285,315,341])]:
        a=figure(k,name)
        for y in ys:
            yield f'{k}_{name}_{x}_{y}', cv.resize(a[y-5:y+6,x:x+w],(128,11))

def tissue():
    for n in (2,3):
        a=figure('7026368',f'fneur-10-01414-g000{n}')
        for y in (358,448):
            for x in (67,186,306,425,545):
                yield f'Xu_F{n}_{x}_{y}',a[y:y+65,x:x+105]
    a=figure('11539593','gr5')
    for x in (18,95,175,252,395,472,552,629):
        yield f'Kerosi_F5_{x}',a[427:492,x:x+65]

def score(a,b):
    # Compare interior detail separately from shared horizontal band profile.
    if a.shape[0]==11:
        a,b=[t.astype('float32')-t.mean(axis=1,keepdims=True).astype('float32') for t in (a,b)]
        query=a[1:-1,4:-4]
    else:
        query=a[5:-5,5:-5]
    return max(float(cv.matchTemplate(t,query,cv.TM_CCOEFF_NORMED).max())
               for t in (b,cv.flip(b,1),cv.flip(b,0),cv.flip(b,-1)))

if __name__=='__main__':
    with open('lab_pairs.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['kind','first','second','peak_correlation'])
        for group in (blots,tissue):
            for (i,a),(j,b) in combinations(group(),2):
                if a.shape==b.shape:
                    writer.writerow([group.__name__,i,j,round(score(a,b),5)])

    # Aligned intensity steps are leads only. Bands, lane boundaries and JPEG
    # artifacts can also produce them. Use native pixels, not resized strips.
    with open('lab_edges.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['strip','column','median_step','same_sign_pixels'])
        for key,_ in blots():
            k,name=key.split('_',1)
            name,x,y=name.rsplit('_',2)
            width={'7026368':199,'7600704':134,'11539593':{'gr1':60,'gr3':32,'gr5':173}}[k]
            if isinstance(width,dict):width=width[name]
            x,y=int(x),int(y)
            strip=figure(k,name)[y-5:y+6,x:x+width].astype(float)
            diff=np.diff(strip,axis=1)
            step=np.median(diff,axis=0)
            j=np.argmax(abs(step))
            writer.writerow([key,x+j+1,step[j],int(np.sum(diff[:,j]*step[j]>0))])
