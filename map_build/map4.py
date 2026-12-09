# Painted base map for De Rock's Explore: NOAA depth and height, geoBoundaries coast, SpriteCook pieces on top.
# Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub
# Version: 1.2
# Last Updated: 2026-12-08
# Change Log
# 1.2 (2026-12-08): roads from the street game's file (events/data/streets.json, OpenStreetMap). Main roads on the
#                   island view, every road on the parish zoom, which also takes its finer coast from that file.
# 1.1 (2026-12-08): two views. 'island' shows one small hero piece per area, sitting on its spot. 'hamilton' is a
#                   parish zoom where the full cluster has room. Draft 1 put all 18 on the island view: too crowded.
# 1.0 (2026-12-08): first version. Island focused view with the near shore reefs, Harrington Sound painted in,
#                   labelled pieces from map_art placed near their true spots.
# Dependencies: numpy, scipy, Pillow. Optional sixth argument: the path of streets.json (needs an OpenStreetMap credit).
# Dependencies: numpy, scipy, Pillow. Reads dem.npz and BMU_ADM0.geojson (this folder) and ../map_art/*.png.
# Usage: python map4.py <map_build folder> <map_art folder> <output.jpg> [label font file] [island|hamilton]
import sys, json, os
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFilter, ImageFont
B, ART, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FONT = sys.argv[4] if len(sys.argv)>4 else 'C:/Windows/Fonts/georgiai.ttf'      # label font (italic serif)
STREETS = sys.argv[6] if len(sys.argv)>6 else os.path.join(sys.argv[1],'..','events','data','streets.json')
VIEW = sys.argv[5] if len(sys.argv)>5 else 'island'
LON0, LON1, LAT0, LAT1 = (-64.935, -64.605, 32.200, 32.445) if VIEW=='island' else (-64.8020, -64.7700, 32.2815, 32.3035)
W = 2600; H = round(W*(LAT1-LAT0)/((LON1-LON0)*np.cos(np.radians(32.3))))
def P(lon, lat): return (lon-LON0)/(LON1-LON0)*W, (LAT1-lat)/(LAT1-LAT0)*H
def ramp(v, stops):
    xs=[s[0] for s in stops]; c=np.array([[int(s[1][i:i+2],16) for i in (1,3,5)] for s in stops],float)
    return np.stack([np.interp(v,xs,c[:,k]) for k in range(3)],-1)
d=np.load(os.path.join(B,'dem.npz')); z=d['z'].astype(float); lat=d['lat']; lon=d['lon']
fi=np.interp(np.linspace(LAT1,LAT0,H),lat,np.arange(len(lat))); fj=np.interp(np.linspace(LON0,LON1,W),lon,np.arange(len(lon)))
Z=ndi.map_coordinates(z,np.meshgrid(fi,fj,indexing='ij'),order=3,mode='nearest')
# coast mask from geoBoundaries, drawn at double size for a smooth edge
g=json.load(open(os.path.join(B,'BMU_ADM0.geojson'))); S=2
m=Image.new('L',(W*S,H*S),0); dr=ImageDraw.Draw(m)
for f in g['features']:
    geo=f['geometry']; polys=geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]
    for poly in polys:
        for k,ring in enumerate(poly):
            dr.polygon([tuple(c*S for c in P(x,y)) for x,y in ring[:]],fill=0 if k else 255)
SJ=json.load(open(STREETS)) if os.path.exists(STREETS) else None
def PM(x,y): return P(-64.78+x/(np.cos(np.radians(32.30))*111320.0), 32.30+y/110574.0)      # streets.json metres to pixels
def pts(flat,k=1): return [tuple(c*k for c in PM(flat[i],flat[i+1])) for i in range(0,len(flat),2)]
if SJ and VIEW!='island':                                                # the finer OpenStreetMap coast for a zoomed view
    m=Image.new('L',(W*S,H*S),0); dr=ImageDraw.Draw(m)
    for p in SJ['parishes'].values():
        for ring in p['land']:
            if len(ring)>=6: dr.polygon(pts(ring,S),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(3))
