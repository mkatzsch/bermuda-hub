"""Rain nowcast for Bermuda from the Bermuda Weather Service 100 km radar, using pysteps.

Takes the last radar frames (one every 6 minutes), works out how the showers are moving, and
pushes them forward up to an hour. Writes:
  out/nowcast.json        when rain reaches the island, every 6 minutes, plus a one line summary
  out/nowcast.gif         the last half hour of radar followed by the forecast hour
  out/f+NN.png            each forecast frame as a see-through overlay (700 x 700, same grid as the radar)

Run:  python radar_nowcast.py                 (fetches the current frames from weather.bm)
      python radar_nowcast.py --frames DIR    (uses saved frames, named like 2026-12-13-2237_100km_sri.png)

Version
  0.3  2026-12-13  All settings in PARAMS and the forecast split out (forecast()) so backtest.py can replay
                   other settings over the saved frames. Summary also returns says_rain.
  0.2  2026-12-13  Uses the uncropped 100 km SRI pictures (PNG, no JPEG blur, 0.286 km a pixel, times
                   in UTC) and reads rain from their colour key. The key is in dBR, one band per dB:
                   Weak 1, Moderate 4, Strong 16, Intensive 100, Extreme 316 mm/h.
  0.1  2026-12-13  First version, on the cropped JPEGs with estimated colours.

Not checked yet: that the Weak tick is 0 dBR (1 mm/h). The key has labels but no numbers; 0 dBR at
Weak with 1 dB a band is the only round reading that also puts Moderate at 4 and Strong at 16.
How it does on a squall line or a hurricane band (tested only on light scattered showers, 13 Dec 2026).
"""
import argparse, datetime as dt, io, json, re, sys, urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
from PIL import Image, ImageDraw

BASE = "https://weather.bm/"
PAGE = BASE + "tools/graphics.asp?name=100KM%20SRI&user="
DIR = "images/Radar/CurrentRadarAnimation_100km_sri/"
STEP_MIN = 6
BDA = ZoneInfo("Atlantic/Bermuda")

# Map part of the picture: 700 x 700 px, radar at the centre, 50 km ring 175 px out (0.286 km a pixel).
SIZE, CX, KM_PER_PX = 700, 349.5, 50 / 175.0
RADAR_LAT, RADAR_LON = 32.352, -64.66   # fitted to the coastline drawn on the frames (St David's)
BG = np.array([202, 226, 254])

# The colour key, bottom to top, with the dBR at the bottom of each band (rain rate = 10 ** (dBR / 10)).
KEY = [
    ((0, 255, 255), -7), ((0, 210, 255), -5), ((0, 150, 255), -4), ((0, 85, 255), -3), ((0, 0, 255), -2),
    ((0, 111, 144), -1),                                                     # Weak tick above this band
    ((0, 223, 32), 0), ((0, 255, 0), 1), ((0, 231, 0), 2), ((0, 200, 0), 3), ((0, 179, 0), 4),
    ((0, 150, 0), 5),                                                        # Moderate
    ((111, 195, 0), 6), ((223, 241, 0), 7), ((255, 255, 0), 8), ((255, 231, 0), 9), ((255, 200, 0), 10),
    ((255, 165, 0), 11),                                                     # Strong
    ((255, 120, 0), 12), ((255, 68, 0), 13), ((255, 0, 0), 14), ((231, 0, 0), 15), ((207, 0, 0), 16),
    ((200, 0, 0), 17), ((179, 0, 0), 18), ((150, 0, 0), 19),                 # Intensive
    ((195, 0, 111), 20), ((255, 0, 255), 21), ((210, 0, 253), 22), ((164, 0, 251), 23),
    ((150, 0, 250), 24),                                                     # Extreme
    ((255, 255, 255), 25),
]
TOPS = {c: (KEY[i + 1][1] if i + 1 < len(KEY) else d + 1) for i, (c, d) in enumerate(KEY)}
RATE = {c: 10 ** ((d + TOPS[c]) / 20) for c, d in KEY}      # middle of each band, in mm/h
LABELS = [(1, "weak"), (4, "moderate"), (16, "strong"), (100, "intense"), (316, "extreme")]


