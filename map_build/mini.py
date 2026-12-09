# Miniature landmark models for the painted map, drawn as small isometric dioramas.
# Light comes from the upper left: tops lightest, left faces lit, right faces in shade.
import math
A,B=0.866,0.5
def pt(x,y,z=0): return (A*(x-y), -B*(x+y)-z)
def P(ps,fill,stroke='#2a2f36',sw=.35,op=1,extra=''):
    return '<path d="M'+' L'.join('%.2f %.2f'%p for p in ps)+'Z" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"%s%s/>'%(fill,stroke,sw,(' opacity="%s"'%op) if op!=1 else '',extra)
def shade(c,f):
    r,g,b=int(c[1:3],16),int(c[3:5],16),int(c[5:7],16)
    if f<1: r,g,b=[int(v*f) for v in (r,g,b)]
    else: r,g,b=[int(v+(255-v)*(f-1)) for v in (r,g,b)]
    return '#%02x%02x%02x'%(min(r,255),min(g,255),min(b,255))
def block(x,y,z,dx,dy,dz,c,top=None):
    t=top or shade(c,1.25)
    return (P([pt(x,y,z),pt(x,y+dy,z),pt(x,y+dy,z+dz),pt(x,y,z+dz)],shade(c,1.0))      # left face (x = x0), lit
           +P([pt(x,y,z),pt(x+dx,y,z),pt(x+dx,y,z+dz),pt(x,y,z+dz)],shade(c,.74))      # right face (y = y0), shade
           +P([pt(x,y,z+dz),pt(x+dx,y,z+dz),pt(x+dx,y+dy,z+dz),pt(x,y+dy,z+dz)],t))
def win_r(x,y,z,w,h,c='#2b3a4a',arch=False):   # window on a right face (y fixed), x runs right
    ps=[pt(x,y,z),pt(x+w,y,z),pt(x+w,y,z+h),pt(x,y,z+h)]
    if arch: ps=[pt(x,y,z),pt(x+w,y,z),pt(x+w,y,z+h*.7),pt(x+w*.5,y,z+h),pt(x,y,z+h*.7)]
    return P(ps,c,'#1c242c',.2)
def win_l(x,y,z,w,h,c='#3d5166',arch=False):   # window on a left face (x fixed), y runs left
    ps=[pt(x,y,z),pt(x,y+w,z),pt(x,y+w,z+h),pt(x,y,z+h)]
    if arch: ps=[pt(x,y,z),pt(x,y+w,z),pt(x,y+w,z+h*.7),pt(x,y+w*.5,z+h),pt(x,y,z+h*.7)]
    return P(ps,c,'#1c242c',.2)
def wins_r(x,y,z,dx,n,w,h,**k): 
    gap=(dx-n*w)/(n+1); return ''.join(win_r(x+gap+i*(w+gap),y,z,w,h,**k) for i in range(n))
def wins_l(x,y,z,dy,n,w,h,**k):
    gap=(dy-n*w)/(n+1); return ''.join(win_l(x,y+gap+i*(w+gap),z,w,h,**k) for i in range(n))
def gable_x(x,y,z,dx,dy,r,c='#fbfbf7',wall='#ffffff',steps=3):   # ridge runs along x; white stepped Bermuda roof
    ym=y+dy/2; o=P([pt(x,y,z),pt(x,y+dy,z),pt(x,ym,z+r)],shade(wall,1.0))
    o+=P([pt(x,y+dy,z),pt(x+dx,y+dy,z),pt(x+dx,ym,z+r),pt(x,ym,z+r)],shade(c,1.0))
    o+=P([pt(x,y,z),pt(x+dx,y,z),pt(x+dx,ym,z+r),pt(x,ym,z+r)],shade(c,.86))
    for i in range(1,steps+1):
        f=i/(steps+1.0); a=pt(x,y+(ym-y)*f,z+r*f); b=pt(x+dx,y+(ym-y)*f,z+r*f)
        o+='<path d="M%.2f %.2f L%.2f %.2f" stroke="#aab3ba" stroke-width=".3"/>'%(a+b)
    return o