land=np.asarray(m.resize((W,H),Image.LANCZOS),float)/255
sea_m=land<0.5
# inshore waters the NOAA file leaves near zero (Harrington Sound above all): give them a painted depth that
# deepens away from the shore, so they read as water and not as white
dist=ndi.distance_transform_edt(sea_m)
fake=-(1.5+np.minimum(dist,60)*0.22)
dep=np.where(sea_m & (Z>-1.2) & (dist<70), np.minimum(Z,fake), np.minimum(Z,0))
dep=ndi.gaussian_filter(dep,2.2)
rng=np.random.default_rng(7)
def noise(s,amp=1.0):
    n=ndi.gaussian_filter(rng.standard_normal((H,W)),s); return n/n.std()*amp
sea=ramp(dep,[(-3000,'#0f1a4d'),(-600,'#13296a'),(-120,'#15437f'),(-45,'#1a6392'),(-20,'#2289a8'),(-11,'#2fb0bf'),(-6,'#52d2cb'),(-3,'#86e8d6'),(-1,'#b9f4e2'),(0,'#d9fbec')])
# reef mottling in the shallows and soft brush texture everywhere
reef=np.clip((dep+14)/10,0,1)*np.clip(dist/25,0,1)
sea*= (1+0.10*noise(5)*reef+0.05*noise(1.6)*reef+0.025*noise(18))[...,None]
gy,gx=np.gradient(ndi.gaussian_filter(dep,1.5)); sea*=np.clip(1+(-gx-gy)*0.03,0.85,1.15)[...,None]
foam=np.exp(-dist/3.0)*0.55*sea_m; sea=sea*(1-foam[...,None])+255*foam[...,None]
# land: heights spread to the drawn coast, hill shading from the north west, pink sand rim
lz=Z>0.3; idx=ndi.distance_transform_edt(~lz,return_distances=False,return_indices=True)
Zl=ndi.gaussian_filter(np.maximum(Z,0.5)[tuple(idx)],3.0)
col=ramp(Zl,[(0,'#5aa85f'),(8,'#69b466'),(20,'#8cc474'),(35,'#b4d189'),(50,'#d6d9a2'),(70,'#ece3c0')])
gy,gx=np.gradient(Zl*11.0); n=np.sqrt(gx*gx+gy*gy+1); shade=np.clip(0.55+0.75*((gx+gy)*0.55+0.63)/n,0.5,1.3)
col=col*shade[...,None]*(1+0.05*noise(2.5)+0.04*noise(9))[...,None]
din=ndi.distance_transform_edt(~sea_m); rim=np.exp(-din/2.2)[...,None]; col=col*(1-rim)+np.array([246,214,196])*rim
a=land[...,None]; img=sea*(1-a)+col*a
shadow=ndi.gaussian_filter(land,5)                                # the land throws a soft shadow to the south east
sh=np.roll(shadow,(5,5),(0,1))*(1-land)*0.28; img=img*(1-sh[...,None])
base=Image.fromarray(np.clip(img,0,255).astype('uint8')).convert('RGBA')
if SJ:                                                                   # roads: a soft dark edge first, then the sandy road on top
    big=VIEW!='island'; wid={1:(13,3.0),2:(9,1.7),3:(5,0),0:(4,0)}
    seen=set(); lines=[]
    for p in SJ['parishes'].values():
        for r in p['roads']:
            for seg in r['p']:
                key=(r['n'],seg[0],seg[1],len(seg))
                if key not in seen: seen.add(key); lines.append((r['t'],seg))
        for seg in p['other']:
            key=('',seg[0],seg[1],len(seg))
            if key not in seen: seen.add(key); lines.append((0,seg))
    edge=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); road=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); de=ImageDraw.Draw(edge); drd=ImageDraw.Draw(road)
    for t,seg in sorted(lines,key=lambda q:-q[0] if q[0] else -9):
        w=wid[t][0 if big else 1]
        if not w or len(seg)<4: continue
        xy=pts(seg,S); de.line(xy,fill=(40,70,45,150 if big else 110),width=round((w+(4 if big else 1.6))*S),joint='curve')
        drd.line(xy,fill=(250,236,205,255 if t in (1,2) else 225),width=max(1,round(w*S)),joint='curve')
    lm=Image.fromarray((np.clip(land*1.6-0.3,0,1)*255).astype('uint8'))                 # keep roads on the land
    for lay in (edge,road):
        lay=lay.resize((W,H),Image.LANCZOS); lay.putalpha(Image.fromarray((np.asarray(lay.split()[3],float)*np.asarray(lm,float)/255*(1 if big else 0.85)).astype('uint8')))
        base.alpha_composite(lay)