def fetch_frames(n=8):
    html = urllib.request.urlopen(PAGE, timeout=30).read().decode("utf-8", "replace")
    names = sorted(set(re.findall(re.escape(DIR) + r"([\w.-]+\.png)", html, flags=re.I)))[-n:]
    if not names:
        sys.exit("No radar frames on the weather.bm page.")
    return [(n, Image.open(io.BytesIO(urllib.request.urlopen(BASE + DIR + n, timeout=30).read())).convert("RGB"))
            for n in names]


def load_frames(folder):
    return [(f.name, Image.open(f).convert("RGB")) for f in sorted(Path(folder).glob("*_100km_sri.png"))]


def frame_time(name):
    """Bermuda local time of a frame (the file names are UTC)."""
    m = re.search(r"(\d{4}-\d{2}-\d{2})-(\d{4})", name)
    t = dt.datetime.strptime(m.group(1) + m.group(2), "%Y-%m-%d%H%M").replace(tzinfo=dt.timezone.utc)
    return t.astimezone(BDA)


def overlay_mask():
    """Pixels to ignore: outside 100 km and the airport logo in the bottom right corner."""
    yy, xx = np.mgrid[0:SIZE, 0:SIZE]
    return (np.hypot(xx - CX, yy - CX) > 349) | ((xx > 455) & (yy > 570))


def to_rain(img):
    """Radar picture to rain rate in mm/h, by exact colour match on the key. Everything else is 0."""
    a = np.asarray(img, dtype=np.int32)[:SIZE, :SIZE]
    code = (a[..., 0] << 16) | (a[..., 1] << 8) | a[..., 2]
    out = np.zeros((SIZE, SIZE))
    for c, r in RATE.items():
        out[code == ((c[0] << 16) | (c[1] << 8) | c[2])] = r
    out[overlay_mask()] = 0
    return out


def lonlat_to_px(lon, lat):
    x = (lon - RADAR_LON) * np.cos(np.radians(RADAR_LAT)) * 111.32 / KM_PER_PX + CX
    y = -(lat - RADAR_LAT) * 110.57 / KM_PER_PX + CX
    return (x, y)


def island_mask():
    """Bermuda's land on the radar grid, from the geoBoundaries outline (CC BY 4.0), widened by about 1 km."""
    gj = json.loads((Path(__file__).with_name("BMU_ADM0.geojson")).read_text())
    geom = gj["features"][0]["geometry"]
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    im = Image.new("L", (SIZE, SIZE))
    d = ImageDraw.Draw(im)
    for p in polys:
        d.polygon([lonlat_to_px(lo, la) for lo, la in p[0]], fill=1, outline=1)
    from scipy.ndimage import binary_dilation
    return binary_dilation(np.asarray(im, bool), iterations=3)


def colourise(rain):
    """Rain rate back to the key's colours, see-through where dry."""
    out = np.zeros((SIZE, SIZE, 4), np.uint8)
    db = 10 * np.log10(np.maximum(rain, 1e-3))
    lows = np.array([d for _, d in KEY])
    idx = np.clip(np.searchsorted(lows, db, side="right") - 1, 0, len(KEY) - 1)
    out[..., :3] = np.array([c for c, _ in KEY], np.uint8)[idx]
    out[..., 3] = np.where(db >= KEY[0][1], 255, 0)
    return Image.fromarray(out, "RGBA")


def label(rate):
    word = "light"
    for r, w in LABELS:
        if rate >= r:
            word = w
    return word


# Every setting the forecast uses. The replay tool (backtest.py) tries other values against these.
PARAMS = {
    "motion": "LK",            # pysteps motion method: LK, darts (needs motion_frames 6+), proesmanns, vet
    "motion_frames": 5,        # how many recent frames the motion is worked out from (3 to 8)
    "ensemble": True,          # run STEPS for the chance of rain
    "members": 20,             # STEPS ensemble size
    "ens_wet": 0.5,            # mm/h an ensemble member needs over the island to count as rain
    "wet": 0.5,                # mm/h that counts as rain over the island
    "say_island_pct": 1.0,     # % of the island wet before the summary says rain
    "say_chance": 50,          # % chance before the summary says showers likely
    "mostly_dry_chance": 20,   # % chance before "Dry" becomes "Mostly dry"
    "easing_chance": 30,       # % chance under which rain is said to be easing
    "seed": 1,
}