def gable_y(x,y,z,dx,dy,r,c='#fbfbf7',wall='#ffffff',steps=3):   # ridge runs along y
    xm=x+dx/2; o=P([pt(x,y,z),pt(x+dx,y,z),pt(xm,y,z+r)],shade(wall,.74))
    o+=P([pt(x+dx,y,z),pt(x+dx,y+dy,z),pt(xm,y+dy,z+r),pt(xm,y,z+r)],shade(c,.8),op=1)
    o+=P([pt(x,y,z),pt(x,y+dy,z),pt(xm,y+dy,z+r),pt(xm,y,z+r)],shade(c,1.0))
    for i in range(1,steps+1):
        f=i/(steps+1.0); a=pt(x+(xm-x)*f,y,z+r*f); b=pt(x+(xm-x)*f,y+dy,z+r*f)
        o+='<path d="M%.2f %.2f L%.2f %.2f" stroke="#aab3ba" stroke-width=".3"/>'%(a+b)
    return o
def pyramid(x,y,z,dx,dy,r,c):
    ap=pt(x+dx/2,y+dy/2,z+r)
    return P([pt(x,y,z),pt(x,y+dy,z),ap],shade(c,1.0))+P([pt(x,y,z),pt(x+dx,y,z),ap],shade(c,.72))
def tower_round(x,y,z,r0,r1,h,c,gid):   # tapering round tower with a soft shadow side
    cx,cy=pt(x,y,z); tx,ty=pt(x,y,z+h); w0,w1=r0*1.2,r1*1.2
    return ('<path d="M%.2f %.2f A%.2f %.2f 0 0 0 %.2f %.2f L%.2f %.2f A%.2f %.2f 0 0 1 %.2f %.2f Z" fill="url(#%s)" stroke="#2a2f36" stroke-width=".35"/>'%(cx-w0,cy,w0,w0*.45,cx+w0,cy,tx+w1,ty,w1,w1*.45,tx-w1,ty,gid)
           +'<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="%s" stroke="#2a2f36" stroke-width=".3"/>'%(tx,ty,w1,w1*.45,shade(c,1.2)))
def palm(x,y,h=9):
    bx,by=pt(x,y,0); tx,ty=bx+1.2,by-h
    o='<path d="M%.2f %.2f Q%.2f %.2f %.2f %.2f" fill="none" stroke="#7a5a3a" stroke-width="1" stroke-linecap="round"/>'%(bx,by,bx-.8,by-h*.5,tx,ty)
    for dx,dy in ((-5,-1),(-4,2.5),(5,-1),(4.2,2.5),(-1.5,-4),(2,-4)):
        o+='<path d="M%.2f %.2f Q%.2f %.2f %.2f %.2f" fill="none" stroke="%s" stroke-width="1.25" stroke-linecap="round"/>'%(tx,ty,tx+dx*.5,ty+dy*.5-1.6,tx+dx,ty+dy,'#2f8a4e' if dy>0 else '#4fb268')
    return o
def tree(x,y,s=1):
    bx,by=pt(x,y,0)
    return '<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="#0c2417" opacity=".3"/><circle cx="%.2f" cy="%.2f" r="%.2f" fill="#2c6e45"/><circle cx="%.2f" cy="%.2f" r="%.2f" fill="#62b36e"/>'%(bx+1.4*s,by+.6*s,3*s,1.3*s,bx,by-2.6*s,3*s,bx-.9*s,by-3.5*s,1.7*s)
MAP=False
def ground(rx,ry,c='#8fca7a',rim='#f3d9b6',dy=0):
    if MAP: return '<ellipse cx="4" cy="%.1f" rx="%.1f" ry="%.1f" fill="#06150e" opacity=".4" filter="url(#puff)"/>'%(dy+3,rx*.8,ry*.75)
    return '<ellipse cx="3" cy="%.1f" rx="%.1f" ry="%.1f" fill="#06150e" opacity=".42" filter="url(#puff)"/><ellipse cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/><ellipse cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>'%(dy+3.5,rx*1.02,ry*1.05,dy,rx,ry,rim,dy-.6,rx*.9,ry*.86,c)
