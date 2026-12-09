"""
De Rock: old_chart.py, draws the whole Bermuda reef platform as an old sea chart, from real data
Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub
Version: 0.1
Last Updated: 2026-12-08
Change Log
0.1 (2026-12-08): first mock ups. Three looks from one script: antique, treasure, night.
Dependencies: numpy, scipy, matplotlib, shapely, Pillow. Fonts: IM Fell English, IM Fell English SC, Pirata One (SIL Open Font Licence).
Inputs: dem.npz (cut of the NOAA Bermuda 3 arc-second coastal elevation model), BMU_ADM0.geojson (geoBoundaries, CC BY 4.0),
        explore.json (the wreck cards). Credits owed on any page that shows the result: NOAA NCEI and geoBoundaries.
Real: depths, soundings, the reef, the coast, the hills, every wreck position. Decoration: the paper, the compass rose,
      the rhumb lines, the little ship.
"""
import json, math, sys, os
import numpy as np
from scipy import ndimage as ndi
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Polygon as MPoly, Circle, Rectangle
from matplotlib.collections import PatchCollection, LineCollection
from matplotlib.colors import LinearSegmentedColormap, to_rgba
from shapely.geometry import shape
from PIL import Image, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, 'fonts', 'gf', 'ofl')
F_RM = fm.FontProperties(fname=os.path.join(FD, 'imfellenglish', 'IMFeENrm28P.ttf'))
F_IT = fm.FontProperties(fname=os.path.join(FD, 'imfellenglish', 'IMFeENit28P.ttf'))
F_SC = fm.FontProperties(fname=os.path.join(FD, 'imfellenglishsc', 'IMFeENsc28P.ttf'))
F_PI = fm.FontProperties(fname=os.path.join(FD, 'pirataone', 'PirataOne-Regular.ttf'))

LON0, LON1, LAT0, LAT1 = -65.06, -64.56, 32.170, 32.540
KX, KY = 93.9, 110.9                                  # km for one degree here
PX_W = 1500
PX_H = round(PX_W * (LAT1-LAT0)*KY / ((LON1-LON0)*KX))

THEMES = {
    'antique':  dict(paper='#ead9b0', ink='#4a3421', soft='#8a6a45', shallow='#9fc7b8', mid='#c9dcc0', land='#d9b36a', land2='#b98a45', red='#a5321f',
                     title=F_SC, grain=1.0, burn=0.35, night=False),
    'treasure': dict(paper='#d9b979', ink='#33200f', soft='#6d4a25', shallow='#8fb7a0', mid='#c6c79a', land='#c79a4c', land2='#8f6226', red='#8e1b12',
                     title=F_PI, grain=1.6, burn=0.75, night=False),
    'night':    dict(paper='#0c1830', ink='#e6c877', soft='#a48a4a', shallow='#1f6f78', mid='#16425a', land='#3a3320', land2='#6b5a2a', red='#ff7a59',
                     title=F_SC, grain=0.35, burn=0.0, night=True),
}

PLACES = [("St George's", -64.678, 32.3825, 'c'), ('Hamilton', -64.783, 32.2955, 'c'), ('Dockyard', -64.835, 32.3275, 'c'), ('Somerset', -64.868, 32.297, 'c'),
          ('Flatts', -64.738, 32.3215, 'c'), ("St David's", -64.652, 32.365, 'c')]
WATERS = [('Great|Sound', -64.836, 32.276, 0, 9), ('Harrington|Sound', -64.722, 32.337, 0, 8), ('Castle Harbour', -64.685, 32.345, 0, 8),
          ('N O R T H   R O C K', -64.772, 32.496, 0, 9), ('T H E   N O R T H   L A G O O N', -64.80, 32.405, 18, 13),
          ('S O U T H   S H O R E', -64.762, 32.262, 17, 9), ('A T L A N T I C   O C E A N', -64.835, 32.192, 0, 15),
          ('W E S T E R N   L E D G E', -64.985, 32.325, 72, 10), ('N O R T H   E A S T   B R E A K E R S', -64.645, 32.468, -35, 9)]


def P(lon, lat):
    return (lon-LON0)/(LON1-LON0)*PX_W, (LAT1-lat)/(LAT1-LAT0)*PX_H


