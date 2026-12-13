"""Replay the forecast over saved radar frames, with any settings, and score it. The Scorekeeper's tool.

Each run is scored exactly like the live job (collect.score_row), so a replay and the live table agree.
A setting change is only worth keeping if it beats the current settings AND "no change" on the same frames.

Run (from this folder, with the nowcast-data branch checked out somewhere, e.g. ../../nowcast-data):
  python backtest.py --data ../../nowcast-data                       current settings, every saved frame
  python backtest.py --data D --try '{"motion": "darts"}'             one change against the current settings
  python backtest.py --data D --try variants.json                     a list of changes: [{"name":..., ...}, ...]
  python backtest.py --data D --from 2026-12-14 --to 2026-12-20 --stride 2 --wet-only

  --wet-only   skip issue times with no rain within 100 km in the last 3 frames and none at the lead time
               (those forecasts are always "dry" and always right, so they only pad the numbers; they are
               still counted as correct dry calls in the "with dry" line of the report)
  --no-ensemble  quick look: extrapolation only, no chance of rain (about 20x faster)

Writes backtests/<stamp>/ under --out (default ./out): one CSV of rows per variant and report.md comparing them.

Version
  0.1  2026-12-13  First version.
"""
import argparse, csv, datetime as dt, json, re, sys, time
from pathlib import Path

import numpy as np
from PIL import Image

import radar_nowcast as rn
import collect as co


def archive_times(data, start=None, end=None):
    out = []
    for p in sorted((Path(data) / "frames").glob("*/*.png")):
        t = dt.datetime.strptime(p.parent.name + p.stem, "%Y-%m-%d%H%M").replace(tzinfo=dt.timezone.utc)
        if start and t.date() < start or end and t.date() > end:
            continue
        out.append(t)
    return out


class Frames:
    """Saved frames by time, loaded once."""
    def __init__(self, data):
        self.data, self.cache = Path(data), {}

    def get(self, t, slack=2):
        for d in [0] + [x for k in range(1, slack + 1) for x in (-k, k)]:
            tt = t + dt.timedelta(minutes=d)
            if tt not in self.cache:
                p = co.frame_path(self.data, tt)
                self.cache[tt] = co.from_bands(np.asarray(Image.open(p))) if p.exists() else None
            if self.cache[tt] is not None:
                return self.cache[tt]
        return None

    def history(self, t, n):
        """The n frames up to t, 6 minutes apart, or None if any is missing."""
        out = [self.get(t - dt.timedelta(minutes=rn.STEP_MIN * k), slack=1) for k in range(n - 1, -1, -1)]
        return None if any(f is None for f in out) else np.array(out)


