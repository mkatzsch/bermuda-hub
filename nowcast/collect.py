"""Save radar frames, run the nowcast, and score old forecasts against what the radar then showed.

Meant to run every 10 minutes (GitHub Actions, .github/workflows/nowcast.yml). Nothing here touches
the website. Everything goes under the data folder given with --data:

  frames/YYYY-MM-DD/HHMM.png        each radar frame as rain bands (0 dry, 1..32 the key's bands), UTC
  forecasts/YYYY-MM-DD/HHMM.json    the nowcast issued from that frame (summary, island steps, chances)
  forecasts/YYYY-MM-DD/HHMM+30.png  forecast rain bands 30 and 60 minutes ahead
  scores.csv                        one row per forecast and lead time, added once the radar has caught up
  score_summary.md                  how good it has been, last 7 days and all time, against "no change"
  latest.json                       the newest nowcast, small, for the site to read later

Scoring, at 30 and 60 minutes ahead (rain = 0.5 mm/h or more):
  island   did it say rain over the island, and was there?  (hit, miss, false alarm, correct dry)
  line     did the one line summary say rain in the next hour, and did any fall on the island?
  chance   Brier score of the chance of rain over the island (0 perfect, lower is better)
  area     CSI and FSS (5 km) over the whole 100 km circle, light (0.5) and moderate (4 mm/h) rain
Every score is also worked out for persistence, "the radar now stays as it is", the bar to beat.

Version
  0.2  2026-12-13  score_row() split out for backtest.py.
  0.1  2026-12-13  First version.
"""
import argparse, csv, datetime as dt, json, re, shutil, urllib.request, io
from pathlib import Path

import numpy as np
from PIL import Image

import radar_nowcast as rn

LEADS = (30, 60)
WET = 0.5            # mm/h, a real shower
RATES = np.array([rn.RATE[c] for c, _ in rn.KEY])
KEEP_DAYS = 30       # pictures older than this are deleted; scores are kept for good

FIELDS = ["issued_utc", "lead_min", "obs_wet_px", "fc_island", "obs_island", "persist_island", "chance_pct",
          "line_says_rain", "obs_rain_within_lead", "csi_light", "csi_light_persist", "csi_mod", "csi_mod_persist",
          "fss_light", "fss_light_persist", "fss_mod", "fss_mod_persist"]


def to_bands(rain):
    idx = np.zeros(rain.shape, np.uint8)
    w = rain > 0
    idx[w] = np.abs(RATES[None, :] - rain[w][:, None]).argmin(1) + 1
    return idx


def from_bands(idx):
    return np.where(idx > 0, RATES[np.maximum(idx.astype(int) - 1, 0)], 0.0)


def utc_of(name):
    m = re.search(r"(\d{4}-\d{2}-\d{2})-(\d{4})", name)
    return dt.datetime.strptime(m.group(1) + m.group(2), "%Y-%m-%d%H%M").replace(tzinfo=dt.timezone.utc)


def frame_path(data, t):
    return data / "frames" / t.strftime("%Y-%m-%d") / (t.strftime("%H%M") + ".png")


def fc_path(data, t, suffix):
    return data / "forecasts" / t.strftime("%Y-%m-%d") / (t.strftime("%H%M") + suffix)


def save_png(path, idx):
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(idx).save(path, "PNG", optimize=True)


def load_obs(data, t, slack=2):
    """Saved radar rain at time t, allowing a couple of minutes either way."""
    for d in range(-slack, slack + 1):
        p = frame_path(data, t + dt.timedelta(minutes=d))
        if p.exists():
            return from_bands(np.asarray(Image.open(p)))
    return None


def save_frames(data, frames):
    new = 0
    for name, img in frames:
        p = frame_path(data, utc_of(name))
        if not p.exists():
            save_png(p, to_bands(rn.to_rain(img)))
            new += 1
    return new


