"""
De Rock: scene_map.py, draws one Explore scene as a tilted map from real OpenStreetMap shapes
Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub
Version: 0.3
Last Updated: 2026-12-08
Change Log
0.3 (2026-12-08): lush pass after Matt called 0.2 grey and dull. Green ground with lawn patches, gardens planted
                  everywhere there is no building or road (broadleaf trees, palms, cedars, flowering shrubs), pale
                  limestone shore, brighter water, soft pastel houses again (public places keep the strong colours).
0.2 (2026-12-08): private houses are all the same quiet cream block and are never named. Colour, height and names go
                  only to public places (a named building, a shop, a church, a school, anything inside the zoo).
                  Private swimming pools are no longer drawn. Added names, moored boats (decoration, not real boats),
                  palms in the zoo grounds and a few wave marks.
0.1 (2026-12-08): first test, Flatts only. Coast, roads and building outlines are the real ones. No AI artwork.
Dependencies: shapely. Input: a JSON file of OpenStreetMap ways (tags and geom as lon, lat pairs).
Credit owed on any page that shows the result: map data from OpenStreetMap contributors (ODbL).
"""
import json, math, hashlib
from shapely.geometry import LineString, Polygon, box, Point
from shapely.ops import unary_union, polygonize

PUBLIC_KEYS = ('name', 'amenity', 'shop', 'tourism', 'office', 'craft', 'leisure')
PUBLIC_BUILDINGS = ('church', 'chapel', 'school', 'retail', 'commercial', 'public', 'civic', 'hotel', 'kindergarten')
ACCENT = ['#f48fa5', '#f6cf5f', '#7cc4ea', '#8fe0ad', '#f5a86e', '#c9a4ee']
HOUSES = ['#fbd3d9', '#fdeebd', '#cfe8f6', '#d6f2df', '#fde0c8', '#ffffff', '#f7f1e3', '#f9c9c0']


def rnd(*key):
    """A steady pretend-random number from 0 to 1, the same on every run."""
    return int(hashlib.md5(repr(key).encode()).hexdigest()[:8], 16) / 0xffffffff


def polys(geom):
    if geom.is_empty: return []
    return [g for g in (geom.geoms if hasattr(geom, 'geoms') else [geom]) if g.geom_type == 'Polygon']


