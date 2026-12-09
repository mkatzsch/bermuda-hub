# Builds two pictures from the NOAA Bermuda height model for the painted map: sea.png (depth colours) and land.png (height colours with hill shading).
import numpy as np, sys
from scipy import ndimage as ndi
from PIL import Image
sys.path.insert(0,'.'); import art2
K,PAD=art2.K,art2.PAD; minx,miny,maxx,maxy=art2.minx,art2.miny,art2.maxx,art2.maxy
d=np.load('dem.npz'); z=d['z'].astype(float); lat=d['lat']; lon=d['lon']
W=2000; H=round(W*((maxy-miny)+2*PAD)/((maxx-minx)+2*PAD))
lons=np.linspace((minx-PAD)/K,(maxx+PAD)/K,W); lats=np.linspace(maxy+PAD,miny-PAD,H)
fi=np.interp(lats,lat,np.arange(len(lat))); fj=np.interp(lons,lon,np.arange(len(lon)))
II,JJ=np.meshgrid(fi,fj,indexing='ij')
Z=ndi.map_coordinates(z,[II,JJ],order=3,mode='nearest')
def ramp(v,stops):
    xs=[s[0] for s in stops]; cols=np.array([[int(s[1][i:i+2],16) for i in (1,3,5)] for s in stops],float)
    return np.stack([np.interp(v,xs,cols[:,k]) for k in range(3)],-1)
# sea: depth in metres (negative). Land cells count as the shoreline.
dep=np.minimum(Z,0); dep=ndi.gaussian_filter(dep,2.0)
sea=ramp(dep,[(-3000,'#10184a'),(-600,'#142a66'),(-120,'#15457f'),(-45,'#19648f'),(-20,'#2390ab'),(-9,'#35b9c2'),(-4,'#63dccf'),(-1.5,'#a9f3df'),(0,'#d6fbe9')])
hs_s=ndi.gaussian_filter(dep,1.2); gy,gx=np.gradient(hs_s); sh=np.clip(1+(-gx-gy)*0.02,0.82,1.15)   # faint relief on the seabed
Image.fromarray(np.clip(sea*sh[...,None],0,255).astype('uint8')).save('sea.png')
# land: spread land heights outward so the finer drawn coast always has colour, then shade from the north west
land=Z>0.3; idx=ndi.distance_transform_edt(~land,return_distances=False,return_indices=True)
Zl=np.maximum(Z,0.5)[tuple(idx)]; Zl=ndi.gaussian_filter(Zl,3.0)
col=ramp(Zl,[(0,'#5fae63'),(8,'#6fb96a'),(20,'#93c877'),(35,'#bcd58c'),(50,'#dcdca6'),(70,'#efe6c4')])
gy,gx=np.gradient(Zl*9.0); nx,ny,nz=-gx,-gy,np.ones_like(gx); n=np.sqrt(nx*nx+ny*ny+nz*nz)
L=np.array([-0.55,-0.55,0.63]); shade=(nx*L[0]+ny*L[1]+nz*L[2])/n; shade=np.clip(0.55+0.75*shade,0.45,1.3)
Image.fromarray(np.clip(col*shade[...,None],0,255).astype('uint8')).save('land.png')
print(W,H,Z.min(),Z.max())
