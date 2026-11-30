"""Street miner: reads Bermuda's roads, parish lines, coastline and coast names from OpenStreetMap for the street game.

Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub
Version: 1.1
Last Updated: 2026-11-29

Change Log
  1.1 2026-11-29  The first runs found the main server down (502) and the second too slow. Two more public
                  servers are tried, and each gets up to 150 seconds.
  1.0 2026-11-29  First release. Asks the OpenStreetMap Overpass service for every road, the nine parish
                  boundaries and the coastline, keeps the answer in events/.cache/streets_raw.json, and
                  writes events/data/streets.json: for each parish its roads cut at the parish line, the
                  land in view and the parish outline, all in whole metres. It also lists every named bay,
                  point, island, rock, reef and beach with one position each ("coast": the whole island at the
                  top of the file, and the ones in view inside each parish). The file carries "checked": false
                  until a person has looked at the map. The Hub shows the game to everyone only when it is
                  true (before that, add ?streets=1 to the address to try it). A later run keeps the value.

Depends on: Python 3.9 or later (standard library only) and the internet (overpass-api.de, with
three other public servers as later tries). Run it with streets_mine.bat. Roads change slowly, so once every
few months is plenty. "python streets.py --offline" rebuilds streets.json from the saved answer without
going online. run.py reads events/data/streets.json and writes one small file per parish into site/streets.
Map data is from OpenStreetMap contributors under the Open Database Licence, and the game says so on screen.
"""
import datetime as dt
import json
import math
import os
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, "events", ".cache", "streets_raw.json")
OUT = os.path.join(ROOT, "events", "data", "streets.json")
UA = "BermudaHub/2.16 (+https://github.com/mkatzsch/bermuda-hub)"
SERVERS = ["https://overpass-api.de/api/interpreter", "https://overpass.openstreetmap.fr/api/interpreter",
           "https://overpass.private.coffee/api/interpreter", "https://overpass.nchc.org.tw/api/interpreter"]
BOX = "32.22,-64.92,32.42,-64.62"  # south, west, north, east: all of Bermuda
LAT0, LON0 = 32.30, -64.78  # the middle of the island: every position is saved as metres east and north of here
DRIVE = "trunk|primary|secondary|tertiary|unclassified|residential|living_street|pedestrian|trunk_link|primary_link|secondary_link|tertiary_link"
COAST = "bay|cape|strait|reef|shoal|peninsula|beach|isthmus|rock|cliff|spring"
QUERY = """[out:json][timeout:90];
(
  way["highway"~"^(%s)$"](%s);
  way["highway"="service"]["name"](%s);
  way["natural"="coastline"](%s);
  relation["boundary"="administrative"](%s);
);
out geom;
(
  nwr["natural"~"^(%s)$"]["name"](%s);
  nwr["place"~"^(island|islet)$"]["name"](%s);
);
out center tags;""" % (DRIVE, BOX, BOX, BOX, BOX, COAST, BOX, BOX)
# what each kind of named coast feature is called in the list
COAST_KIND = {"bay": "bay", "cape": "point", "strait": "channel", "reef": "reef", "shoal": "shoal", "peninsula": "peninsula",
              "beach": "beach", "isthmus": "neck of land", "rock": "rock", "cliff": "cliff", "spring": "spring",
              "island": "island", "islet": "island"}

# The nine parishes, west to east, in the order the game takes them. Each: file key, name shown, the words
# that pick its boundary out of the OpenStreetMap list.
PARISHES = [
    ("sandys", "Sandys", ["sandys"]),
    ("southampton", "Southampton", ["southampton"]),
    ("warwick", "Warwick", ["warwick"]),
    ("paget", "Paget", ["paget"]),
    ("pembroke", "Pembroke", ["pembroke"]),
    ("devonshire", "Devonshire", ["devonshire"]),
    ("smiths", "Smith's", ["smith"]),
    ("hamilton", "Hamilton Parish", ["hamilton"]),
    ("st-georges", "St George's", ["george"]),
]
MAIN = {"trunk", "primary", "secondary"}
MID = {"tertiary", "unclassified"}
MIN_LEN = 150  # a street shorter than this inside a parish is drawn but never asked


