"""Check the first stored fMRI volume across ADHD-200 sites. No IDs in output."""
import csv
import gzip
import struct
import time
from urllib.request import Request, urlopen
from collections import Counter
import numpy as np
from adhd200_inventory import BASE, ROOT, SITES, ET, ThreadPoolExecutor, get, urlencode

def keys(site):
    query={'list-type':2,'prefix':ROOT+site+'/'}
    while True:
        root=ET.fromstring(get(BASE+'?'+urlencode(query)))
        for k in root.findall('.//{*}Key'):
            if k.text.endswith('_bold.nii.gz'):
                yield k.text
        token=root.findtext('{*}NextContinuationToken')
        if not token:break
        query['continuation-token']=token

def volume(f):
    header=f.read(352)
    assert header[344:348]==b'n+1\0'
    order='<' if struct.unpack_from('<i',header)[0]==348 else '>'
    assert struct.unpack_from(order+'i',header)[0]==348
    ndim,x,y,z,t=struct.unpack_from(order+'5h',header,40)
    assert ndim==4 and t>1 and 0<x*y*z<4000000
    code,bits=struct.unpack_from(order+'hh',header,70)
    dtype=np.dtype(order+{2:'u1',4:'i2',8:'i4',16:'f4',64:'f8',512:'u2'}[code])
    assert dtype.itemsize*8==bits
    offset,slope,intercept=struct.unpack_from(order+'fff',header,108)
    assert 352<=offset<=1000000 and offset.is_integer()
    f.read(int(offset)-352)
    a=np.frombuffer(f.read(x*y*z*dtype.itemsize),dtype=dtype)
    assert a.size==x*y*z
    a=a.astype(np.float64)
    if np.isfinite(slope) and slope!=0:a=a*slope+intercept
    assert np.isfinite(a).all() and np.ptp(a)>0
    return a.reshape(z,y,x)

def sample(k):
    for attempt in range(3):
        try:
            req=Request(BASE+k,headers={'Range':f'bytes=0-{(524288<<attempt)-1}'})
            with urlopen(req,timeout=30) as f:
                assert f.status==200 or f.headers['Content-Range'].startswith('bytes 0-')
                with gzip.GzipFile(fileobj=f) as g:
                    a=volume(g)
            # Sample an interior grid in native orientation for a secondary similarity check.
            grid=a[np.ix_(*(np.linspace(0,n-1,24).round().astype(int) for n in a.shape))]
            from hashlib import sha256
            a[a==0]=0
            return a.shape,sha256(a.astype('<f8').tobytes()).digest(),grid.ravel()
        except Exception as e:
            if attempt==2:
                print('unavailable',type(e).__name__,flush=True)
                return None
            time.sleep(1)

def summarize(batches):
    """Report exact duplicates globally and high correlations on like grids."""
    rows=[]
    seen=Counter()
    shapes=Counter()
    for site,files,results in batches:
        assert len(files)==len(results)
        row=dict(site=site,files=len(files),decoded=0,repeat_pairs=0,
                 other_folder_pairs=0,repeat_over_099=0,other_over_099=0)
        groups={}
        for key,result in zip(files,results):
            if result is None:continue
            shape,digest,grid=result
            row['decoded']+=1
            seen[shape,digest]+=1
            shapes[shape]+=1
            groups.setdefault(shape,[]).append((key.split('/sub-')[1].split('/')[0],grid))
        for group in groups.values():
            if len(group)<2:continue
            ids,grids=zip(*group)
            corr=np.corrcoef(np.stack(grids))
            assert np.isfinite(corr).all()
            i,j=np.triu_indices(len(group),1)
            same=np.array(ids)[i]==np.array(ids)[j]
            high=corr[i,j]>.99
            row['repeat_pairs']+=int(same.sum())
            row['other_folder_pairs']+=int((~same).sum())
            row['repeat_over_099']+=int((same&high).sum())
            row['other_over_099']+=int((~same&high).sum())
        rows.append(row)
        print(row,flush=True)
    print('Matching pairs across all sites:',sum(n*(n-1)//2 for n in seen.values()))
    print('Counts by native shape:',shapes)
    return rows

def scans():
    for site in ('KKI','NYU'):
        files=list(keys(site))
        with ThreadPoolExecutor(4) as pool:
            yield site,files,list(pool.map(sample,files))

def save(rows):
    with open('voxel_screen.csv','w') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

if __name__=='__main__':
    save(summarize(scans()))
