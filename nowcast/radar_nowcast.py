"""Rain nowcast for Bermuda from the Bermuda Weather Service 100 km radar, using pysteps.

Takes the last radar frames (one every 6 minutes), works out how the showers are moving, and
pushes them forward up to an hour. Writes:
  out/nowcast.json        when rain reaches the island, minute by minute, plus a one line summary
  out/nowcast.gif         the last half hour of radar followed by the forecast hour
  out/f+NN.png            each forecast frame as a see-through overlay (370 x 370, same grid as the radar)

Run:  python radar_nowcast.py                 (fetches the current frames from weather.bm)
      python radar_nowcast.py --frames DIR    (uses saved frames, named like 100km_sri-radar-2026-12-13-1831L.jpg)

Version
  0.1  2026-12-13  First version. Colour to rain rate is an estimate (the radar page shows no colour key),
                   see RAMP. Radar position fitted from the coastline drawn on the frames.

Not checked yet: the rain rates in RAMP against a rain gauge; how it does on a big squall line or a
hurricane band (tested only on the light scattered showers of 13 Dec 2026, 6:07pm to 6:31pm).
"""
import argparse, datetime as dt, json, re, sys, urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

BASE = "https://weather.bm/"
PAGE = BASE + "tools/graphics.asp?name=100KM%20SRI%20%28CROPPED%29&user="
DIR = "images/Radar/CurrentRadarAnimation_100km_sri_cropped/"
STEP_MIN = 6

# Grid: 370 x 370 px, radar at the centre, the 100 km ring is 185 px out, so about 0.54 km a pixel.
SIZE, CX, KM_PER_PX = 370, 185.5, 100 / 185.0
RADAR_LAT, RADAR_LON = 32.352, -64.66   # fitted to the coastline on the frames (St David's)

# Echo colours, light to heavy, with an estimated rain rate in mm/h. The page has no key, so these follow
# the usual radar colour order. Change here once checked against a gauge.
RAMP = [
    ((170, 235, 245), 0.2), ((100, 215, 235), 0.5), ((0, 190, 230), 1.0), ((0, 140, 220), 2.0),
    ((0, 80, 170), 3.0), ((0, 200, 0), 5.0), ((0, 140, 0), 8.0), ((255, 255, 0), 15.0),
    ((255, 170, 0), 25.0), ((255, 0, 0), 50.0), ((255, 0, 255), 100.0),
]
BG = np.array([204, 225, 254])


def fetch_frames(n=8):
    html = urllib.request.urlopen(PAGE, timeout=30).read().decode("utf-8", "replace")
    names = sorted(set(re.findall(re.escape(DIR) + r"([\w.-]+\.jpe?g)", html, flags=re.I)))[-n:]
    if not names:
        sys.exit("No radar frames on the weather.bm page.")
    out = []
    for name in names:
        data = urllib.request.urlopen(BASE + DIR + name, timeout=30).read()
        out.append((name, Image.open(__import__("io").BytesIO(data)).convert("RGB")))
    return out


def load_frames(folder):
    files = sorted(Path(folder).glob("*.jp*g"))
    return [(f.name, Image.open(f).convert("RGB")) for f in files]


def frame_time(name):
    m = re.search(r"(\d{4}-\d{2}-\d{2})-(\d{4})L", name)
    return dt.datetime.strptime(m.group(1) + m.group(2), "%Y-%m-%d%H%M")


def overlay_mask():
    """Pixels to ignore: the airport logo in the bottom right corner and anything outside 100 km."""
    yy, xx = np.mgrid[0:SIZE, 0:SIZE]
    m = np.hypot(xx - CX, yy - CX) > 184
    m |= (xx > 235) & (yy > 295)
    return m