def nowcast(frames, minutes=60, members=None, seed=None, params=None):
    p = dict(PARAMS, **(params or {}))
    if members is not None:
        p["members"] = members
    if seed is not None:
        p["seed"] = seed
    rain = np.array([to_rain(img) for _, img in frames])
    report, extrap = forecast(rain, frame_time(frames[-1][0]), minutes, p)
    report["frames_used"] = [name for name, _ in frames]
    return report, extrap, rain


_LAND = None


def land_mask():
    global _LAND
    if _LAND is None:
        _LAND = island_mask()
    return _LAND


def forecast(rain, t_last, minutes=60, params=None):
    """rain: frames x 700 x 700 in mm/h, oldest first, 6 minutes apart. t_last: Bermuda time of the last frame."""
    from pysteps import motion, nowcasts
    from pysteps.utils import transformation

    p = dict(PARAMS, **(params or {}))
    n = minutes // STEP_MIN
    thr = 10 ** (KEY[0][1] / 10)                       # lowest band, about 0.2 mm/h
    rain = rain[-max(3, p["motion_frames"]):]
    land = land_mask()

    if (rain[-3:] >= thr).sum() == 0:                 # no echo at all: nothing to move, a dry forecast
        extrap = np.zeros((n,) + rain.shape[1:])
        velocity = np.zeros((2,) + rain.shape[1:])
        prob = np.zeros((1, n) + rain.shape[1:], bool) if p["ensemble"] else None
    else:
        meta = {"zerovalue": 0.0, "threshold": thr, "transform": None, "unit": "mm/h"}
        db, meta = transformation.dB_transform(rain, metadata=meta, threshold=thr, zerovalue=-15.0)
        db[~np.isfinite(db)] = -15.0
        velocity = motion.get_method(p["motion"])(db)

        # Main forecast: carry the latest rain along the motion.
        extrap = np.nan_to_num(nowcasts.get_method("extrapolation")(rain[-1], velocity, n))

        # Ensemble: same motion, showers allowed to grow, shrink and appear, for a chance of rain.
        prob = None
        if p["ensemble"] and (rain[-3:] >= thr).sum() > 50:
            try:
                ens = nowcasts.get_method("steps")(
                    db[-3:], velocity, n, n_ens_members=p["members"], n_cascade_levels=6,
                    precip_thr=meta["threshold"], kmperpixel=KM_PER_PX, timestep=STEP_MIN,
                    noise_method="nonparametric", vel_pert_method="bps", mask_method="incremental",
                    seed=p["seed"], num_workers=1)
                ens, _ = transformation.dB_transform(ens, threshold=-10.0, inverse=True)
                prob = np.nan_to_num(ens) >= p["ens_wet"]     # members x steps x y x x
            except Exception as e:                           # STEPS can fail on very little rain
                print("Ensemble skipped:", e)

    steps = []
    for k in range(n):
        f = extrap[k]
        wet = (f >= p["wet"]) & land
        top = float(f[land].max())
        step = {
            "time": (t_last + dt.timedelta(minutes=STEP_MIN * (k + 1))).strftime("%H:%M"),
            "minutes": STEP_MIN * (k + 1),
            "island_wet_pct": round(100 * wet.sum() / land.sum(), 1),
            "island_max_mm_h": round(top, 1),
            "island_max": label(top) if top >= p["wet"] else "dry",
        }
        if prob is not None:
            step["chance_pct"] = int(round(100 * prob[:, k][:, land].any(axis=1).mean()))
        steps.append(step)

    wet_now = rain[-1] >= thr
    u = float(np.median(velocity[0][wet_now])) if wet_now.any() else 0.0
    v = float(np.median(velocity[1][wet_now])) if wet_now.any() else 0.0
    speed = float(np.hypot(u, v) * KM_PER_PX * 60 / STEP_MIN)
    comes_from = ((np.degrees(np.arctan2(u, -v)) + 360) % 360 + 180) % 360   # image y runs down
    obs_island = float(((rain[-1] >= p["wet"]) & land).sum() / land.sum() * 100)
    heaviest = float(rain[-1].max())

    return {
        "issued": t_last.strftime("%Y-%m-%d %H:%M") + " Bermuda time",
        "moving": {"km_h": round(speed), "from": compass(comes_from)},
        "now_island_wet_pct": round(obs_island, 1),
        "heaviest_within_100km": {"mm_h": round(heaviest, 1), "label": label(heaviest) if heaviest else "none"},
        "steps": steps,
        "summary": summary(obs_island, steps, comes_from, p),
        "says_rain": says_rain(obs_island, steps, p),
        "params": p,
        "method": "pysteps %s motion, extrapolation, STEPS ensemble of %d" % (p["motion"], p["members"]),
        "credits": "Radar: Bermuda Weather Service. Outline: geoBoundaries (CC BY 4.0). pysteps (BSD-3).",
    }, extrap


