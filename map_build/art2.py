import json,math,random
from shapely.geometry import shape,Point
from shapely.ops import unary_union
from shapely.affinity import scale
g=json.load(open('BMU_ADM0.geojson')); S=shape(g['features'][0]['geometry'])
K=math.cos(math.radians(32.3)); S=scale(S,xfact=K,yfact=1,origin=(0,0))
r=0.00028
land=S.buffer(r,join_style=1).buffer(-r,join_style=1).simplify(0.00009)
land=unary_union([p for p in getattr(land,'geoms',[land]) if p.area>1.5e-7])
minx,miny,maxx,maxy=land.bounds; PAD=0.024
def art(W=1000,labels=True):
    sx=W/((maxx-minx)+2*PAD); H=round(((maxy-miny)+2*PAD)*sx); u=W/1000.0
    X=lambda x:(x-minx+PAD)*sx; Y=lambda y:(maxy+PAD-y)*sx
    P=lambda lon,lat:(X(lon*K),Y(lat))
    def path(geom,prec=1):
        d=[]
        for p in getattr(geom,'geoms',[geom]):
            for ring in [p.exterior]+list(p.interiors):
                c=list(ring.coords); d.append('M'+' '.join('%.*f %.*f'%(prec,X(x),prec,Y(y)) for x,y in c[:-1])+'Z')
        return ''.join(d)
    LP=path(land)
    o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="A painted map of Bermuda">'%(W,H,W,H)]
    o.append('''<defs>
<radialGradient id="sea" cx="52%%" cy="50%%" r="75%%"><stop offset="0" stop-color="#1f7f9a"/><stop offset=".5" stop-color="#155a80"/><stop offset="1" stop-color="#132a5c"/></radialGradient>
<radialGradient id="vig" cx="50%%" cy="50%%" r="72%%"><stop offset=".62" stop-color="#0b1233" stop-opacity="0"/><stop offset="1" stop-color="#0b1233" stop-opacity=".78"/></radialGradient>
<filter id="seatex" x="0" y="0" width="100%%" height="100%%"><feTurbulence type="fractalNoise" baseFrequency="%.4f %.4f" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 .75  0 0 0 0 .95  0 0 0 0 1  0 0 0 .9 -.33"/></filter>
<filter id="soft" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation="%.1f"/></filter>
<filter id="soft2" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation="%.1f"/></filter>
<filter id="puff" x="-60%%" y="-120%%" width="220%%" height="340%%"><feGaussianBlur stdDeviation="%.1f"/></filter>
<filter id="landtex" x="0" y="0" width="100%%" height="100%%"><feTurbulence type="fractalNoise" baseFrequency="%.3f" numOctaves="4" seed="3"/><feColorMatrix values="0 0 0 0 .12  0 0 0 0 .30  0 0 0 0 .16  0 0 0 1.5 -.55"/></filter>
<filter id="relief" x="-5%%" y="-5%%" width="110%%" height="110%%"><feGaussianBlur in="SourceAlpha" stdDeviation="%.1f" result="b"/><feDiffuseLighting in="b" surfaceScale="%.1f" diffuseConstant="1.15" lighting-color="#fff6dc" result="l"><feDistantLight azimuth="225" elevation="42"/></feDiffuseLighting><feComposite in="l" in2="SourceAlpha" operator="in"/></filter>
<filter id="shadow" x="-10%%" y="-10%%" width="130%%" height="130%%"><feGaussianBlur in="SourceAlpha" stdDeviation="%.1f"/><feOffset dx="%.1f" dy="%.1f"/><feColorMatrix values="0 0 0 0 .03  0 0 0 0 .08  0 0 0 0 .2  0 0 0 .6 0"/></filter>
MINIDEFS<clipPath id="lc"><path d="%s"/></clipPath>
</defs>'''%(0.012/u,0.03/u,22*u,9*u,7*u,0.05/u,5.5*u,7*u,3.2*u,5*u,6*u,LP))
    o[-1]=o[-1].replace('MINIDEFS',__import__('mini').DEFS)
    o.append('<rect width="%d" height="%d" fill="url(#sea)"/>'%(W,H))
    # painted shallows: blurred bands, then fine wave texture
    for d,c,op,f in [(0.012,'#2a9fb5',.55,'soft'),(0.0062,'#49d3cf',.6,'soft2'),(0.0026,'#a8fbe6',.6,'soft2')]:
        o.append('<path d="%s" fill="%s" opacity="%s" filter="url(#%s)"/>'%(path(land.buffer(d,join_style=1).simplify(0.0004),0),c,op,f))
    o.append('<rect width="%d" height="%d" filter="url(#seatex)" opacity=".5"/>'%(W,H))
    for i,d in enumerate([0.0022,0.0052]):
        o.append('<path d="%s" fill="none" stroke="#eaffff" stroke-width="%.2f" opacity="%.2f" stroke-dasharray="%.1f %.1f"/>'%(path(land.buffer(d,join_style=1).simplify(0.0003),0),0.9*u,0.42-0.14*i,(14+9*i)*u,(7+5*i)*u))
    # land: cast shadow, sand, body, texture, relief light, inner height, ink line
    o.append('<path d="%s" filter="url(#shadow)"/>'%LP)
    o.append('<path d="%s" fill="#f6d6b8"/>'%path(land.buffer(0.0007,join_style=1).simplify(0.00012)))
    o.append('<path d="%s" fill="#3f8f5a"/>'%LP)
    for d,c,op in [(-0.0009,'#55a868',.8),(-0.0022,'#74ba72',.7),(-0.0038,'#9ccf86',.6)]:
        inn=land.buffer(d,join_style=1)
        if not inn.is_empty: o.append('<path d="%s" fill="%s" opacity="%s" filter="url(#soft2)" clip-path="url(#lc)"/>'%(path(inn.simplify(0.00015)),c,op))
    o.append('<rect width="%d" height="%d" filter="url(#landtex)" clip-path="url(#lc)" opacity=".75"/>'%(W,H))
    o.append('<path d="%s" filter="url(#relief)" style="mix-blend-mode:soft-light" opacity=".95"/>'%LP)
    o.append('<path d="%s" fill="none" stroke="#1d3b2c" stroke-width="%.2f" stroke-linejoin="round" opacity=".9"/>'%(LP,1.1*u))
    # woods: small shaded tree clumps scattered on the wider land
    random.seed(11); core=land.buffer(-0.0016); bx0,by0,bx1,by1=land.bounds; trees=[]
    while len(trees)<230:
        p=Point(random.uniform(bx0,bx1),random.uniform(by0,by1))
        if core.contains(p): trees.append((X(p.x),Y(p.y)))
    trees.sort(key=lambda t:t[1])
    o.append('<g>'+''.join('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#0d2a1c" opacity=".35"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#2c6e45"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#5fae6a"/>'%(x+2.2*u,y+2.4*u,4*u,2.2*u,x,y,3.6*u,x-1.1*u,y-1.2*u,1.9*u) for x,y in trees)+'</g>')
    if labels:
        # ---- miniature landmark models (mini.py), placed on their true spots, back ones drawn first
        import mini; mini.MAP=True
        spots=[('fort',-64.6735,32.3905,1.25),('stgeorges',-64.6775,32.3800,1.2),('stdavids',-64.6517,32.3639,1.45),('dockyard',-64.8340,32.3240,1.15),('hamilton',-64.7800,32.2935,1.2),('horseshoe',-64.8215,32.2545,1.2),('gibbs',-64.8347,32.2528,1.45)]
        for k,lon,lat,sc in sorted(spots,key=lambda t:-t[2]):
            x,y=P(lon,lat); o.append('<g transform="translate(%.1f %.1f) scale(%.2f)">%s</g>'%(x,y,sc*u,mini.ALL[k]()))
        # ---- a sloop under sail, shaded
        bx,by=640*u,H-92*u
        o.append('<g transform="translate(%.1f %.1f) scale(%.2f)"><ellipse cx="4" cy="22" rx="34" ry="5" fill="#06152e" opacity=".35"/><path d="M-28 8 h56 l-10 12 h-36 z" fill="#6b3f2a"/><path d="M-28 8 h56 l-2.500 3 h-51 z" fill="#8a5a3c"/><path d="M0 6 V-48 L26 2 Z" fill="#fff8e6"/><path d="M0 6 V-48 L9 2 Z" fill="#e3d9c0"/><path d="M-3 4 V-38 L-22 2 Z" fill="#ff8fb6"/><path d="M-46 26 q8 -5 16 0 t16 0 t16 0 t16 0 t16 0" fill="none" stroke="#eaffff" stroke-width="1.6" opacity=".7"/></g>'%(bx,by,u))
        # ---- compass rose, engraved
        cx,cy,R=892*u,H-128*u,56*u
        o.append('<g transform="translate(%.1f %.1f)" opacity=".92"><circle r="%.1f" fill="#0d2148" opacity=".45"/><circle r="%.1f" fill="none" stroke="#e9d39a" stroke-width="%.2f"/><circle r="%.1f" fill="none" stroke="#e9d39a" stroke-width="%.2f" stroke-dasharray="%.1f %.1f"/>'%(cx,cy,R*1.08,R,1.3*u,R*.8,1*u,1.5*u,4.5*u)
          +''.join('<path d="M0 %.1f L%.1f 0 L0 0Z" fill="#e9d39a" transform="rotate(%d)"/><path d="M0 %.1f L%.1f 0 L0 0Z" fill="#8f7a45" transform="rotate(%d)"/>'%(-R*k,R*.12,a,-R*k,-R*.12,a) for a,k in ((0,1.18),(90,1.0),(180,1.0),(270,1.0),(45,.6),(135,.6),(225,.6),(315,.6)))
          +'<text y="%.1f" text-anchor="middle" font-family="Cinzel, serif" font-weight="700" font-size="%.1f" fill="#e9d39a">N</text></g>'%(-R*1.3,20*u))
        # ---- names: engraved capitals set along the lie of the land
        names=[("ST GEORGE'S",712,52,-22),('HAMILTON',560,205,-34),("SMITH'S",690,468,-30),('DEVONSHIRE',590,548,-26),('PEMBROKE',420,396,-8),('PAGET',498,622,-22),('WARWICK',372,692,-14),('SOUTHAMPTON',168,722,-4),('SANDYS',74,410,-58)]
        for n,px,py,rot in names:
            o.append('<text transform="translate(%.1f %.1f) rotate(%d)" text-anchor="middle" font-family="Cinzel, serif" font-weight="700" font-size="%.1f" letter-spacing="%.1f" fill="#fdf3d8" stroke="#0e2440" stroke-width="%.2f" paint-order="stroke" opacity=".95">%s</text>'%(px*u,py*u,rot,17*u,4.2*u,3.2*u,n.replace("'","&#39;")))
        for n,px,py,rot,sz in [('Great Sound',250,452,-30,15),('Harrington Sound',668,330,0,12),('Castle Harbour',800,262,0,13),('North Shore',430,300,-30,15),('South Shore',640,600,-28,15)]:
            o.append('<text transform="translate(%.1f %.1f) rotate(%d)" text-anchor="middle" font-family="IM Fell English, serif" font-style="italic" font-size="%.1f" fill="#d7f6ff" opacity=".85">%s</text>'%(px*u,py*u,rot,sz*u,n))
        o.append('<text x="%.1f" y="%.1f" font-family="Cinzel, serif" font-weight="700" letter-spacing="%.1f" font-size="%.1f" fill="#f3dfa6" stroke="#0e2440" stroke-width="%.2f" paint-order="stroke">BERMUDA</text>'%(44*u,96*u,6*u,62*u,5*u))
        o.append('<text x="%.1f" y="%.1f" font-family="IM Fell English, serif" font-style="italic" font-size="%.1f" fill="#d7f6ff">The Somers Isles, 32&#176; N 64&#176; W</text>'%(48*u,128*u,19*u))
    # clouds with shadows, then a dark vignette and a ruled border
    for cx,cy,sc,cls in [(300,150,1.0,'c1'),(820,560,1.25,'c2'),(120,620,.8,'c1')]:
        o.append('<g class="%s" transform="translate(%.1f %.1f) scale(%.2f)"><g fill="#06152e" opacity=".22" filter="url(#puff)" transform="translate(26 34)"><ellipse rx="56" ry="15"/><ellipse cx="-30" cy="6" rx="34" ry="11"/></g><g fill="#ffffff" opacity=".8" filter="url(#puff)"><ellipse rx="54" ry="15"/><ellipse cx="-28" cy="5" rx="34" ry="12"/><ellipse cx="18" cy="-9" rx="28" ry="12"/></g></g>'%(cls,cx*u,cy*u,sc*u))
    o.append('<rect width="%d" height="%d" fill="url(#vig)"/>'%(W,H))
    o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="#e9d39a" stroke-width="%.2f" opacity=".8"/><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="#e9d39a" stroke-width="%.2f" opacity=".55"/>'%(10*u,10*u,W-20*u,H-20*u,2.2*u,16*u,16*u,W-32*u,H-32*u,.9*u))
    o.append('</svg>')
    return ''.join(o),H,P
if __name__=='__main__':
    s,H,P=art(1000); open('map2.svg','w').write(s); print(len(s),H)
