"""Estimate Figure 1 overlay locations on captioned MNI slices."""
from pathlib import Path
import sys
import nibabel as nib
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares
from caudate import write

# panel crop, fixed axis, caption coordinate, initial in-plane MNI origin
PANELS = [('a',0,232,1,-10,116,124), ('b',239,445,2,22,100,90),
          ('c',452,707,0,16,145,120)]


def register(rgb, img, panel, stride=2):
    name,start,end,axis,coord,ox,oy = panel
    a = rgb[:,start:end]
    rows,cols = np.indices(a.shape[:2])
    blue = a[:,:,2]-a[:,:,:2].max(axis=2)
    valid = (blue<20) & (rows>14) & ((cols>28)|(rows>29)) & (rows<188)
    valid &= (rows%stride==0)&(cols%stride==0)
    target = a.mean(axis=2)[valid]
    volume = img.get_fdata()
    inv = np.linalg.inv(img.affine)
    def world(x,y,params):
        u,v,s,t = params[:4]
        h,k = (x-u)*s,(v-y)*t
        fixed = np.full_like(h,coord)
        if axis==1:
            return np.array([-h,fixed,k])
        if axis==2:
            return np.array([-h,k,fixed])
        return np.array([fixed,h,k])
    def model(params):
        mm = world(cols[valid],rows[valid],params)
        ijk = inv[:3,:3]@mm+inv[:3,3,None]
        return map_coordinates(volume,ijk,order=1)/10000*params[4]+params[5]
    fit = least_squares(lambda p:model(p)-target,[ox,oy,1,1,300,0],
                        bounds=([ox-25,oy-25,.8,.8,100,-100],[ox+25,oy+25,1.3,1.3,600,100]),
                        x_scale='jac',max_nfev=60)
    corr = np.corrcoef(model(fit.x),target)[0,1]
    return blue,world(cols,rows,fit.x),fit.x,corr


def results(folder):
    from importlib.util import find_spec
    templates = Path(find_spec('nimare').origin).parent/'resources/templates'
    for source,file in [('PMC','roman.jpg'),('Springer','roman2.jpg')]:
        rgb = np.asarray(Image.open(folder/file).convert('RGB'),float)
        assert rgb.shape==(199,707,3)
        for res in (1,2):
            img = nib.load(templates/f'tpl-MNI152NLin6Asym_res-0{res}_T1w.nii.gz')
            for panel in PANELS:
                blue,m,p,corr = register(rgb,img,panel)
                for side,xyz in [('left',(-18,-40,22)),('right',(16,-32,42))]:
                    if panel[0]=='c' and side=='left':
                        continue
                    for threshold in (30,50,70):
                        pts = m[:,(blue>threshold)&(m[0]*xyz[0]>0)]
                        # Only evaluate a peak on its own captioned slice.
                        distance = None
                        if xyz[panel[3]]==panel[4]:
                            distance = round(np.linalg.norm(pts-np.array(xyz)[:,None],axis=0).min(),2)
                        yield dict(source=source,resolution=res,panel=panel[0],side=side,
                                   threshold=threshold,pixels=pts.shape[1],corr=round(corr,4),
                                   origin_u=round(p[0],3),origin_v=round(p[1],3),
                                   mm_per_col=round(p[2],4),mm_per_row=round(p[3],4),
                                   **{axis+'_'+stat:round(func(vals),2)
                                      for axis,vals in zip('xyz',pts)
                                      for stat,func in [('min',min),('max',max)]},
                                   nearest_blue_mm=distance)


if __name__=='__main__':
    write('roman_figure.csv',results(Path(sys.argv[1])))