def say(msg: str) -> None:
    print("[%s] %s" % (dt.datetime.now().strftime("%H:%M:%S"), msg), flush=True)


def fetch() -> dict:
    """Ask Overpass for the map data and keep the answer. Depends on: the internet."""
    data = urllib.parse.urlencode({"data": QUERY}).encode("utf-8")
    last = None
    for url in SERVERS:
        try:
            say("asking %s" % url)
            req = urllib.request.Request(url, data=data, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=150) as r:
                blob = r.read()
            doc = json.loads(blob.decode("utf-8"))
            if not doc.get("elements"):
                raise ValueError("the answer was empty")
            os.makedirs(os.path.dirname(RAW), exist_ok=True)
            with open(RAW, "wb") as f:
                f.write(blob)
            say("saved %d KB to events/.cache/streets_raw.json" % (len(blob) // 1024))
            return doc
        except Exception as e:  # try the next server
            last = e
            say("  failed: %s" % str(e)[:160])
    raise SystemExit("Could not reach OpenStreetMap: %s" % last)


def xy(lat: float, lon: float) -> tuple:
    """Metres east and north of the middle of the island."""
    return ((lon - LON0) * math.cos(math.radians(LAT0)) * 111320.0, (lat - LAT0) * 110574.0)


def geom(el: dict) -> list:
    return [xy(p["lat"], p["lon"]) for p in (el.get("geometry") or []) if p]


def stitch(lines: list) -> list:
    """Join pieces end to end into closed rings. Pieces that never close are dropped."""
    left = [list(l) for l in lines if len(l) >= 2]
    rings = []
    key = lambda p: (round(p[0], 1), round(p[1], 1))
    while left:
        cur = left.pop()
        grew = True
        while key(cur[0]) != key(cur[-1]) and grew:
            grew = False
            for i, l in enumerate(left):
                if key(l[0]) == key(cur[-1]):
                    cur += l[1:]
                elif key(l[-1]) == key(cur[-1]):
                    cur += l[-2::-1]
                elif key(l[-1]) == key(cur[0]):
                    cur = l[:-1] + cur
                elif key(l[0]) == key(cur[0]):
                    cur = l[:0:-1] + cur
                else:
                    continue
                left.pop(i)
                grew = True
                break
        if key(cur[0]) == key(cur[-1]) and len(cur) >= 4:
            rings.append(cur)
    return rings


def area(ring: list) -> float:
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:]))) / 2.0


def inside(pt: tuple, rings: list) -> bool:
    """Is the point inside any of the rings? The usual ray count."""
    x, y = pt
    hit = False
    for ring in rings:
        for (x1, y1), (x2, y2) in zip(ring, ring[1:]):
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                hit = not hit
    return hit


def thin(line: list, tol: float) -> list:
    """Drop points that sit within tol metres of the straight line between their neighbours."""
    if len(line) < 3:
        return list(line)
    keep = [False] * len(line)
    keep[0] = keep[-1] = True
    stack = [(0, len(line) - 1)]
    while stack:
        a, b = stack.pop()
        (ax, ay), (bx, by) = line[a], line[b]
        dx, dy = bx - ax, by - ay
        den = dx * dx + dy * dy
        far, at = 0.0, -1
        for i in range(a + 1, b):
            px, py = line[i]
            if den == 0:
                d = math.hypot(px - ax, py - ay)
            else:
                t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / den))
                d = math.hypot(px - ax - t * dx, py - ay - t * dy)
            if d > far:
                far, at = d, i
        if far > tol and at > 0:
            keep[at] = True
            stack += [(a, at), (at, b)]
    return [p for p, k in zip(line, keep) if k]


