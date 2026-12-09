import base64,sys
sys.path.insert(0,'.'); import art2
def b64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
def art(W=1000,labels=True,minis=False):
    import re
    s,H,P=art2.art(W,labels=labels)
    # sea: real depth picture in place of the flat gradient and the blurred shallow bands
    a=s.index('<rect width="%d" height="%d" fill="url(#sea)"/>'%(W,H)); b=s.index('<rect width="%d" height="%d" filter="url(#seatex)"'%(W,H))
    s=s[:a]+'<image href="%s" width="%d" height="%d" preserveAspectRatio="none"/>'%(b64('sea.png'),W,H)+s[b:]
    s=s.replace('filter="url(#seatex)" opacity=".5"','filter="url(#seatex)" opacity=".28"')
    # land: real height picture clipped to the drawn coast, in place of flat greens and the fake rise
    a=s.index('fill="#3f8f5a"/>')+len('fill="#3f8f5a"/>'); b=s.index('<path d="',s.index('style="mix-blend-mode:soft-light"')-9000)
    a2=s.index('<rect width="%d" height="%d" filter="url(#landtex)"'%(W,H)); 
    s=s[:a]+'<image href="%s" width="%d" height="%d" preserveAspectRatio="none" clip-path="url(#lc)"/>'%(b64('land.png'),W,H)+s[a2:]
    s=s.replace('filter="url(#landtex)" clip-path="url(#lc)" opacity=".75"','filter="url(#landtex)" clip-path="url(#lc)" opacity=".35"')
    s=re.sub(r'<path d="[^"]*" filter="url\(#relief\)" style="mix-blend-mode:soft-light" opacity=".95"/>','',s)
    if not minis:
        a=s.find('<g><g transform="translate'); 
    return s,H,P
if __name__=='__main__':
    s,H,P=art(1000); open('map3.svg','w').write(s); print(len(s),H)