def flag(x,y,z,h=7,c='#d6344f'):
    a=pt(x,y,z); b=pt(x,y,z+h)
    return '<path d="M%.2f %.2f L%.2f %.2f" stroke="#3a3a3a" stroke-width=".4"/><path d="M%.2f %.2f l5 1.2 l-5 1.6 z" fill="%s" stroke="#2a2f36" stroke-width=".2"/>'%(a+b+(b[0],b[1],c))
DEFS='''<linearGradient id="gw" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#f1efe8"/><stop offset="1" stop-color="#a9a79f"/></linearGradient>
<linearGradient id="gs" x1="0" x2="1"><stop offset="0" stop-color="#e6dcc4"/><stop offset=".55" stop-color="#cdbf9f"/><stop offset="1" stop-color="#8d8168"/></linearGradient>
<linearGradient id="gr" x1="0" x2="1"><stop offset="0" stop-color="#f06a80"/><stop offset=".55" stop-color="#d6344f"/><stop offset="1" stop-color="#8f1f33"/></linearGradient>'''
def lantern(x,y,z,r):
    a=pt(x,y,z); w=r*1.2
    return ('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="#22262e"/>'%(a[0]-w*1.5,a[1]-1,w*3,1.2)
          +'<path d="M%.2f %.2f h%.2f v-4.200 h%.2f z" fill="#ffe89a" stroke="#22262e" stroke-width=".3"/>'%(a[0]-w,a[1]-1,w*2,-w*2)
          +'<path d="M%.2f %.2f v-4.200 M%.2f %.2f v-4.200" stroke="#22262e" stroke-width=".3"/>'%(a[0]-w*.33,a[1]-1,a[0]+w*.33,a[1]-1)
          +'<path d="M%.2f %.2f q%.2f -4.500 %.2f 0 z" fill="#3a3f49" stroke="#22262e" stroke-width=".3"/><path d="M%.2f %.2f v-2.200" stroke="#22262e" stroke-width=".4"/>'%(a[0]-w*1.15,a[1]-5.2,w*1.15,w*2.3,a[0],a[1]-7.3)
          +'<path class="beam" d="M%.2f %.2f l46 -13 v24 z" fill="#fff3a6" opacity=".5" filter="url(#puff)"/>'%(a[0],a[1]-3.2))
def gibbs():      # Gibbs Hill Lighthouse: tall white cast iron tower on its hill, keeper's cottage beside it
    o=ground(22,9)
    o+=block(-12,2,0,9,7,5,'#ffe9a8')+gable_x(-12,2,5,9,7,3.2)+win_r(-9.5,2,1,2,2.8)+win_r(-6,2,1,2,2.8)
    o+=tree(9,-6)+tree(12,-1,.8)+palm(-2,-9,8)
    o+=tower_round(0,0,0,4.2,2.6,34,'#ffffff','gw')
    for z,w in ((8,1.2),(17,1.1),(26,1.0)):
        a=pt(.9,0,z); o+='<rect x="%.2f" y="%.2f" width="%.2f" height="1.800" fill="#2b3a4a"/>'%(a[0]-w*.5-1.2,a[1],w)
    a=pt(0,0,0); o+='<path d="M%.2f %.2f v-3.600 q1.300 -1.600 2.600 0 v3.600 z" fill="#5a4030" stroke="#2a2f36" stroke-width=".25"/>'%(a[0]-2.6,a[1]+1.6)
    return o+lantern(0,0,34,2.6)
def stdavids():   # St David's Lighthouse: white stone tower with a red band
    o=ground(17,7)+tree(-8,4,.9)+tree(8,-5,.8)
    o+=tower_round(0,0,0,3.8,3.0,22,'#ffffff','gw')
    a=pt(0,0,9); o+='<path d="M%.2f %.2f a4.200 1.900 0 0 0 8.400 0 v-5 a4 1.800 0 0 1 -8.400 0 z" fill="url(#gr)" stroke="#2a2f36" stroke-width=".3"/>'%(a[0]-4.2,a[1])
    return o+lantern(0,0,22,3.0)
