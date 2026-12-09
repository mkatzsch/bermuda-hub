import json,math
from shapely.geometry import shape
from shapely.ops import unary_union
g=json.load(open('BMU_ADM0.geojson')); S=shape(g['features'][0]['geometry'])
K=math.cos(math.radians(32.3))
from shapely.affinity import scale
S=scale(S,xfact=K,yfact=1,origin=(0,0))            # equal-distance degrees
r=0.00028
land=S.buffer(r,join_style=1).buffer(-r,join_style=1).simplify(0.00009)
land=unary_union([p for p in getattr(land,'geoms',[land]) if p.area>1.5e-7])
minx,miny,maxx,maxy=land.bounds
PAD=0.022
def mk(W):
    sx=W/((maxx-minx)+2*PAD); H=round(((maxy-miny)+2*PAD)*sx)
    X=lambda x:(x-minx+PAD)*sx; Y=lambda y:(maxy+PAD-y)*sx
    def path(geom,prec=1):
        d=[]
        for p in getattr(geom,'geoms',[geom]):
            for ring in [p.exterior]+list(p.interiors):
                c=list(ring.coords); d.append('M'+' '.join('%.*f %.*f'%(prec,X(x),prec,Y(y)) for x,y in c[:-1])+'Z')
        return ''.join(d)
    P=lambda lon,lat:(X(lon*K),Y(lat))
    return sx,H,path,P