def run_variant(name, params, frames, times, leads, wet_only, log, n_hist):
    """n_hist is the same for every variant, so all are scored on exactly the same issue times."""
    p = dict(rn.PARAMS, **params)
    land = rn.land_mask()
    thr = 10 ** (rn.KEY[0][1] / 10)
    rows, skipped, failed, t0 = [], 0, [], time.time()
    for i, t in enumerate(times):
        hist = frames.history(t, n_hist)
        targets = {L: frames.get(t + dt.timedelta(minutes=L)) for L in leads}
        if hist is None or all(v is None for v in targets.values()):
            continue
        if wet_only and (hist[-3:] >= thr).sum() == 0 and all(v is None or (v >= thr).sum() == 0
                                                              for v in targets.values()):
            skipped += 1
            continue
        try:
            rep, extrap = rn.forecast(hist, t.astimezone(rn.BDA), max(leads), p)
        except Exception as e:             # a setting the method cannot take: count it, do not stop
            failed.append("%s: %s" % (t.strftime("%H:%MZ"), e))
            continue
        for L, obs in targets.items():
            if obs is None:
                continue
            within = [frames.get(t + dt.timedelta(minutes=m)) for m in range(rn.STEP_MIN, L + 1, rn.STEP_MIN)]
            within = [o for o in within if o is not None]
            step = rep["steps"][L // rn.STEP_MIN - 1]
            row = co.score_row(t.strftime("%Y-%m-%dT%H:%MZ"), L, extrap[L // rn.STEP_MIN - 1], hist[-1], obs,
                               within, step.get("chance_pct", ""), rep["says_rain"], land)
            rows.append(row)
        if log and i % 20 == 0:
            print("  %s: %d of %d issue times, %.0fs" % (name, i, len(times), time.time() - t0))
    return rows, skipped, failed


def report_lines(results, leads, skipped):
    names = list(results)
    out = []
    for L in leads:
        out += ["### %d minutes ahead" % L, "",
                "| | " + " | ".join(names) + " | no change |", "|---|" + "---|" * (len(names) + 1)]

        def line(label, f, g=None):
            vals = [f([r for r in results[n] if int(r["lead_min"]) == L]) for n in names]
            base = (g or f)([r for r in results[names[0]] if int(r["lead_min"]) == L], persist=True)
            out.append("| %s | %s | %s |" % (label, " | ".join(vals), base))

        line("Forecasts scored", lambda s, persist=False: str(len(s)))
        line("Island right", lambda s, persist=False: co.pct(s, "persist_island" if persist else "fc_island"))
        line("Island rain caught", lambda s, persist=False: co.pod(s, "persist_island" if persist else "fc_island"))
        line("Island false alarms", lambda s, persist=False: co.far(s, "persist_island" if persist else "fc_island"))
        if L == 60:
            line("Summary line right (next hour)", lambda s, persist=False: "" if persist else co.line_right(s))
        line("Chance, Brier (lower better)", lambda s, persist=False: "" if persist else co.brier(s))
        for k, lab in (("csi_light", "Area CSI light"), ("csi_mod", "Area CSI moderate"),
                       ("fss_light", "Area FSS 5 km light"), ("fss_mod", "Area FSS 5 km moderate")):
            line(lab, lambda s, persist=False, k=k: co.mean(s, k + "_persist" if persist else k))
        out.append("")
    out.append("Dry issue times skipped by --wet-only (always right, not in the table): %d" % skipped)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="folder holding frames/ (the nowcast-data branch)")
    ap.add_argument("--try", dest="trial", help="JSON of settings to change, or a file with a list of them")
    ap.add_argument("--from", dest="start")
    ap.add_argument("--to", dest="end")
    ap.add_argument("--stride", type=int, default=1, help="use every Nth issue time")
    ap.add_argument("--wet-only", action="store_true")
    ap.add_argument("--no-ensemble", action="store_true")
    ap.add_argument("--leads", default="30,60")
    ap.add_argument("--out", default=str(Path(__file__).with_name("out")))
    a = ap.parse_args()

    leads = tuple(int(x) for x in a.leads.split(","))
    d = lambda s: dt.date.fromisoformat(s) if s else None
    times = archive_times(a.data, d(a.start), d(a.end))[::a.stride]
    if not times:
        sys.exit("No saved frames in that range.")

    variants = [("current", {})]
    if a.trial:
        t = a.trial
        spec = json.loads(Path(t).read_text()) if Path(t).exists() else json.loads(t)
        for i, v in enumerate(spec if isinstance(spec, list) else [spec]):
            v = dict(v)
            variants.append((v.pop("name", "try %d" % (i + 1)), v))
    if a.no_ensemble:
        variants = [(n, dict(v, ensemble=False)) for n, v in variants]
    unknown = {k for _, v in variants for k in v} - set(rn.PARAMS)
    if unknown:
        sys.exit("Unknown settings: %s. Known: %s" % (", ".join(sorted(unknown)), ", ".join(rn.PARAMS)))

    frames = Frames(a.data)
    print("Replaying %d issue times, %s to %s, %d variant(s)" % (len(times), times[0], times[-1], len(variants)))
    n_hist = max(max(3, dict(rn.PARAMS, **v)["motion_frames"]) for _, v in variants)
    results, skipped, failures = {}, 0, {}
    for name, params in variants:
        results[name], skipped, failures[name] = run_variant(name, params, frames, times, leads, a.wet_only,
                                                             True, n_hist)

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M")
    out = Path(a.out) / "backtests" / stamp
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in results.items():
        with (out / (re.sub(r"\W+", "_", name) + ".csv")).open("w", newline="") as f:
            w = csv.DictWriter(f, co.FIELDS)
            w.writeheader()
            w.writerows(rows)
    lines = ["# Backtest %s" % stamp, "",
             "Frames: %s to %s, every %d, %s. Settings tried:" % (times[0], times[-1], a.stride,
                                                                "wet times only" if a.wet_only else "all times"), ""]
    lines += ["* **%s**: %s" % (n, json.dumps(v) if v else "current settings") for n, v in variants] + [""]
    lines += report_lines(results, leads, skipped)
    for name, f in failures.items():
        if f:
            lines += ["", "**%s failed on %d issue times**, first: %s" % (name, len(f), f[0])]
    (out / "report.md").write_text("\n".join(lines))
    print("\n".join(lines))
    print("\nSaved to", out)


if __name__ == "__main__":
    main()