def hamilton():   # Hamilton: cathedral tower, City Hall, Front Street's pastel verandah buildings, a ferry at the dock
    o=ground(40,15,'#9bd085')
    cols=['#f7a9c0','#ffe08a','#9bdcf2','#b6efc0','#ffc9a0','#d9c2f2']
    # back row
    for i,(c,h) in enumerate(zip(cols[3:]+cols[:1],(7,9,7,8))):
        x=-20+i*9.5; o+=block(x,10,0,8.5,7,h,c)+gable_x(x,10,h,8.5,7,3)+wins_r(x,10,h-4.5,8.5,2,1.8,2.6)+wins_r(x,10,1,8.5,2,1.8,2.6)
    # cathedral: nave with gable and the square gothic tower with pinnacles
    o+=block(2,2,0,17,8,9,'#d9d2c2')+gable_x(2,2,9,17,8,5,c='#9a9486',wall='#d9d2c2',steps=0)+wins_r(2,2,2,17,5,1.6,5,arch=True,c='#34506e')
    o+=block(-5,3,0,7,7,23,'#e3dccb')+wins_r(-5,3,13,7,2,1.5,5,arch=True)+wins_l(-5,3,13,7,2,1.5,5,arch=True)+win_r(-2.8,3,2,2.6,6,arch=True,c='#4a3526')
    for dx,dy in ((0,0),(6,0),(0,6),(6,6)): o+=block(-5+dx,3+dy,23,1,1,3.2,'#e3dccb')
    # City Hall: white, with its tall slim tower
    o+=block(-24,0,0,14,9,7,'#ffffff')+gable_x(-24,0,7,14,9,3.6)+wins_r(-24,0,2,14,4,1.7,3.2,arch=True)
    o+=block(-19,2.5,7,4,4,15,'#ffffff')+pyramid(-19,2.5,22,4,4,5,'#cfd6db')+win_r(-17.9,2.5,16,1.8,3,arch=True)
    # Front Street: two storey shops with verandahs on posts
    for i,c in enumerate(cols):
        x=-27+i*9.2; h=8 if i%2 else 9.5
        o+=block(x,-9,0,8.6,6,h,c)+gable_x(x,-9,h,8.6,6,2.6)
        o+=wins_r(x,-9,h-4,8.6,3,1.5,2.6)
        o+=P([pt(x,-11.2,4.2),pt(x+8.6,-11.2,4.2),pt(x+8.6,-9,4.6),pt(x,-9,4.6)],'#ffffff')      # verandah roof
        for k in (0.3,4.3,8.3): 
            a=pt(x+k,-11.2,0); b=pt(x+k,-11.2,4.2); o+='<path d="M%.2f %.2f L%.2f %.2f" stroke="#ffffff" stroke-width=".55"/>'%(a+b)
        o+=wins_r(x,-9,.6,8.6,2,2.2,3,c='#3a2c22')
    for x,y in ((-33,-3),(31,3),(33,-7)): o+=palm(x,y,9)
    # the ferry at the dock
    a=pt(6,-19,0); o+='<g transform="translate(%.2f %.2f)"><path d="M-9 0 l18 -10.400 l3 1.200 l-1 3.400 l-17 9.800 l-4 -1.200 z" fill="#f4f6f8" stroke="#2a2f36" stroke-width=".3"/><path d="M-7 -1.500 l14 -8.100 v-2.600 l-14 8.100 z" fill="#2b6cb0" stroke="#2a2f36" stroke-width=".25"/><path d="M-5 -5.400 l10 -5.800 v-2 l-10 5.800 z" fill="#ffffff" stroke="#2a2f36" stroke-width=".25"/></g>'%a
    return o