def to_rain(img):
    """Radar picture to rain rate in mm/h. Background, rings, coast and labels come out as 0."""
    a = np.asarray(img, dtype=float)
    sat = a.max(2) - a.min(2)
    echo = (np.abs(a - BG).sum(2) > 45) & (sat > 50) & ~overlay_mask()
    cols = np.array([c for c, _ in RAMP], dtype=float)
    rates = np.array([r for _, r in RAMP])
    d = ((a[:, :, None, :] - cols[None, None]) ** 2).sum(3)
    r = rates[d.argmin(2)]
    return np.where(echo, r, 0.0)


def island_mask():
    """Bermuda's land on the radar grid, from the geoBoundaries outline (CC BY 4.0), widened by 1 km."""
    gj = json.loads((Path(__file__).with_name("BMU_ADM0.geojson")).read_text())
    geom = gj["features"][0]["geometry"]
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    im = Image.new("L", (SIZE, SIZE))
    d = ImageDraw.Draw(im)
    for p in polys:
        d.polygon([lonlat_to_px(lo, la) for lo, la in p[0]], fill=1, outline=1)
    m = np.asarray(im, bool)
    from scipy.ndimage import binary_dilation
    return binary_dilation(m, iterations=2)


def lonlat_to_px(lon, lat):
    x = (lon - RADAR_LON) * np.cos(np.radians(RADAR_LAT)) * 111.32 / KM_PER_PX + CX
    y = -(lat - RADAR_LAT) * 110.57 / KM_PER_PX + CX
    return (x, y)


def colourise(rain):
    """Rain rate back to the radar colours, see-through where dry."""
    out = np.zeros((SIZE, SIZE, 4), np.uint8)
    rates = np.array([r for _, r in RAMP])
    idx = np.abs(np.log(np.maximum(rain, 1e-3))[..., None] - np.log(rates)).argmin(2)
    cols = np.array([c for c, _ in RAMP], np.uint8)
    wet = rain >= 0.3          # drizzle under 0.3 mm/h is left off the picture
    out[..., :3] = cols[idx]
    out[..., 3] = np.where(wet, 255, 0)
    return Image.fromarray(out, "RGBA")


def nowcast(frames, minutes=60, members=20, seed=1):
    from pysteps import motion, nowcasts
    from pysteps.utils import transformation

    rain = np.array([to_rain(img) for _, img in frames])
    t_last = frame_time(frames[-1][0])
    n = minutes // STEP_MIN

    db, meta = transformation.dB_transform(rain, metadata={"zerovalue": 0.0, "threshold": 0.1,
                                                          "transform": None, "unit": "mm/h"},
                                           threshold=0.1, zerovalue=-15.0)
    db[~np.isfinite(db)] = -15.0
    velocity = motion.get_method("LK")(db)

    # Main forecast: carry the latest rain along the motion.
    extrap = nowcasts.get_method("extrapolation")(rain[-1], velocity, n)
    extrap = np.nan_to_num(extrap)

    # Ensemble: the same motion, with showers allowed to grow, shrink and appear, for a chance of rain.
    prob = None
    if rain[-3:].max() >= 0.1 and len(rain) >= 3:
        try:
            ens = nowcasts.get_method("steps")(
                db[-3:], velocity, n, n_ens_members=members, n_cascade_levels=6,
                precip_thr=meta["threshold"], kmperpixel=KM_PER_PX, timestep=STEP_MIN,
                noise_method="nonparametric", vel_pert_method="bps", mask_method="incremental",
                seed=seed, num_workers=1)
            ens, _ = transformation.dB_transform(ens, threshold=-10.0, inverse=True)
            prob = np.nan_to_num(ens) >= 0.1          # members x steps x y x x
        except Exception as e:                       # STEPS can fail on very little rain
            print("Ensemble skipped:", e)

    land = island_mask()
    steps = []
    for k in range(n):
        f = extrap[k]
        wet = (f >= 0.1) & land
        step = {
            "time": (t_last + dt.timedelta(minutes=STEP_MIN * (k + 1))).strftime("%H:%M"),
            "minutes": STEP_MIN * (k + 1),
            "island_wet_pct": round(100 * wet.sum() / land.sum(), 1),
            "island_max_mm_h": round(float(f[land].max()), 1),
        }
        if prob is not None:
            step["chance_pct"] = int(round(100 * prob[:, k][:, land].any(axis=1).mean()))
        steps.append(step)

    # Motion of the showers, in km/h and the compass direction they come from.
    u, v = np.median(velocity[0][rain[-1] > 0.1]) if (rain[-1] > 0.1).any() else 0, \
           np.median(velocity[1][rain[-1] > 0.1]) if (rain[-1] > 0.1).any() else 0
    speed = float(np.hypot(u, v) * KM_PER_PX * 60 / STEP_MIN)
    towards = (np.degrees(np.arctan2(u, -v)) + 360) % 360       # image y runs down
    comes_from = (towards + 180) % 360
    obs_island = float(((rain[-1] >= 0.1) & land).sum() / land.sum() * 100)

    return {
        "issued": t_last.strftime("%Y-%m-%d %H:%M") + " Bermuda time",
        "frames_used": [name for name, _ in frames],
        "moving": {"km_h": round(speed), "from": compass(comes_from)},
        "now_island_wet_pct": round(obs_island, 1),
        "steps": steps,
        "summary": summary(obs_island, steps, speed, comes_from),
        "method": "pysteps Lucas-Kanade motion, extrapolation, STEPS ensemble of %d" % members,
        "credits": "Radar: Bermuda Weather Service. Outline: geoBoundaries (CC BY 4.0). pysteps (BSD-3).",
    }, extrap, rain