def paper_texture(rng, th):
    """Noise at several sizes, a darker edge, a few stains and two fold lines. Returns an RGB image to multiply over the chart."""
    h, w = PX_H, PX_W
    t = np.zeros((h, w))
    for size, amp in ((2, .05), (9, .06), (40, .07), (160, .09)):
        t += ndi.gaussian_filter(rng.standard_normal((h, w)), size) * amp * size**0.55
    t = t / np.abs(t).max() * 0.16 * th['grain']
    yy, xx = np.mgrid[0:h, 0:w]
    edge = np.minimum.reduce([xx, w-1-xx, yy, h-1-yy]) / (min(w, h)*0.16)
    burn = (1 - np.clip(edge, 0, 1))**2.2 * th['burn']
    for _ in range(7):                                                     # stains
        cx, cy, r = rng.uniform(0, w), rng.uniform(0, h), rng.uniform(60, 220)
        ring = np.exp(-((np.hypot(xx-cx, yy-cy)-r)/14)**2) * 0.05 + np.exp(-(np.hypot(xx-cx, yy-cy)/r)**2) * 0.035
        t -= ring * th['grain']
    fold = np.exp(-((xx - w*0.5)/2.2)**2) * 0.06 + np.exp(-((yy - h*0.5)/2.2)**2) * 0.06
    v = np.clip(1 + t - burn - fold*th['grain'], 0.25, 1.12)
    rgb = np.stack([v, v*(1-0.03*th['grain']) - burn*0.05, v*(1-0.07*th['grain']) - burn*0.12], -1)
    return Image.fromarray((np.clip(rgb, 0, 1)*255).astype('uint8'))