# pieces: (file, lon, lat of the real place, nudge x, nudge y in pixels so a cluster does not overlap, width in pixels)
if VIEW=='island':        # one hero per area, small, on its true spot
    PIECES=[('dockyard-clocktower',-64.8335,32.3245,0,0,84),('hamilton-front-street',-64.7850,32.2935,0,0,92),
     ('st-georges-st-peters',-64.6775,32.3815,0,0,80),('south-shore-horseshoe-bay-v1',-64.8225,32.2515,0,8,120),
     ('south-shore-humpback-whale',-64.7650,32.2380,0,0,100)]
    LABELS=[('Dockyard',-64.8335,32.3245,0,48,40),('Hamilton',-64.7850,32.2935,0,48,40),("St George's",-64.6775,32.3815,0,48,40),
     ('Horseshoe Bay',-64.8225,32.2515,0,74,30),('South Shore',-64.7350,32.2620,0,0,30),('North Lagoon',-64.7900,32.3900,0,0,34)]
else:                     # parish zoom: every piece on its true spot, no nudging needed
    PIECES=[('hamilton-victoria-park-bandstand',-64.7842,32.2975,0,0,210),('hamilton-cathedral',-64.7836,32.2956,60,0,330),
     ('hamilton-fort-hamilton',-64.7770,32.2945,-60,0,330),('hamilton-front-street',-64.7850,32.2935,-40,30,420),
     ('hamilton-pink-harbour-hotel',-64.7935,32.2915,0,0,340),('harbour-ferry',-64.7900,32.2880,0,0,200)]
    LABELS=[('Front Street',-64.7850,32.2935,-40,190,54),('Cathedral',-64.7836,32.2956,60,-250,44),('Victoria Park',-64.7842,32.2975,-230,-40,44),
     ('Fort Hamilton',-64.7770,32.2945,-60,150,44),('Hamilton Princess',-64.7935,32.2915,0,170,44),('Hamilton Harbour',-64.7860,32.2868,0,0,50)]
if __name__=='__main__':
    out=base.copy(); order=[]
    for f,lo,la,dx,dy,w in PIECES:
        x,y=P(lo,la); order.append((y+dy,f,x+dx,y+dy,w))
    for _,f,x,y,w in sorted(order):
        im=Image.open(os.path.join(ART,f+'.png')).convert('RGBA'); im=im.crop(im.getbbox())
        im=im.resize((w,round(w*im.height/im.width)),Image.LANCZOS)
        px,py=int(x-w/2),int(y-im.height*0.62)
        if 'whale' not in f:                                      # soft oval shadow under each piece
            sw,shh=int(w*1.15),int(w*0.42); shd=Image.new('RGBA',(sw+60,shh+60),(0,0,0,0))
            ImageDraw.Draw(shd).ellipse((30,30,30+sw,30+shh),fill=(6,28,36,95)); shd=shd.filter(ImageFilter.GaussianBlur(13))
            out.alpha_composite(shd,(px-30+int(w*0.02),py+im.height-int(shh*0.72)-30))
        out.alpha_composite(im,(px,py))
    lay=Image.new('RGBA',out.size,(0,0,0,0)); halo=Image.new('RGBA',out.size,(0,0,0,0)); d1=ImageDraw.Draw(lay); d2=ImageDraw.Draw(halo)
    for t,lo,la,dx,dy,sz in LABELS:
        x,y=P(lo,la); fnt=ImageFont.truetype(FONT,sz)
        d2.text((x+dx,y+dy),t,font=fnt,anchor='mm',fill=(8,40,60,210),stroke_width=5,stroke_fill=(8,40,60,210)); d1.text((x+dx,y+dy),t,font=fnt,anchor='mm',fill=(255,250,235,255))
    out.alpha_composite(halo.filter(ImageFilter.GaussianBlur(4))); out.alpha_composite(lay)
    out.convert('RGB').save(OUT,quality=90); base.convert('RGB').save(OUT.replace('.jpg','_base.jpg'),quality=90); print(W,H)