def dockyard():   # Royal Naval Dockyard: the Clocktower storehouse with its twin towers, and the Commissioner's House
    o=ground(36,13,'#b9c79a','#cdbf9f')
    S='#d8cba9'
    o+=block(8,6,0,13,10,8,'#efe6d0')+P([pt(7,5,8),pt(22,5,8),pt(22,17,8),pt(7,17,8)],'#ffffff')+wins_r(8,6,4.2,13,4,1.5,2.8)+wins_r(8,6,.8,13,4,1.5,2.6)
    o+=block(9.5,7.500,8.3,10,7,5,'#efe6d0')+gable_x(9.5,7.500,13.3,10,7,3,c='#8d98a3',steps=0)+wins_r(9.5,7.500,9.5,10,3,1.5,2.6)+flag(14.5,11,16.3,7)
    o+=block(-24,-4,0,34,9,9,S)+gable_x(-24,-4,9,34,9,3.4,c='#7d8792',wall=S,steps=0)
    o+=wins_r(-24,-4,5.2,34,9,1.7,2.8,arch=True)+wins_r(-24,-4,.8,34,9,1.9,3.4,arch=True,c='#2e2a24')
    for x in (-21,3):
        o+=block(x,-4.500,0,6,6,25,shade(S,1.06))+wins_r(x,-4.500,11,6,1,1.8,4,arch=True)
        a=pt(x+3,-4.500,20.5); o+='<circle cx="%.2f" cy="%.2f" r="1.900" fill="#fffaf0" stroke="#2a2f36" stroke-width=".35"/><path d="M%.2f %.2f v-1.300 M%.2f %.2f h.900" stroke="#2a2f36" stroke-width=".3"/>'%(a[0],a[1],a[0],a[1],a[0],a[1])
        o+=pyramid(x-.4,-4.900,25,6.8,6.8,6.5,'#6d7781')
    o+=block(-30,-12,0,60,2,3,'#b3a688')+''.join(block(-30+i*7.4,-12,3,3,2,1.2,'#b3a688') for i in range(9))   # the rampart
    a=pt(-10,-17,0); o+='<g transform="translate(%.2f %.2f)"><path d="M-8 0 l14 -8 l3 .800 l-1.600 2.800 l-12 7 l-3.600 -1 z" fill="#5a3a26" stroke="#2a2f36" stroke-width=".3"/><path d="M0 -3 v-15 l8 11 z" fill="#fff8e6" stroke="#2a2f36" stroke-width=".25"/><path d="M-1 -2.600 v-11 l-6 9.600 z" fill="#ffd9e6" stroke="#2a2f36" stroke-width=".25"/></g>'%a
    return o+palm(26,-3,8)+palm(-29,4,8)
def stgeorges():  # St George's: St Peter's Church on its steps, the roofless Unfinished Church, old town houses
    o=ground(32,12,'#9bd085')
    G='#b9b3a6'
    o+=block(8,10,0,15,8,11,G,top='#6f8f5a')                                       # Unfinished Church: walls, no roof
    o+=wins_r(8,10,2,15,4,2,7,arch=True,c='#7fc0e8')+P([pt(8,10,11),pt(8,18,11),pt(8,14,16)],shade(G,1.0))+win_l(8,12.4,3,3.2,8,arch=True,c='#7fc0e8')
    for x in (8,22): o+=block(x,10,11,1,1,3,G)
    o+=block(-30,6,0,8,7,6,'#f7a9c0')+gable_x(-30,6,6,8,7,3)+wins_r(-30,6,1.5,8,2,1.8,2.6)
    o+=block(-21,11,0,8,7,7,'#ffe08a')+gable_x(-21,11,7,8,7,3)+wins_r(-21,11,2,8,2,1.8,2.8)
    o+=block(-4,12,0,8,7,6,'#9bdcf2')+gable_x(-4,12,6,8,7,3)+wins_r(-4,12,1.5,8,2,1.8,2.6)
    W='#ffffff'
    o+=block(-12,-2,0,16,9,8,W)+gable_x(-12,-2,8,16,9,4.2)+wins_r(-12,-2,2,16,4,1.7,4,arch=True,c='#3a2c22')
    o+=block(-18,0,0,6,6,17,W)+pyramid(-18.3,-.300,17,6.6,6.6,4.5,'#e3e8ec')+win_r(-16,0,10,2,3.5,arch=True)+win_r(-16.2,0,1,2.4,4.6,arch=True,c='#6a2f2f')
    for i in range(5): o+=block(-17+i*.0,-2-(i+1)*1.25,0,24,1.25,3-i*.6,'#e9e4d8')   # the wide steps
    for i,c in enumerate(('#f7a9c0','#ffe08a','#9bdcf2')):
        x=-28+i*0; y=8+i*0
    return o+palm(-33,-2,8)+palm(26,2,8)+tree(28,8,.9)