def build(theme, out, dem, coast, wrecks, seed=7):
    th = THEMES[theme]
    rng = np.random.default_rng(seed)
    d = np.load(dem)
    z, lat, lon = d['z'].astype(float), d['lat'], d['lon']
    fi = np.interp(np.linspace(LAT1, LAT0, PX_H), lat, np.arange(len(lat)))
    fj = np.interp(np.linspace(LON0, LON1, PX_W), lon, np.arange(len(lon)))
    Z = ndi.map_coordinates(z, np.meshgrid(fi, fj, indexing='ij'), order=1)
    Zs = ndi.gaussian_filter(Z, 2.2)
    depth = -Zs
    geo = json.load(open(coast))
    land_polys = [np.array([P(x, y) for x, y in ring[0]]) for g in geo['features'] for ring in shape(g['geometry']).__geo_interface__['coordinates']]
    from matplotlib.path import Path
    yy, xx = np.mgrid[0:PX_H, 0:PX_W]
    land = np.zeros((PX_H, PX_W), bool)
    for pg in land_polys:
        x0, y0, x1, y1 = [int(v) for v in (pg[:, 0].min()-1, pg[:, 1].min()-1, pg[:, 0].max()+2, pg[:, 1].max()+2)]
        x0, y0 = max(x0, 0), max(y0, 0)
        sub = Path(pg).contains_points(np.c_[xx[y0:y1, x0:x1].ravel(), yy[y0:y1, x0:x1].ravel()]).reshape(y1-y0, x1-x0)
        land[y0:y1, x0:x1] |= sub
    sea = ~land
    dist = ndi.distance_transform_edt(sea)                                   # pixels from land

    fig = plt.figure(figsize=(PX_W/100, PX_H/100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, PX_W); ax.set_ylim(PX_H, 0); ax.axis('off')
    fig.patch.set_facecolor(th['paper'])
    ink, soft = th['ink'], th['soft']

    # sea wash: shallow water tinted, deep water left as paper
    dd = np.clip(depth, 0, None)
    a = np.where(dd < 22, 0.80, np.where(dd < 70, 0.42, np.where(dd < 400, 0.14, 0.0)))
    a = ndi.gaussian_filter(a, 3) * sea
    wash = np.zeros((PX_H, PX_W, 4)); wash[..., :3] = to_rgba(th['shallow'])[:3]; wash[..., 3] = a
    mid = np.zeros((PX_H, PX_W, 4)); mid[..., :3] = to_rgba(th['mid'])[:3]; mid[..., 3] = ndi.gaussian_filter(((dd >= 22) & (dd < 400)).astype(float), 5) * 0.35 * sea
    ax.imshow(mid, extent=(0, PX_W, PX_H, 0), zorder=1); ax.imshow(wash, extent=(0, PX_W, PX_H, 0), zorder=1)

    # rhumb lines from two points, the way portolan charts were ruled
    roses = [P(-64.985, 32.487), P(-64.635, 32.232)]
    segs = []
    for cx, cy in roses:
        for k in range(32):
            an = k * math.pi/16
            segs.append([(cx, cy), (cx + math.cos(an)*3000, cy + math.sin(an)*3000)])
    ax.add_collection(LineCollection(segs, colors=soft, linewidths=0.55, alpha=0.30 if not th['night'] else 0.22, zorder=2))

    # depth lines and the reef
    cs = ax.contour(depth, levels=[10, 20, 50, 200, 1000, 2000], colors=soft, linewidths=[0.5, 0.6, 0.9, 1.1, 0.7, 0.6], alpha=0.75, zorder=3)
    reef = sea & (dd < 6.5) & (dist > 5)
    ys, xs = np.nonzero(reef)
    pick = rng.choice(len(xs), size=min(len(xs), 5200), replace=False)
    ax.scatter(xs[pick], ys[pick], s=rng.uniform(1.5, 7, len(pick)), marker='+', linewidths=0.55, color=ink, alpha=0.55, zorder=4)
    edge = reef & ~ndi.binary_erosion(reef, iterations=2)
    ys, xs = np.nonzero(edge); pick = rng.choice(len(xs), size=min(len(xs), 4200), replace=False)
    ax.scatter(xs[pick], ys[pick], s=0.9, color=ink, alpha=0.6, zorder=4)

    # soundings in fathoms, real depths
    for gx in np.arange(45, PX_W-30, 74):
        for gy in np.arange(50, PX_H-30, 62):
            x, y = int(gx + rng.uniform(-18, 18)), int(gy + rng.uniform(-16, 16))
            if not sea[y, x] or dist[y, x] < 16 or reef[y, x]: continue
            fa = dd[y, x] / 1.8288
            if fa < 1: continue
            ax.text(x, y, f'{fa:.0f}', fontproperties=F_IT, fontsize=7.2 if fa < 100 else 6.4, color=ink, alpha=0.62, ha='center', va='center', zorder=5)

    # waterlines hugging the coast, then the land with its hills
    for off, al, lw in ((3.5, .55, .6), (7.5, .40, .5), (12.5, .28, .45), (18.5, .18, .4)):
        ax.contour(dist, levels=[off], colors=ink, linewidths=lw, alpha=al, zorder=6)
    ax.add_collection(PatchCollection([MPoly(p, closed=True) for p in land_polys], facecolor=th['land'], edgecolor=ink, linewidths=1.1, zorder=7))
    hz = np.clip(Z, 0, None)
    gy_, gx_ = np.gradient(ndi.gaussian_filter(hz, 1.2))
    shade = np.clip((gx_ + gy_) * 0.09, -1, 1)                               # light from the north west
    hs = np.zeros((PX_H, PX_W, 4)); hs[..., :3] = to_rgba(th['land2'] if not th['night'] else '#000000')[:3]; hs[..., 3] = np.clip(shade, 0, 1) * 0.85 * land
    hl = np.zeros((PX_H, PX_W, 4)); hl[..., :3] = to_rgba('#fff3cf' if not th['night'] else th['ink'])[:3]; hl[..., 3] = np.clip(-shade, 0, 1) * 0.55 * land
    ax.imshow(hs, extent=(0, PX_W, PX_H, 0), zorder=8); ax.imshow(hl, extent=(0, PX_W, PX_H, 0), zorder=8)
    ax.add_collection(PatchCollection([MPoly(p, closed=True) for p in land_polys], facecolor='none', edgecolor=ink, linewidths=1.0, zorder=9))

    # names
    halo = dict(boxstyle='round,pad=0.12', fc=th['paper'], ec='none', alpha=0.0)
    for name, lo, la, rot, size in WATERS:
        x, y = P(lo, la)
        ax.text(x, y, name.replace('|', '\n'), fontproperties=F_IT if size < 10 else F_RM, fontsize=size, color=ink, alpha=0.85, ha='center', va='center', rotation=rot, linespacing=0.95, zorder=11)
    import matplotlib.patheffects as pe
    glow = [pe.withStroke(linewidth=3.2, foreground=th['paper'], alpha=0.85)]
    for name, lo, la, _ in PLACES:
        x, y = P(lo, la)
        ax.add_patch(Circle((x, y), 4.2, fc=th['red'], ec=ink, lw=0.8, zorder=12))
        ax.text(x+8, y-7, name, fontproperties=F_SC, fontsize=12.5, color=ink, ha='left', va='bottom', zorder=13, path_effects=glow)

    # wrecks: a red cross on the true spot, name and year beside it
    taken = []
    ws = sorted(wrecks, key=lambda w: (w['lat'], w['lon']))
    for w in ws:
        x, y = P(w['lon'], w['lat'])
        if not (20 < x < PX_W-20 and 20 < y < PX_H-20): continue
        r = 5.5
        ax.plot([x-r, x+r], [y-r, y+r], color=th['red'], lw=1.9, zorder=14, solid_capstyle='round'); ax.plot([x-r, x+r], [y+r, y-r], color=th['red'], lw=1.9, zorder=14, solid_capstyle='round')
        label = w['name'].replace(' (', ', ').rstrip(')')
        wpx = len(label)*5.3
        for dx, dy, ha in ((9, 3, 'left'), (-9, 3, 'right'), (9, -12, 'left'), (-9, -12, 'right'), (9, 16, 'left'), (-9, 16, 'right')):
            bx0 = x+dx if ha == 'left' else x+dx-wpx
            box = (bx0, y+dy-9, bx0+wpx, y+dy+3)
            if all(box[2] < t[0] or box[0] > t[2] or box[3] < t[1] or box[1] > t[3] for t in taken) and 12 < box[0] and box[2] < PX_W-12:
                taken.append(box)
                ax.text(x+dx, y+dy, label, fontproperties=F_IT, fontsize=8.6, color=th['red'] if th['night'] else ink, ha=ha, va='center', zorder=14, path_effects=glow)
                break

    # compass rose
    cx, cy = roses[0]
    for R, n, lw in ((78, 0, 1.0), (70, 0, 0.5)):
        ax.add_patch(Circle((cx, cy), R, fc='none', ec=ink, lw=lw, zorder=10))
    for k in range(32):
        an = k*math.pi/16 - math.pi/2
        L = 66 if k % 8 == 0 else 46 if k % 4 == 0 else 30 if k % 2 == 0 else 18
        wdt = 0.16 if k % 4 == 0 else 0.10
        tip = (cx + math.cos(an)*L, cy + math.sin(an)*L)
        for sgn, col in ((1, ink), (-1, th['paper'] if k % 8 else th['red'] if k == 0 else th['paper'])):
            side = (cx + math.cos(an + sgn*wdt*3)*L*0.22, cy + math.sin(an + sgn*wdt*3)*L*0.22)
            ax.add_patch(MPoly([(cx, cy), side, tip], closed=True, fc=col, ec=ink, lw=0.6, zorder=10))
    ax.text(cx, cy-88, 'N', fontproperties=F_SC, fontsize=17, color=ink, ha='center', va='center', zorder=10)

    # a ship under sail, and the scale
    sx, sy = P(-64.74, 32.218)
    hull = [(sx-26, sy), (sx+24, sy), (sx+30, sy-7), (sx+18, sy-7), (sx+16, sy-3), (sx-20, sy-3), (sx-24, sy-9), (sx-30, sy-9)]
    ax.add_patch(MPoly(hull, closed=True, fc=ink, ec=ink, lw=0.8, zorder=10))
    for mx, mh in ((sx-12, 44), (sx+6, 52)):
        ax.plot([mx, mx], [sy-3, sy-mh], color=ink, lw=1.1, zorder=10)
        for k, (y0, y1, wd) in enumerate(((sy-8, sy-22, 13), (sy-24, sy-36, 10), (sy-38, sy-mh+2, 7))):
            ax.add_patch(MPoly([(mx-wd, y0), (mx+wd, y0), (mx+wd*0.8, y1), (mx-wd*0.8, y1)], closed=True, fc=th['paper'], ec=ink, lw=0.8, zorder=10))
    for k in range(5): ax.plot([sx-44+k*20, sx-34+k*20, sx-24+k*20], [sy+7, sy+4, sy+7], color=ink, lw=0.7, alpha=0.7, zorder=10)
    nm = 1.852/((LON1-LON0)*KX)*PX_W
    bx, by = 70, PX_H-78
    for k in range(5):
        ax.add_patch(Rectangle((bx+k*nm, by), nm, 6, fc=ink if k % 2 == 0 else th['paper'], ec=ink, lw=0.8, zorder=10))
        ax.text(bx+k*nm, by-6, str(k), fontproperties=F_RM, fontsize=9, color=ink, ha='center', va='bottom', zorder=10)
    ax.text(bx+5*nm, by-6, '5', fontproperties=F_RM, fontsize=9, color=ink, ha='center', va='bottom', zorder=10)
    ax.text(bx+2.5*nm, by+24, 'Sea Miles', fontproperties=F_IT, fontsize=11, color=ink, ha='center', va='center', zorder=10)
    ax.text(bx+2.5*nm, by+42, 'Soundings in Fathoms', fontproperties=F_IT, fontsize=9.5, color=ink, ha='center', va='center', alpha=0.85, zorder=10)

    # title panel
    tx, ty, tw, tH = PX_W-470, PX_H-250, 410, 190
    ax.add_patch(Rectangle((tx, ty), tw, tH, fc=th['paper'], ec=ink, lw=1.6, zorder=15, alpha=0.93))
    ax.add_patch(Rectangle((tx+7, ty+7), tw-14, tH-14, fc='none', ec=ink, lw=0.7, zorder=15))
    for qx, qy in ((tx+7, ty+7), (tx+tw-7, ty+7), (tx+7, ty+tH-7), (tx+tw-7, ty+tH-7)): ax.add_patch(Circle((qx, qy), 5, fc=th['red'], ec=ink, lw=0.7, zorder=16))
    big = th['title']
    ax.text(tx+tw/2, ty+50, 'De Rock' if big is F_PI else 'DE ROCK', fontproperties=big, fontsize=44 if big is F_PI else 36, color=ink, ha='center', va='center', zorder=16)
    ax.text(tx+tw/2, ty+96, 'A Chart of the Bermudas', fontproperties=F_IT, fontsize=18, color=ink, ha='center', va='center', zorder=16)
    ax.text(tx+tw/2, ty+121, 'or  Somers  Isles', fontproperties=F_IT, fontsize=14, color=ink, ha='center', va='center', zorder=16)
    ax.plot([tx+110, tx+tw-110], [ty+138, ty+138], color=ink, lw=0.7, zorder=16)
    ax.text(tx+tw/2, ty+158, 'with the Reefs, Shoals and Wrecks thereabout', fontproperties=F_IT, fontsize=11.5, color=ink, ha='center', va='center', zorder=16)

    # neat line with latitude and longitude ticks
    m = 16
    ax.add_patch(Rectangle((m, m), PX_W-2*m, PX_H-2*m, fc='none', ec=ink, lw=2.2, zorder=20))
    ax.add_patch(Rectangle((m+7, m+7), PX_W-2*m-14, PX_H-2*m-14, fc='none', ec=ink, lw=0.7, zorder=20))
    for lo in np.arange(-65.0, LON1, 1/12):
        x, _ = P(lo, LAT0); deg, mn = int(abs(lo)), round((abs(lo) % 1)*60)
        ax.plot([x, x], [m, m+7], color=ink, lw=0.9, zorder=20); ax.plot([x, x], [PX_H-m-7, PX_H-m], color=ink, lw=0.9, zorder=20)
        if mn % 10 == 0: ax.text(x, m+19, f"{deg}°{mn:02d}'W", fontproperties=F_RM, fontsize=8, color=ink, ha='center', va='center', zorder=20, path_effects=glow)
    for la in np.arange(32.25, LAT1, 1/12):
        _, y = P(LON0, la); deg, mn = int(la), round((la % 1)*60)
        ax.plot([m, m+7], [y, y], color=ink, lw=0.9, zorder=20); ax.plot([PX_W-m-7, PX_W-m], [y, y], color=ink, lw=0.9, zorder=20)
        if mn % 10 == 0: ax.text(m+12, y, f"{deg}°{mn:02d}'N", fontproperties=F_RM, fontsize=8, color=ink, ha='left', va='center', rotation=90, zorder=20, path_effects=glow)

    tmp = out + '.flat.png'
    fig.savefig(tmp, dpi=100, facecolor=th['paper']); plt.close(fig)
    img = Image.open(tmp).convert('RGB').resize((PX_W, PX_H))
    tex = paper_texture(rng, th)
    if th['night']:
        img = Image.blend(img, ImageChops.multiply(img, tex), 0.6)
    else:
        img = ImageChops.multiply(img, tex)
        soft_ink = img.filter(ImageFilter.GaussianBlur(0.6))                    # ink sinks into paper a little
        img = Image.blend(img, soft_ink, 0.45)
    img.save(out, quality=90)
    os.remove(tmp)
    return out


if __name__ == '__main__':
    base = sys.argv[1] if len(sys.argv) > 1 else '.'
    sites = json.load(open(os.path.join(base, 'explore.json')))['sites']
    wrecks = [s for s in sites if s.get('kind') == 'wreck' and s.get('lat')]
    for theme in (sys.argv[2:] or list(THEMES)):
        print(build(theme, f'chart_{theme}.jpg', os.path.join(base, 'dem.npz'), os.path.join(base, 'BMU_ADM0.geojson'), wrecks))
