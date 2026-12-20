"""Verify the first-volume parser independently with NiBabel, one run per site."""
from io import BytesIO
import nibabel as nib
from voxel_screen import SITES,keys,BASE,Request,urlopen,gzip,volume,np,ThreadPoolExecutor

def check(site):
    key=next(keys(site))
    req=Request(BASE+key,headers={'Range':'bytes=0-2097151'})
    with urlopen(req,timeout=45) as f:
        raw=gzip.GzipFile(fileobj=f).read(1048576)
    buf=BytesIO(raw)
    a=volume(buf)
    buf.seek(0)
    header=nib.Nifti1Header.from_fileobj(buf)
    b=nib.arrayproxy.ArrayProxy(buf,header)[...,0]
    np.testing.assert_array_equal(a,b.transpose(2,1,0))
    return site,a.shape

if __name__=='__main__':
    with ThreadPoolExecutor(4) as pool:
        print(list(pool.map(check,SITES)))