def flat(line: list) -> list:
    out = []
    for x, y in line:
        out += [int(round(x)), int(round(y))]
    return out


def box(rings: list) -> list:
    xs = [p[0] for r in rings for p in r]
    ys = [p[1] for r in rings for p in r]
    return [min(xs), min(ys), max(xs), max(ys)]


def build(doc: dict) -> dict:
    """Turn the Overpass answer into the game's data. Depends on: nothing but the answer."""
    els = doc.get("elements") or []
    ways = [e for e in els if e.get("type") == "way"]
    rels = [e for e in els if e.get("type") == "relation"]
    # parish boundaries
    found = []
    for r in rels:
        tags = r.get("tags") or {}
        outer = [geom(m) for m in r.get("members") or [] if m.get("type") == "way" and m.get("role") != "inner"]
        rings = stitch(outer)
        if rings:
            found.append({"name": tags.get("name") or "", "level": tags.get("admin_level") or "", "rings": rings,
                          "area": sum(area(x) for x in rings)})
    say("boundaries found: " + "; ".join("%s (level %s, %.1f sq km)" % (b["name"], b["level"], b["area"] / 1e6) for b in sorted(found, key=lambda b: -b["area"])))
    parishes = []
    for key, name, words in PARISHES:
        hits = [b for b in found if any(w in b["name"].lower() for w in words) and b["area"] < 40e6]
        if not hits:
            say("NO BOUNDARY for %s" % name)
            continue
        # the parish, not the town inside it: a name that says Parish wins, then the larger area
        hits.sort(key=lambda b: (0 if "parish" in b["name"].lower() else 1, -b["area"]))
        parishes.append({"k": key, "n": name, "rings": hits[0]["rings"], "bb": box(hits[0]["rings"]), "osm": hits[0]["name"]})
    # land, from the coastline
    coast = [geom(w) for w in ways if (w.get("tags") or {}).get("natural") == "coastline"]
    land = [thin(r, 6.0) for r in stitch(coast)]
    land = [r for r in land if len(r) >= 4 and area(r) >= 1500]
    say("land: %d pieces from %d coastline ways" % (len(land), len(coast)))
    # roads, cut at the parish lines
    roads = {p["k"]: {} for p in parishes}
    other = {p["k"]: [] for p in parishes}

    def parish_of(pt):
        for p in parishes:
            b = p["bb"]
            if b[0] <= pt[0] <= b[2] and b[1] <= pt[1] <= b[3] and inside(pt, p["rings"]):
                return p["k"]
        return None

    n_roads = 0
    for w in ways:
        tags = w.get("tags") or {}
        kind = tags.get("highway")
        if not kind:
            continue
        pts = geom(w)
        if len(pts) < 2:
            continue
        n_roads += 1
        name = " ".join((tags.get("name") or "").split())
        runs, cur, cur_k = [], [], None
        for a, b in zip(pts, pts[1:]):
            k = parish_of(((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0))
            if k != cur_k:
                if cur_k and len(cur) >= 2:
                    runs.append((cur_k, cur))
                cur, cur_k = [a], k
            cur.append(b)
        if cur_k and len(cur) >= 2:
            runs.append((cur_k, cur))
        for k, line in runs:
            length = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(line, line[1:]))
            line = thin(line, 3.0)
            if not name:
                other[k].append(flat(line))
                continue
            r = roads[k].setdefault(name.lower(), {"n": name, "l": 0.0, "kinds": set(), "p": []})
            r["l"] += length
            r["kinds"].add(kind)
            r["p"].append(flat(line))
    say("roads read: %d ways" % n_roads)
    # named bays, points, islands, rocks and reefs: one position each
    names, seen = [], set()
    for e in els:
        tags = e.get("tags") or {}
        kind = COAST_KIND.get(tags.get("natural")) or COAST_KIND.get(tags.get("place"))
        name = " ".join((tags.get("name") or "").split())
        at = e.get("center") or (e if "lat" in e else None)
        if not kind or not name or not at or tags.get("highway") or tags.get("boundary"):
            continue
        x, y = xy(at["lat"], at["lon"])
        mark = (name.lower(), int(x // 150), int(y // 150))
        if mark in seen:
            continue
        seen.add(mark)
        names.append({"n": name, "k": kind, "x": int(round(x)), "y": int(round(y))})
    names.sort(key=lambda c: c["n"].lower())
    tally = {}
    for c in names:
        tally[c["k"]] = tally.get(c["k"], 0) + 1
    say("coast names: %d (%s)" % (len(names), ", ".join("%d %s" % (v, k) for k, v in sorted(tally.items(), key=lambda kv: -kv[1]))))
    out = {"v": 1, "read": dt.date.today().isoformat(), "source": "OpenStreetMap contributors, Open Database Licence",
           "order": [p["k"] for p in parishes], "coast": names, "parishes": {}}
    for p in parishes:
        named = []
        for r in roads[p["k"]].values():
            tier = 1 if (r["kinds"] & MAIN or r["l"] >= 1500) else 2 if (r["kinds"] & MID or r["l"] >= 500) else 3
            row = {"n": r["n"], "t": tier, "l": int(round(r["l"])), "p": r["p"]}
            if r["l"] >= MIN_LEN:
                row["q"] = 1
            named.append(row)
        named.sort(key=lambda r: r["n"].lower())
        pts = [(l[i], l[i + 1]) for r in named for l in r["p"] for i in range(0, len(l), 2)]
        if not pts:
            say("NO ROADS in %s" % p["n"])
            continue
        x1, y1 = min(q[0] for q in pts), min(q[1] for q in pts)
        x2, y2 = max(q[0] for q in pts), max(q[1] for q in pts)
        pad = max(x2 - x1, y2 - y1) * 0.08 + 150
        view = [int(x1 - pad), int(y1 - pad), int(x2 + pad), int(y2 + pad)]
        near = []
        for ring in land:
            b = box([ring])
            if b[2] >= view[0] and b[0] <= view[2] and b[3] >= view[1] and b[1] <= view[3]:
                near.append(flat(ring))
        out["parishes"][p["k"]] = {"k": p["k"], "n": p["n"], "bb": view, "land": near,
                                   "edge": [flat(thin(r, 12.0)) for r in p["rings"]],
                                   "roads": named, "other": other[p["k"]],
                                   "coast": [c for c in names if view[0] <= c["x"] <= view[2] and view[1] <= c["y"] <= view[3]]}
        asked = sum(1 for r in named if r.get("q"))
        say("%-16s %4d named streets, %4d long enough to ask (%d main, %d middle, %d small), %d unnamed pieces, %d coast names, boundary '%s'" % (
            p["n"], len(named), asked, sum(1 for r in named if r.get("q") and r["t"] == 1),
            sum(1 for r in named if r.get("q") and r["t"] == 2), sum(1 for r in named if r.get("q") and r["t"] == 3),
            len(other[p["k"]]), len(out["parishes"][p["k"]]["coast"]), p["osm"]))
    return out


def main(argv: list) -> int:
    if "--offline" in argv:
        with open(RAW, encoding="utf-8") as f:
            doc = json.load(f)
        say("read the saved answer, %d things" % len(doc.get("elements") or []))
    else:
        doc = fetch()
    out = build(doc)
    out["checked"] = False  # the Hub shows the game to everyone only once a person has looked at the map and set this to true
    try:
        with open(OUT, encoding="utf-8") as f:
            out["checked"] = bool(json.load(f).get("checked"))
    except (OSError, ValueError):
        pass
    if len(out["parishes"]) < 9:
        say("only %d of 9 parishes came out: streets.json is NOT written, the saved answer is kept for a look" % len(out["parishes"]))
        return 1
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, OUT)
    say("wrote events/data/streets.json, %d KB" % (os.path.getsize(OUT) // 1024))
    say("streets done")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