def fort():       # Fort St Catherine: sloped stone ramparts round a keep, guns facing the sea, a flag
    o=ground(22,9,'#a9c58c','#cdbf9f')
    S='#bfb294'
    o+=P([pt(-13,-9),pt(13,-9),pt(11,-7,5),pt(-11,-7,5)],shade(S,.72))+P([pt(-13,-9),pt(-13,9),pt(-11,7,5),pt(-11,-7,5)],shade(S,1.0))
    o+=P([pt(-11,-7,5),pt(11,-7,5),pt(11,7,5),pt(-11,7,5)],'#93b27c')
    o+=block(-11,-7,5,22,1.2,1.4,S)+block(-11,-7,5,1.2,14,1.4,S)
    o+=block(-5,-2,5,10,7,6,shade(S,1.08))+wins_r(-5,-2,7,10,3,1.4,2.4,arch=True)+block(-5.3,-2.300,11,10.6,7.6,.8,S)
    for x in (-8,-2,5): 
        a=pt(x,-6.200,6.6); o+='<path d="M%.2f %.2f l3.400 1.900" stroke="#1f2328" stroke-width="1.100" stroke-linecap="round"/><circle cx="%.2f" cy="%.2f" r=".800" fill="#1f2328"/>'%(a[0],a[1],a[0],a[1]+.9)
    return o+flag(0,1.5,11.8,8)+tree(-16,6,.8)
def horseshoe():  # Horseshoe Bay: pink sand, limestone rocks, a striped umbrella
    o='<ellipse cx="2" cy="3" rx="17" ry="6.500" fill="#06150e" opacity=".3" filter="url(#puff)"/><ellipse rx="16" ry="6" fill="#ffc9d6"/><path d="M-16 0 a16 6 0 0 0 32 0 q-16 5 -32 0z" fill="#8fe9e0" opacity=".9"/>'
    o+='<path d="M-15 -1 q1 -8 6 -7 q4 -5 8 0 q3 2 1 6 z" fill="#b9ad96" stroke="#2a2f36" stroke-width=".3"/><path d="M-13 -2 q1 -5 4.500 -5 q2 -2 4 0" fill="none" stroke="#e6dcc4" stroke-width=".6"/>'
    o+='<path d="M6 -1 v-8" stroke="#5a4030" stroke-width=".5"/><path d="M-.500 -8 q6.500 -7 13 0 z" fill="#ff4f7b" stroke="#2a2f36" stroke-width=".3"/><path d="M3.800 -8 q2.200 -5.400 2.200 -3.300 q0 -2 2.200 3.300 z" fill="#ffffff"/>'
    return o
ALL={'gibbs':gibbs,'stdavids':stdavids,'hamilton':hamilton,'dockyard':dockyard,'stgeorges':stgeorges,'fort':fort,'horseshoe':horseshoe}
if __name__=='__main__':
    cells=''.join('<g transform="translate(%d %d) scale(4)">%s</g>'%(170+(i%3)*330,230+(i//3)*250,f()) for i,f in enumerate(ALL.values()))
    open('mini.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 800" width="1000" height="800"><defs>'+DEFS+'<filter id="puff" x="-60%" y="-120%" width="220%" height="340%"><feGaussianBlur stdDeviation="2"/></filter></defs><rect width="1000" height="800" fill="#3f8f5a"/>'+cells+'</svg>')