def run_forecast(data, frames, members):
    t = utc_of(frames[-1][0])
    if fc_path(data, t, ".json").exists():
        return None
    report, extrap, rain = rn.nowcast(frames, 60, members)
    report["issued_utc"] = t.strftime("%Y-%m-%dT%H:%MZ")
    p = fc_path(data, t, ".json")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(report, indent=1))
    for lead in LEADS:
        save_png(fc_path(data, t, "+%d.png" % lead), to_bands(extrap[lead // rn.STEP_MIN - 1]))
    small = {k: report[k] for k in ("issued", "issued_utc", "summary", "moving", "heaviest_within_100km")}
    small["steps"] = report["steps"]
    (data / "latest.json").write_text(json.dumps(small, indent=1))
    return report


def scores_done(path):
    if not path.exists():
        return set()
    with path.open() as f:
        return {(r["issued_utc"], int(r["lead_min"])) for r in csv.DictReader(f)}


def cat(pred, obs, thr):
    from pysteps.verification.detcatscores import det_cat_fct
    if not (pred >= thr).any() and not (obs >= thr).any():
        return ""
    return round(float(det_cat_fct(pred, obs, thr, ["CSI"])["CSI"]), 3)


def fss(pred, obs, thr):
    from pysteps.verification.spatialscores import fss as f
    if not (pred >= thr).any() and not (obs >= thr).any():
        return ""
    return round(float(f(pred, obs, thr, int(round(5 / rn.KM_PER_PX)))), 3)


def score_row(issued_utc, lead, fc, now_obs, obs, within, chance, says, land):
    """One forecast at one lead time against what the radar showed. Used live and by backtest.py."""
    return {
        "issued_utc": issued_utc, "lead_min": lead, "obs_wet_px": int((obs >= WET).sum()),
        "fc_island": int(((fc >= WET) & land).any()), "obs_island": int(((obs >= WET) & land).any()),
        "persist_island": int(((now_obs >= WET) & land).any()), "chance_pct": chance,
        "line_says_rain": int(says),
        "obs_rain_within_lead": int(any(((o >= WET) & land).any() for o in within)),
        "csi_light": cat(fc, obs, WET), "csi_light_persist": cat(now_obs, obs, WET),
        "csi_mod": cat(fc, obs, 4.0), "csi_mod_persist": cat(now_obs, obs, 4.0),
        "fss_light": fss(fc, obs, WET), "fss_light_persist": fss(now_obs, obs, WET),
        "fss_mod": fss(fc, obs, 4.0), "fss_mod_persist": fss(now_obs, obs, 4.0),
    }


def score(data, land):
    path = data / "scores.csv"
    done = scores_done(path)
    rows = []
    for jf in sorted((data / "forecasts").glob("*/*.json")):
        rep = json.loads(jf.read_text())
        t0 = dt.datetime.strptime(rep["issued_utc"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=dt.timezone.utc)
        now_obs = load_obs(data, t0, slack=0)
        for lead in LEADS:
            key = (rep["issued_utc"], lead)
            if key in done:
                continue
            obs = load_obs(data, t0 + dt.timedelta(minutes=lead))
            fp = fc_path(data, t0, "+%d.png" % lead)
            if obs is None or now_obs is None or not fp.exists():
                continue
            fc = from_bands(np.asarray(Image.open(fp)))
            step = rep["steps"][lead // rn.STEP_MIN - 1]
            within = [load_obs(data, t0 + dt.timedelta(minutes=m)) for m in range(rn.STEP_MIN, lead + 1, rn.STEP_MIN)]
            within = [o for o in within if o is not None]
            says = rep.get("says_rain", not rep["summary"].startswith(("Dry", "Mostly dry")))
            rows.append(score_row(rep["issued_utc"], lead, fc, now_obs, obs, within,
                                  step.get("chance_pct", ""), says, land))
    if rows:
        new = not path.exists()
        with path.open("a", newline="") as f:
            w = csv.DictWriter(f, FIELDS)
            if new:
                w.writeheader()
            w.writerows(rows)
    return len(rows)


def summarise(data):
    path = data / "scores.csv"
    if not path.exists():
        return
    with path.open() as f:
        rows = list(csv.DictReader(f))
    now = dt.datetime.now(dt.timezone.utc)
    out = ["# Nowcast scores", "", "Updated %s. Rain means 0.5 mm/h or more. \"No change\" is the radar "
           "now kept as it is: the forecast has to beat it to be worth showing." % now.strftime("%Y-%m-%d %H:%M UTC"), ""]
    for title, days in (("Last 7 days", 7), ("All time", None)):
        sel = [r for r in rows if days is None or
               now - dt.datetime.strptime(r["issued_utc"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=dt.timezone.utc)
               <= dt.timedelta(days=days)]
        out += ["## " + title, ""]
        out += ["| | 30 min | 60 min |", "|---|---|---|"]
        lines = {}
        for lead in LEADS:
            s = [r for r in sel if int(r["lead_min"]) == lead]
            lines.setdefault("Forecasts scored", []).append(str(len(s)))
            lines.setdefault("Island: right (forecast / no change)", []).append(
                "%s / %s" % (pct(s, "fc_island"), pct(s, "persist_island")))
            lines.setdefault("Island rain caught (forecast / no change)", []).append(
                "%s / %s" % (pod(s, "fc_island"), pod(s, "persist_island")))
            lines.setdefault("Island false alarms (forecast / no change)", []).append(
                "%s / %s" % (far(s, "fc_island"), far(s, "persist_island")))
            lines.setdefault("Summary line right about the next hour", []).append(line_right(s))
            lines.setdefault("Chance of rain, Brier (lower is better)", []).append(brier(s))
            for k, label in (("csi_light", "Area CSI, light"), ("csi_mod", "Area CSI, moderate"),
                             ("fss_light", "Area FSS 5 km, light"), ("fss_mod", "Area FSS 5 km, moderate")):
                lines.setdefault(label + " (forecast / no change)", []).append(
                    "%s / %s" % (mean(s, k), mean(s, k + "_persist")))
        out += ["| %s | %s |" % (k, " | ".join(v)) for k, v in lines.items()] + [""]
    (data / "score_summary.md").write_text("\n".join(out))


def pct(s, k):
    s = [r for r in s if r[k] != ""]
    return "%d%%" % round(100 * sum(int(r[k]) == int(r["obs_island"]) for r in s) / len(s)) if s else "n/a"


def pod(s, k):
    wet = [r for r in s if r["obs_island"] == "1"]
    return "%d of %d" % (sum(r[k] == "1" for r in wet), len(wet)) if wet else "no rain yet"


def far(s, k):
    said = [r for r in s if r[k] == "1"]
    return "%d of %d" % (sum(r["obs_island"] == "0" for r in said), len(said)) if said else "none"


def line_right(s):
    s = [r for r in s if int(r["lead_min"]) == 60]
    if not s:
        return "n/a"
    return "%d%%" % round(100 * sum(r["line_says_rain"] == r["obs_rain_within_lead"] for r in s) / len(s))


def brier(s):
    s = [r for r in s if r["chance_pct"] != ""]
    if not s:
        return "n/a"
    return "%.3f" % np.mean([(int(r["chance_pct"]) / 100 - int(r["obs_island"])) ** 2 for r in s])


def mean(s, k):
    v = [float(r[k]) for r in s if r[k] != ""]
    return "%.2f" % np.mean(v) if v else "n/a"


def prune(data):
    cut = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=KEEP_DAYS)).strftime("%Y-%m-%d")
    for sub in ("frames", "forecasts"):
        for d in (data / sub).glob("*"):
            if d.is_dir() and d.name < cut:
                shutil.rmtree(d)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--frames", help="folder of saved radar PNGs instead of fetching (for testing)")
    ap.add_argument("--members", type=int, default=20)
    a = ap.parse_args()
    data = Path(a.data)
    data.mkdir(parents=True, exist_ok=True)
    try:
        frames = rn.load_frames(a.frames) if a.frames else rn.fetch_frames()
    except Exception as e:                 # weather.bm down or slow: note it and try again next run
        log = data / "fetch_failures.txt"
        with log.open("a") as f:
            f.write("%s  %s\n" % (dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), e))
        print("radar fetch failed:", e)
        frames = []
    print("radar frames:", len(frames), "new saved:", save_frames(data, frames) if frames else 0)
    if len(frames) >= 3:
        rep = run_forecast(data, frames, a.members)
        print("forecast:", rep["summary"] if rep else "already done for this frame")
    print("scored:", score(data, rn.land_mask()))
    summarise(data)
    prune(data)


if __name__ == "__main__":
    main()
