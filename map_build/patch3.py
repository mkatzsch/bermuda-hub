m=open('mini.py').read()
def rep(a,b):
    global m; assert m.count(a)==1,a[:50]; m=m.replace(a,b)
a=m.index("    o+=block(-30,6,0,8,7,6,'#f7a9c0')"); b=m.index("    return o+palm(-33,-2,8)+palm(26,2,8)")
houses=m[a:b]; m=m[:a]+m[b:]
rep("    W='#ffffff'\n    o+=block(-12,-2,0,16,9,8,W)", houses+"    W='#ffffff'\n    o+=block(-12,-2,0,16,9,8,W)")
rep("def ground(rx,ry,c='#8fca7a',rim='#f3d9b6',dy=0):\n","MAP=False\ndef ground(rx,ry,c='#8fca7a',rim='#f3d9b6',dy=0):\n    if MAP: return '<ellipse cx=\"4\" cy=\"%.1f\" rx=\"%.1f\" ry=\"%.1f\" fill=\"#06150e\" opacity=\".4\" filter=\"url(#puff)\"/>'%(dy+3,rx*.8,ry*.75)\n")
open('mini.py','w').write(m)
s=open('art2.py').read()
a=s.index("        # ---- miniature landmarks"); b=s.index("        # ---- a sloop under sail")
s=s[:a]+'''        # ---- miniature landmark models (mini.py), placed on their true spots, back ones drawn first
        import mini; mini.MAP=True
        spots=[('fort',-64.6735,32.3905,1.25),('stgeorges',-64.6775,32.3800,1.2),('stdavids',-64.6517,32.3639,1.45),('dockyard',-64.8340,32.3240,1.15),('hamilton',-64.7800,32.2935,1.2),('horseshoe',-64.8230,32.2510,1.3),('gibbs',-64.8347,32.2528,1.45)]
        for k,lon,lat,sc in sorted(spots,key=lambda t:-t[2]):
            x,y=P(lon,lat); o.append('<g transform="translate(%.1f %.1f) scale(%.2f)">%s</g>'%(x,y,sc*u,mini.ALL[k]()))
'''+s[b:]
assert s.count('<clipPath id="lc">')==1
s=s.replace('<clipPath id="lc">','MINIDEFS<clipPath id="lc">')
k="%(0.012/u,0.03/u,22*u,9*u,7*u,0.05/u,5.5*u,7*u,3.2*u,5*u,6*u,LP))"
assert s.count(k)==1
s=s.replace(k,k[:-1]+".replace('MINIDEFS',__import__('mini').DEFS))")
s=s.replace("('PEMBROKE',408,408,-8)","('PEMBROKE',420,396,-8)")
open('art2.py','w').write(s)