def build(src, out_svg, bbox, width=1200, tilt=0.78, labels=(), boats_in=None):
    lon0, lat0, lon1, lat1 = bbox
    kx, ky = 93900.0, 110900.0
    W, H = (lon1-lon0)*kx, (lat1-lat0)*ky
    s = width/W
    hh = round(H*s*tilt)
    d = json.load(open(src))
    M = lambda g: [((lo-lon0)*kx, (la-lat0)*ky) for lo, la in g]
    XY = lambda lon, lat: ((lon-lon0)*kx, (lat-lat0)*ky)
    frame = box(0, 0, W, H)
    ways = [(w['tags'], M(w['geom'])) for w in d['ways'] if len(w['geom']) > 1]
    coast = [LineString(g) for t, g in ways if t.get('natural') == 'coastline']
    bld = [(t, Polygon(g)) for t, g in ways if t.get('building') and len(g) > 3]
    bld = [(t, p) for t, p in bld if p.is_valid and p.intersects(frame)]
    roads = [(t, LineString(g)) for t, g in ways if t.get('highway')]
    # land and water: cut the frame with the coast. A piece is land when several things are built on it or it is an islet
    faces = list(polygonize(unary_union([frame.boundary] + [c.intersection(frame.buffer(1)) for c in coast])))
    evid = [p.representative_point() for t, p in bld] + [Point(r.coords[len(r.coords)//2]) for t, r in roads if not t.get('bridge')]
    land = unary_union([f for f in faces if f.area < 12000 or sum(1 for e in evid if f.contains(e)) >= 3])
    water = frame.difference(land)
    public_areas = [(t, Polygon(g).buffer(0)) for t, g in ways if len(g) > 3 and not t.get('building')
                    and (t.get('tourism') in ('zoo', 'aquarium', 'museum') or t.get('amenity') in ('school', 'place_of_worship'))]
    P = lambda x, y, z=0: (round(x*s, 1), round((H-y)*s*tilt - z, 1))
    pts = lambda g, z=0: ' '.join('%s,%s' % P(x, y, z) for x, y in g)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {hh}" width="{width}" height="{hh}" font-family="Georgia, serif">',
         '<defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1583b8"/><stop offset="1" stop-color="#17a3c6"/></linearGradient></defs>',
         f'<rect width="{width}" height="{hh}" fill="url(#sea)"/>']
    for buf, col in ((46, '#2fbfd3'), (24, '#62dcdc'), (10, '#a8f1e6')):                      # shallows round the land
        for p in polys(land.buffer(buf).intersection(frame)):
            o.append(f'<polygon points="{pts(p.exterior.coords)}" fill="{col}"/>')
    for i in range(70):                                                      # a few wave marks on open water
        x, y = rnd('wx', i)*W, rnd('wy', i)*H
        if water.contains(Point(x, y)) and land.distance(Point(x, y)) > 45:
            a, b = P(x, y)
            o.append(f'<path d="M{a} {b} q6 -4 12 0 q6 4 12 0" fill="none" stroke="#d4f6fa" stroke-width="1.6" stroke-linecap="round" opacity=".55"/>')
    for p in polys(land):
        o.append(f'<polygon points="{pts(p.exterior.coords, -6)}" fill="#b9ad90"/>')                      # limestone shore, shadow side
        o.append(f'<polygon points="{pts(p.exterior.coords)}" fill="#efe9d6"/>')                          # pale rock rim
    for p in polys(land.buffer(-5)):
        o.append(f'<polygon points="{pts(p.exterior.coords)}" fill="#8fce6e"/>')                          # green ground
    inner_land = land.buffer(-7)
    for i in range(900):                                                     # lawn patches, lighter and darker
        x, y = rnd('lx', i)*W, rnd('ly', i)*H
        if inner_land.contains(Point(x, y)):
            a, b = P(x, y); r = 9 + rnd('lr', i)*22
            o.append(f'<ellipse cx="{a}" cy="{b}" rx="{r:.0f}" ry="{r*0.55:.0f}" fill="{["#a4dc7c", "#7fc463", "#b7e58a", "#86c96a"][i % 4]}" opacity=".55"/>')
    ground = {'wood': '#5fae58', 'scrub': '#74ba5f', 'grass': '#a9e07f', 'farmland': '#c3dd7c', 'park': '#9bdc78', 'garden': '#9bdc78',
              'pitch': '#8fd46a', 'zoo': '#a6e383', 'parking': '#e2decf', 'school': '#b4e28c', 'beach': '#f9d9c6', 'sand': '#f9d9c6'}
    trees, palms = [], []
    for t, g in ways:
        k = t.get('natural') or t.get('leisure') or t.get('landuse') or t.get('tourism') or t.get('amenity')
        if k not in ground or len(g) < 4 or t.get('building') or t.get('highway'): continue
        for q in polys(Polygon(g).buffer(0).intersection(frame)):
            o.append(f'<polygon points="{pts(q.exterior.coords)}" fill="{ground[k]}"/>')
            if k in ('wood', 'scrub'):
                step = 13 if k in ('wood', 'scrub') else 24
                minx, miny, maxx, maxy = q.bounds
                y = miny
                while y < maxy:
                    x = minx + rnd('row', round(y))*9
                    while x < maxx:
                        pt = Point(x, y)
                        if q.contains(pt) and all(not p.buffer(3).contains(pt) for _, p in bld if p.distance(pt) < 30):
                            (trees if k in ('wood', 'scrub') else palms).append((x, y))
                        x += step
                    y += step*0.85
    # gardens: plant everything that is not a building, a road or bare shore
    blocked = unary_union([p.buffer(2.5) for _, p in bld] + [r.buffer(5 if r_t.get('highway') in ('primary', 'secondary', 'tertiary') else 3.2) for r_t, r in roads]
                          + [Polygon(g).buffer(0) for t, g in ways if len(g) > 3 and (t.get('leisure') == 'pitch' or t.get('amenity') == 'parking')])
    plant, flowers, cedars = inner_land.difference(blocked), [], []
    gy = 0.0
    while gy < H:
        gx = rnd('gr', round(gy))*10
        while gx < W:
            x, y, k = gx + (rnd('jx', gx, gy)-0.5)*8, gy + (rnd('jy', gx, gy)-0.5)*8, rnd('kind', gx, gy)
            if k < 0.80 and plant.contains(Point(x, y)):
                (trees if k < 0.36 else palms if k < 0.50 else cedars if k < 0.60 else flowers).append((x, y))
            gx += 13
        gy += 11
    # roads, casing first
    wid = {'primary': 8, 'secondary': 7, 'tertiary': 6, 'residential': 4.2, 'unclassified': 4.2, 'service': 2.6}
    paths = ('footway', 'path', 'cycleway', 'steps', 'track', 'pedestrian', 'bridleway')
    order = sorted(roads, key=lambda r: wid.get(r[0]['highway'], 3))
    for casing in (True, False):
        for t, r in order:
            if t['highway'] in paths:
                if not casing: o.append(f'<polyline points="{pts(r.coords)}" fill="none" stroke="#a9825a" stroke-width="2.4" stroke-dasharray="6 5" stroke-linecap="round"/>')
                continue
            w, br = wid.get(t['highway'], 3)*s, t.get('bridge')
            col = ('#6b5a45' if br else '#c9c3b2') if casing else ('#fff1c9' if br else '#f7f4ea')
            o.append(f'<polyline points="{pts(r.coords, 5 if br else 0)}" fill="none" stroke="{col}" stroke-width="{w+(5 if br else 3.2 if casing else 0) if casing else w:.1f}" stroke-linecap="{"butt" if br and casing else "round"}" stroke-linejoin="round"/>')

    def is_public(t, p):
        if any(t.get(k) for k in PUBLIC_KEYS) or t.get('building') in PUBLIC_BUILDINGS: return True
        return any(a.contains(p.representative_point()) for _, a in public_areas)

    def boat(x, y, i):
        a, b = P(x, y)
        ang = (rnd('ba', i)-0.5)*50
        c = ['#e8505b', '#2f6fb0', '#f2b233', '#2e9c7c', '#ffffff'][int(rnd('bc', i)*5)]
        m = f'<line x1="2" y1="-2" x2="2" y2="-17" stroke="#6b5a45" stroke-width="1.3"/>' if rnd('bm', i) > 0.45 else '<rect x="-3" y="-6" width="7" height="4" rx="1" fill="#f4f6f7" stroke="#b8c2c8" stroke-width=".6"/>'
        return (f'<g transform="translate({a} {b}) rotate({ang:.0f})"><ellipse cx="2" cy="3" rx="13" ry="3.4" fill="#0d4a63" opacity=".25"/>'
                f'<path d="M-12 -3 L11 -3 L15 0 L11 3 L-12 3 Z" fill="#ffffff" stroke="#8aa0aa" stroke-width=".8"/><path d="M-12 1 L13 1 L11 3 L-12 3 Z" fill="{c}"/>{m}</g>')

    items = [('t', y, (x, y)) for x, y in trees] + [('p', y, (x, y)) for x, y in palms] + [('c', y, (x, y)) for x, y in cedars] + [('f', y, (x, y)) for x, y in flowers] + [('b', p.centroid.y, (t, p)) for t, p in bld]
    if boats_in is not None:
        zone = boats_in.intersection(water).difference(land.buffer(14))
        n = 0
        for i in range(400):
            x, y = rnd('bx', i)*W, rnd('by', i)*H
            if zone.contains(Point(x, y)) and n < 16:
                items.append(('s', y, (x, y, i))); n += 1
    for kind, _, v in sorted(items, key=lambda a: -a[1]):                     # far things first
        if kind == 's':
            o.append(boat(*v)); continue
        if kind in 'tpcf':
            x, y = P(*v)
            k = rnd('look', v)
            if kind == 't':
                r = 5.5 + k*4
                c1, c2 = [('#3f9a4c', '#6cc25f'), ('#4aa653', '#84d06a'), ('#2f8a47', '#58b45a'), ('#56ad4f', '#9bdb74')][int(k*4) % 4]
                o.append(f'<ellipse cx="{x+3}" cy="{y+1}" rx="{r}" ry="{r*0.45:.1f}" fill="#123" opacity=".16"/><circle cx="{x}" cy="{y-r}" r="{r:.1f}" fill="{c1}"/><circle cx="{x-r*0.3:.1f}" cy="{y-r*1.3:.1f}" r="{r*0.6:.1f}" fill="{c2}"/>')
            elif kind == 'c':
                h = 15 + k*7
                o.append(f'<ellipse cx="{x+3}" cy="{y+1}" rx="5" ry="2" fill="#123" opacity=".16"/><path d="M{x-5} {y} Q{x} {y-h*1.5:.0f} {x+5} {y} Z" fill="#1f6b45"/><path d="M{x-5} {y} Q{x-1} {y-h*1.4:.0f} {x} {y} Z" fill="#2f8556"/>')
            elif kind == 'f':
                c = ['#ff5fa2', '#ff3d5a', '#c44fd6', '#ff9b2f', '#ffd43b', '#ff7fb5'][int(k*6) % 6]
                o.append(f'<circle cx="{x}" cy="{y-3}" r="4.6" fill="#3f9a4c"/>' + ''.join(f'<circle cx="{x+dx}" cy="{y-3+dy}" r="1.7" fill="{c}"/>' for dx, dy in ((-2.4, -1), (1.8, -2.2), (0.4, 1.4), (2.8, 0.8), (-1, -3))))
            else:
                h = 15 + k*6
                o.append(f'<ellipse cx="{x+3}" cy="{y+1}" rx="5" ry="2" fill="#123" opacity=".16"/><path d="M{x} {y} q2 -{h*0.5:.0f} 0 -{h:.0f}" fill="none" stroke="#a5824f" stroke-width="2.2"/>'
                         + ''.join(f'<path d="M{x} {y-h:.0f} q{dx} {-7 if abs(dx) < 9 else -4} {dx*1.8:.0f} {3 if abs(dx) < 9 else 6}" fill="none" stroke="{"#2f9a50" if i % 2 else "#46b35c"}" stroke-width="2.6" stroke-linecap="round"/>' for i, dx in enumerate((-10, -5, 5, 10))))
            continue
        t, p = v
        g = list(p.exterior.coords)
        pub = is_public(t, p)
        z = (20 if p.area > 500 else 15) if pub else 10
        c = ACCENT[int(rnd('wall', g[0])*len(ACCENT))] if pub else HOUSES[int(rnd('wall', g[0])*len(HOUSES))]
        o.append(f'<polygon points="{" ".join("%s,%s" % (P(x, y)[0]+5, P(x, y)[1]+3) for x, y in g)}" fill="#1b3a4a" opacity=".15"/>')
        ccw = p.exterior.is_ccw
        for i in range(len(g)-1):                                            # only walls that face the viewer, east facing ones darker
            (x1, y1), (x2, y2) = g[i], g[i+1]
            nx, ny = ((y2-y1), -(x2-x1)) if ccw else (-(y2-y1), (x2-x1))
            if ny >= 0: continue
            a, b, a2, b2 = P(x1, y1), P(x2, y2), P(x1, y1, z), P(x2, y2, z)
            q = f'{a[0]},{a[1]} {b[0]},{b[1]} {b2[0]},{b2[1]} {a2[0]},{a2[1]}'
            o.append(f'<polygon points="{q}" fill="{c}"/>')
            if nx > 0.35*math.hypot(nx, ny): o.append(f'<polygon points="{q}" fill="#3b4a6b" opacity=".22"/>')
        o.append(f'<polygon points="{pts(g, z)}" fill="#ffffff" stroke="#c9d0d4" stroke-width=".8"/>')          # the white Bermuda roof
        inner = p.buffer(-min(2.4, math.sqrt(p.area)/6))
        if p.area > 60 and inner.geom_type == 'Polygon' and not inner.is_empty:
            o.append(f'<polygon points="{pts(inner.exterior.coords, z+2.5)}" fill="#f3f5f6" stroke="#e1e5e8" stroke-width=".6"/>')
    for text, lon, lat, size, colour, italic in labels:                      # names, drawn last
        x, y = P(*XY(lon, lat))
        st = ' font-style="italic"' if italic else ''
        for line_no, line in enumerate(text.split('|')):
            yy = y + line_no*size*1.1
            o.append(f'<text x="{x}" y="{yy}" text-anchor="middle" font-size="{size}"{st} fill="none" stroke="#ffffff" stroke-width="5" stroke-linejoin="round" opacity=".9">{line}</text>'
                     f'<text x="{x}" y="{yy}" text-anchor="middle" font-size="{size}"{st} fill="{colour}">{line}</text>')
    o.append('</svg>')
    open(out_svg, 'w').write('\n'.join(o))
    return {'W': W, 'H': H, 'scale': s, 'tilt': tilt, 'height_px': hh, 'public': sum(1 for t, p in bld if is_public(t, p)), 'buildings': len(bld)}


if __name__ == '__main__':
    BB = (-64.7436, 32.3190, -64.7332, 32.3266)
    kx, ky = 93900.0, 110900.0
    inlet = box(1, 1, 2, 2)
    d = json.load(open('flatts_osm.json'))
    st = [w for w in d['ways'] if w['tags'].get('name') == 'Flatts Inlet']
    if st:
        g = [((lo-BB[0])*kx, (la-BB[1])*ky) for lo, la in st[0]['geom']]
        inlet = (Polygon(g) if len(g) > 3 and g[0] == g[-1] else LineString(g)).buffer(95)
    SEA, INK = '#0d4a63', '#3a3226'
    LABELS = [('Aquarium,|Museum and Zoo', -64.73754, 32.32420, 19, INK, False), ('Flatts Bridge', -64.73625, 32.32290, 15, INK, False),
              ('Flatts Inlet', -64.73960, 32.32300, 17, SEA, True), ('Harrington Sound', -64.73560, 32.32520, 22, SEA, True),
              ('North Shore', -64.74270, 32.32380, 18, SEA, True), ('Flatts Village', -64.73830, 32.32140, 20, INK, False),
              ('Railway Trail', -64.74230, 32.32080, 13, '#7a5a35', True)]
    print(build('flatts_osm.json', 'flatts_map.svg', BB, labels=LABELS, boats_in=inlet))
