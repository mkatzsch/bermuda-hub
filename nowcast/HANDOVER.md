# Radar nowcast: handover

Written Sunday 13 December 2026, 7:50pm Bermuda time, for a new chat.

## Start here

**What Matt wants (his words):** "the most important feature is the accuracy of the weather and the design and
user interface", and the site "can't be too busy". The map is being built in a separate chat; this work is
the radar only.

**Where it stands:** a rain forecast for the next hour from the Bermuda Weather Service radar, using pysteps.
It works and is being scored, but nothing is on the website. The next decision is moving it to the private
repo (below), then letting a few days of showers build up so the scores mean something.

**Rules:** short replies, Matt is often on his phone. No dashes as punctuation. Nothing goes on the live site
or `main` without Matt's yes. Ask before any change outside the session.

## What exists and where

Everything is in the PUBLIC repo `mkatzsch/bermuda-hub` today. Matt asked to move it to the private repo
`mkatzsch/AiTide-private` (steps below).

| What | Where |
|---|---|
| Forecast | `nowcast/radar_nowcast.py` 0.3: reads the radar, moves the showers forward an hour, chance of rain, one line summary. All settings in PARAMS. |
| Collector and scorer | `nowcast/collect.py` 0.2: saves frames, runs the forecast, scores old forecasts at 30 and 60 min against "no change" |
| Replay tool | `nowcast/backtest.py` 0.1: reruns any settings over the saved frames, scored on the same times |
| 10 minute job | `.github/workflows/nowcast.yml` (on `main`), writes to the `nowcast-data` branch |
| Saved data | `nowcast-data` branch: frames/, forecasts/, scores.csv, score_summary.md, latest.json |
| Build list | `nowcast/BUILD.md`: 21 parts with status |
| Team | `.claude/agents/` five agents and `nowcast/TEAM.md` the loop |
| Island outline | `nowcast/BMU_ADM0.geojson` (geoBoundaries, CC BY 4.0) |
| Sample | `nowcast/sample_2026-12-13_1837.gif` |

What is on which branch:
* `main`: nowcast 0.2 code, collect 0.1, the workflow (merged with Matt's yes at 7:05pm). The live job runs this.
* `claude/gifted-fermi-w0rjfu`: everything above, newest (forecast 0.3, collect 0.2, backtest, agents, TEAM.md, this file).
* `nowcast-data`: the archive. Only 5 frames so far (see open items).

## How it works, in short

* Source: the uncropped 100 km radar, `https://weather.bm/tools/graphics.asp?name=100KM%20SRI&user=`, frames
  under `images/Radar/CurrentRadarAnimation_100km_sri/`, PNG, 1032 x 700, file names in UTC, one every 6 min,
  the page holds the last 5 (half an hour). The cropped JPEGs have no colour key, do not use them.
* Grid: map part is 700 x 700, radar at the centre (349.5, 349.5), 50 km ring at 175 px, 0.286 km a pixel.
  Radar at 32.352 N, 64.66 W (St David's), fitted to the drawn coastline.
* Colour key: exact match to 32 bands in dBR, one dB a band. Weak = 1 mm/h, Moderate 4, Strong 16,
  Intensive 100, Extreme 316. The key has labels but no numbers: Weak = 1 mm/h is read from the spacing and
  is NOT verified (BUILD.md part 11, gauge check).
* Forecast: pysteps Lucas-Kanade motion, extrapolation to 60 min, STEPS ensemble of 20 for the chance of rain.
  About 1.5 minutes a run here, 2.5 on a GitHub runner.
* Scoring: island hit, miss, false alarm; summary line right about the next hour; Brier for the chance; CSI and
  FSS (5 km) over the whole circle. Always next to "no change", which the forecast must beat.

First results, too few to mean anything: at 30 minutes the forecast placed the showers far better than "no
change" (FSS 0.66 to 0.69 against 0.10 to 0.19). DARTS motion did much worse than Lucas-Kanade.

## Install and run

```
pip install -r nowcast/requirements.txt      # pysteps pinned to 1.21.6: 2.x changed every function to xarray
cd nowcast
python radar_nowcast.py                       # live frames, writes out/nowcast.json, out/nowcast.gif
python collect.py --data <folder>             # what the 10 minute job runs
python backtest.py --data <nowcast-data checkout> --try '{"motion_frames": 3}' --wet-only
```

On Linux with the Debian Python, pysteps' dependency jsmin fails to build ("install_layout"): use a venv.
The cloud environment "bermuda-hub" (personal, made 13 Dec) allows weather.bm; the Default one does not.

## Moving it to the private repo

Recommended split: the code, agents and notes go private; only the small output the site shows stays public.

**Decide first: where the 10 minute job runs.** Actions minutes are free and unlimited on a public repo,
capped on a private one (2,000 a month on a free account; this job needs about 10,800).
1. **Keep the job in the public repo, code private.** The job checks out the private code with a read only
   deploy key or fine grained token saved as a public repo secret. Free, but the job file and data stay public.
2. **Job in the private repo, every 30 min instead of 10.** About 3,600 min a month: needs a paid plan or
   GitHub Pro (3,000) plus a little extra. The page keeps 30 min of frames, so 30 min loses none if runs are on time.
3. **Job on Matt's laptop** (Task Scheduler every 10 min). Free and private, but only while the laptop is on.
My suggestion: 1 while the scores build up, revisit once the forecast earns a place on the site.

**Steps (needs Matt's yes for each push and delete):**
1. Attach the private repo in a new session (add_repo mkatzsch/AiTide-private, push access).
2. Copy into it, e.g. under `bermuda-hub/nowcast/`: `nowcast/` (all files), `.claude/agents/*.md`,
   and the workflow if option 2. Keep the version headers. Commit there.
3. Move the data: push the `nowcast-data` branch to the private repo, or start fresh (5 frames so far, nothing lost).
4. Set up the job for the chosen option. For option 1: change the checkout step in `nowcast.yml` to check out
   the private repo with the secret; it still writes to the public `nowcast-data`, or to the private repo if
   the data should be private too.
5. Check one run end to end (workflow_dispatch) before removing anything public.
6. Clean the public repo:
   * delete `nowcast/` and, unless option 1, `.github/workflows/nowcast.yml` from `main` (normal commit);
   * delete the branches `claude/gifted-fermi-w0rjfu` and, if the data moved, `nowcast-data`.
   * **The old commits stay public in `main`'s history.** Removing them needs a history rewrite and force push
     of `main`, which the laptop build also pushes to. Do not do that without Matt's explicit yes and a plan
     for the laptop's copy. The code is not secret (no keys, no personal data), so a normal delete may be enough.
7. Update this file and BUILD.md with where things now live.

## Open items

* **The 10 minute schedule had not fired** by 7:47pm, 40 minutes after the workflow reached `main`. The manual
  run worked. GitHub can take a while to pick up a new schedule; check `gh api repos/mkatzsch/bermuda-hub/actions/runs`.
  If still nothing, look at the repo's Actions settings.
* `main` runs the older code (0.2 / collect 0.1). Fine for collecting frames; merge the branch when ready.
* The agents only load in sessions started from a branch that has `.claude/agents/`.
* Gauge check (part 11) needs a day with rain at the airport.
* Site feed and animation (parts 14, 15) not started: the data branch is not served by GitHub Pages.
* Designer preview (part 18) can start any time; it does not wait on the scores.

## Credits owed on any page that uses this

Radar: Bermuda Weather Service. Island outline: geoBoundaries (CC BY 4.0). pysteps (BSD 3 clause).