def compass(deg):
    return ["N", "NE", "E", "SE", "S", "SW", "W", "NW"][int((deg + 22.5) // 45) % 8]


def summary(now_pct, steps, speed, comes_from):
    first = next((s for s in steps if s["island_wet_pct"] >= 1 or s.get("chance_pct", 0) >= 50), None)
    if now_pct >= 1:
        dry = next((s for s in steps if s["island_wet_pct"] < 1 and s.get("chance_pct", 0) < 30), None)
        return ("Rain over the island now" +
                (", easing by about %s." % dry["time"] if dry else ", likely to go on for the next hour."))
    if first:
        return "Showers likely over the island from about %s, moving in from the %s." % (
            first["time"], compass(comes_from))
    top = max((s.get("chance_pct", 0) for s in steps), default=0)
    if top >= 20:
        return "Mostly dry for the next hour, %d%% chance of a passing shower." % top
    return "Dry over the island for the next hour."


def write_outputs(out, report, extrap, rain, frames):
    out.mkdir(parents=True, exist_ok=True)
    (out / "nowcast.json").write_text(json.dumps(report, indent=1))
    base = frames[-1][1].convert("RGBA")
    # Clear the observed echoes from the base so the forecast is drawn on a clean chart.
    # Echo colours go. The rings, coast and labels are shades of the background (black blurred into
    # pale blue by the JPEG), so a pixel that is close to some shade of the background stays. The logo stays.
    clean = np.asarray(base).copy()
    a = clean[..., :3].astype(float)
    t = (a @ BG) / (BG @ BG)
    tinted = (np.linalg.norm(a - t[..., None] * BG, axis=2) > 28) & ~overlay_mask()
    clean[tinted] = list(BG) + [255]
    clean = Image.fromarray(clean, "RGBA")
    pics = []
    for name, img in frames[-5:]:
        p = img.convert("RGB")
        ImageDraw.Draw(p).text((6, 6), frame_time(name).strftime("%H:%M  radar"), fill=(0, 0, 0))
        pics.append(p)
    for k, f in enumerate(extrap):
        layer = colourise(f)
        layer.save(out / ("f+%02d.png" % (STEP_MIN * (k + 1))))
        p = Image.alpha_composite(clean, layer).convert("RGB")
        ImageDraw.Draw(p).text((6, 6), "%s  forecast +%d min" % (report["steps"][k]["time"],
                                                                   STEP_MIN * (k + 1)), fill=(160, 0, 0))
        pics.append(p)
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
    print(json.dumps(report["steps"][:3]))


if __name__ == "__main__":
    main()