def art(W,labels=True,uid='m'):
    sx,H,path,P=mk(W); u=W/1000.0
    o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="A drawn map of Bermuda">'%(W,H,W,H)]
    o.append('<defs><radialGradient id="%ssea" cx="50%%" cy="48%%" r="70%%"><stop offset="0" stop-color="#1b6f8f"/><stop offset=".55" stop-color="#15517a"/><stop offset="1" stop-color="#1b2a66"/></radialGradient><pattern id="%shatch" width="%.1f" height="%.1f" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="%.1f" stroke="#1f6b4c" stroke-width="%.2f" opacity=".55"/></pattern></defs>'%(uid,uid,7*u,7*u,7*u,1.1*u))
    o.append('<rect width="%d" height="%d" fill="url(#%ssea)"/>'%(W,H,uid))
    # shallows: soft turquoise glow round the coast, then engraved water lines
    for d,c,op in [(0.0105,'#2aa7b8',.22),(0.0065,'#3fd0cf',.28),(0.003,'#7ff0e0',.38)]:
        o.append('<path d="%s" fill="%s" opacity="%s"/>'%(path(land.buffer(d,join_style=1).simplify(0.0004),0),c,op))
    for i,d in enumerate([0.0016,0.0036,0.0062,0.0094,0.0132]):
        o.append('<path d="%s" fill="none" stroke="#d9fbff" stroke-width="%.2f" opacity="%.2f"/>'%(path(land.buffer(d,join_style=1).simplify(0.00035),0),1.0*u,0.5-0.085*i))
    # sand rim, land, inner light
    o.append('<path d="%s" fill="#ffc9d6"/>'%path(land.buffer(0.00075,join_style=1).simplify(0.00012)))
    o.append('<path d="%s" fill="#2f8f66"/>'%path(land))
    o.append('<path d="%s" fill="url(#%shatch)"/>'%(path(land),uid))
    inner=land.buffer(-0.0011,join_style=1)
    if not inner.is_empty: o.append('<path d="%s" fill="#49b07f" opacity=".55"/>'%path(inner.simplify(0.00015)))
    o.append('<path d="%s" fill="none" stroke="#173b3a" stroke-width="%.2f" stroke-linejoin="round"/>'%(path(land),1.3*u))
    # compass rose
    cx,cy,R=892*u,H-128*u,58*u
    o.append('<g transform="translate(%.1f %.1f)" fill="none" stroke="#ffe9b0" stroke-width="%.2f" opacity=".9"><circle r="%.1f"/><circle r="%.1f" stroke-dasharray="%.1f %.1f"/>'%(cx,cy,1.4*u,R,R*0.8,2*u,5*u)
      +''.join('<path d="M0 %.1f L%.1f 0 L0 %.1f L%.1f 0Z" fill="%s" transform="rotate(%d)"/>'%(-R*(1.15 if a%90==0 else .62),R*.12,R*(1.15 if a%90==0 else .62),-R*.12,'#ffe9b0' if a%90==0 else 'none',a) for a in (0,90,45,135))
      +'<text y="%.1f" text-anchor="middle" font-family="Yellowtail, cursive" font-size="%.1f" fill="#ffe9b0" stroke="none">N</text></g>'%(-R*1.28,26*u))
    # a little sloop and a whale spout, for charm
    bx,by=640*u,H-96*u
    o.append('<g transform="translate(%.1f %.1f) scale(%.2f)" stroke="#fff8e6" stroke-width="2" fill="none" stroke-linejoin="round"><path d="M-26 8 h52 l-9 12 h-34 z" fill="#fff8e6"/><path d="M0 6 V-44 L24 2 Z" fill="#ff8fb6" stroke="#fff8e6"/><path d="M-3 4 V-34 L-20 2 Z" fill="#fff8e6"/><path d="M-44 28 q8 -6 16 0 t16 0 t16 0 t16 0 t16 0" opacity=".7"/></g>'%(bx,by,u*1.0))
    wx,wy=905*u,350*u
    o.append('<g transform="translate(%.1f %.1f) scale(%.2f)" fill="none" stroke="#d9fbff" stroke-width="2.2" stroke-linecap="round"><path d="M-30 10 q30 -26 62 0" fill="#27557f"/><path d="M0 -6 q-4 -16 -14 -18 M0 -6 q4 -16 14 -18"/><path d="M-44 14 q8 -6 16 0 M36 14 q8 -6 16 0" opacity=".7"/></g>'%(wx,wy,u))
    if labels:
        # landmarks
        def light(lon,lat):
            x,y=P(lon,lat); return '<g transform="translate(%.1f %.1f) scale(%.2f)"><path d="M-5 0 L-3.4 -24 h6.8 L5 0 z" fill="#fff8e6" stroke="#173b3a" stroke-width="1.4"/><path d="M-3.9 -16 h7.8 M-4.4 -8 h8.8" stroke="#ff4f7b" stroke-width="3"/><rect x="-4.5" y="-31" width="9" height="7" fill="#ffd84a" stroke="#173b3a" stroke-width="1.4"/><path d="M0 -36 l-5.5 5 h11 z" fill="#ff4f7b" stroke="#173b3a" stroke-width="1.2"/><path class="beam" d="M5 -27.500 L44 -40 L44 -15 Z" fill="#fff27a" opacity=".5"/></g>'%(x,y,u*1.25)
        o.append(light(-64.8347,32.2528)); o.append(light(-64.6517,32.3639))
        x,y=P(-64.7835,32.2945)   # Hamilton: three pastel houses with white roofs
        o.append('<g transform="translate(%.1f %.1f) scale(%.2f)" stroke="#173b3a" stroke-width="1.3">'%(x,y,u*1.2)+''.join('<rect x="%d" y="-12" width="12" height="12" fill="%s"/><path d="M%d -12 l7.500 -7 l7.500 7 z" fill="#ffffff"/>'%(dx,c,dx-1.5) for dx,c in ((-20,'#ffb3c7'),(-6,'#ffe08a'),(8,'#9be3ff')))+'</g>')
        x,y=P(-64.834,32.3265)    # Dockyard: an anchor
        o.append('<g transform="translate(%.1f %.1f) scale(%.2f)" fill="none" stroke="#fff8e6" stroke-width="2.6" stroke-linecap="round"><circle cy="-20" r="4"/><path d="M0 -16 V8 M-9 -8 h18 M-13 0 q1 10 13 10 q12 0 13 -10"/></g>'%(x,y,u*1.15))
        x,y=P(-64.6775,32.381)    # St George's: a church
        o.append('<g transform="translate(%.1f %.1f) scale(%.2f)" stroke="#173b3a" stroke-width="1.3"><rect x="-9" y="-12" width="18" height="12" fill="#fff8e6"/><path d="M-11 -12 l11 -9 l11 9 z" fill="#ff8fb6"/><rect x="-3" y="-30" width="6" height="12" fill="#fff8e6"/><path d="M0 -38 v8 M-3 -34.500 h6" stroke="#173b3a" stroke-width="1.6"/></g>'%(x,y,u*1.2))
        names=[('St George&#39;s',735,42),('Hamilton Parish',525,188),('Smith&#39;s',668,478),('Devonshire',560,548),('Pembroke',418,420),('Paget',486,622),('Warwick',350,694),('Southampton',150,722),('Sandys',66,400)]
        for n,px,py in names:
            o.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-family="Yellowtail, cursive" font-size="%.1f" fill="#fff8e6" stroke="#173b3a" stroke-width="%.2f" paint-order="stroke">%s</text>'%(px*u,py*u,30*u,3*u,n))
        o.append('<text x="%.1f" y="%.1f" font-family="Yellowtail, cursive" font-size="%.1f" fill="#ffe9b0" stroke="#173b3a" stroke-width="%.2f" paint-order="stroke">Bermuda</text>'%(40*u,96*u,84*u,4*u))
        o.append('<text x="%.1f" y="%.1f" font-family="Outfit, sans-serif" font-size="%.1f" fill="#d9fbff">The Somers Isles, 32&#176; N 64&#176; W</text>'%(46*u,128*u,17*u))
    o.append('</svg>')
    return ''.join(o),H,P
if __name__=='__main__':
    s,H,P=art(1000); open('map.svg','w').write(s); print(len(s),H)