def compass(deg):
    return ["N", "NE", "E", "SE", "S", "SW", "W", "NW"][int((deg + 22.5) // 45) % 8]


def _first_rain(steps, p):
    return next((s for s in steps if s["island_wet_pct"] >= p["say_island_pct"]
                 or s.get("chance_pct", 0) >= p["say_chance"]), None)


def says_rain(now_pct, steps, p=PARAMS):
    """True when the summary line tells people to expect rain on the island within the hour."""
    return now_pct >= p["say_island_pct"] or _first_rain(steps, p) is not None


def summary(now_pct, steps, comes_from, p=PARAMS):
    first = _first_rain(steps, p)
    if now_pct >= p["say_island_pct"]:
        dry = next((s for s in steps if s["island_wet_pct"] < p["say_island_pct"]
                    and s.get("chance_pct", 0) < p["easing_chance"]), None)
        return ("Rain over the island now" +
                (", easing by about %s." % dry["time"] if dry else ", likely to go on for the next hour."))
    if first:
        kind = first["island_max"] if first["island_max"] != "dry" else "passing"
        return "%s showers likely over the island from about %s, moving in from the %s." % (
            kind.capitalize(), first["time"], compass(comes_from))
    top = max((s.get("chance_pct", 0) for s in steps), default=0)
    if top >= p["mostly_dry_chance"]:
        return "Mostly dry for the next hour, %d%% chance of a passing shower." % top
    return "Dry over the island for the next hour."


def write_outputs(out, report, extrap, rain, frames, gif_px=500):
    out.mkdir(parents=True, exist_ok=True)
    (out / "nowcast.json").write_text(json.dumps(report, indent=1))
    base = frames[-1][1].crop((0, 0, SIZE, SIZE)).convert("RGBA")
    clean = np.asarray(base).copy()
    clean[rain[-1] > 0] = list(BG) + [255]            # exact echo colours only, rings and coast stay
    clean = Image.fromarray(clean, "RGBA")
    pics = []
    for name, img in frames[-5:]:
        p = img.crop((0, 0, SIZE, SIZE))
        ImageDraw.Draw(p).text((10, 10), frame_time(name).strftime("%H:%M  radar"), fill=(0, 0, 0))
        pics.append(p.resize((gif_px, gif_px), Image.LANCZOS))
    for k, f in enumerate(extrap):
        layer = colourise(f)
        layer.save(out / ("f+%02d.png" % (STEP_MIN * (k + 1))))
        p = Image.alpha_composite(clean, layer).convert("RGB")
        ImageDraw.Draw(p).text((10, 10), "%s  forecast +%d min" % (report["steps"][k]["time"],
                                                                     STEP_MIN * (k + 1)), fill=(160, 0, 0))
        pics.append(p.resize((gif_px, gif_px), Image.LANCZOS))
    pics[0].save(out / "nowcast.gif", save_all=True, append_images=pics[1:], duration=500, loop=0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", help="folder of saved radar frames (default: fetch from weather.bm)")
    ap.add_argument("--out", default=str(Path(__file__).with_name("out")))
    ap.add_argument("--minutes", type=int, default=60)
    ap.add_argument("--members", type=int, default=20)
    a = ap.parse_args()
    frames = load_frames(a.frames) if a.frames else fetch_frames()
    if len(frames) < 3:
        sys.exit("Need at least 3 radar frames, got %d." % len(frames))
    report, extrap, rain = nowcast(frames, a.minutes, a.members)
    write_outputs(Path(a.out), report, extrap, rain, frames)
    print(report["summary"])
    print(json.dumps({k: report[k] for k in ("moving", "heaviest_within_100km")}))
    print(json.dumps(report["steps"][:3]))


if __name__ == "__main__":
    main()
