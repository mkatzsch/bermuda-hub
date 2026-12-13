# Rain nowcast

Short term rain forecast for Bermuda from the Bermuda Weather Service 100 km radar (the uncropped
SRI pictures, which carry the colour key), using pysteps.
It finds how the showers are moving across the last radar frames (one every 6 minutes) and carries
them forward an hour. A 20 member STEPS ensemble gives the chance of rain over the island.

Install (Windows, in this folder):  `py -m pip install -r requirements.txt`
Run:  `py radar_nowcast.py`  (fetches the live frames, about 1.5 minutes; `--members 10` halves it)

Writes `out/nowcast.json` (summary line, shower speed and direction, island rain every 6 minutes),
`out/nowcast.gif` (last half hour of radar, then the forecast) and `out/f+NN.png` overlays.

`sample_2026-12-13_1837.gif` is a run on light showers from 6:13pm to 6:37pm on 13 Dec 2026.

Rain rates come from the radar's own colour key (dBR, one band per dB): Weak 1, Moderate 4,
Strong 16, Intensive 100, Extreme 316 mm/h. The key has labels but no numbers, so Weak = 1 mm/h is
read from the band spacing (the only round reading that also gives Moderate 4 and Strong 16).
Worth one check against a rain gauge.

Credits: radar, Bermuda Weather Service. Island outline, geoBoundaries (CC BY 4.0). pysteps (BSD-3).

## Accuracy tracking

`collect.py` runs every 10 minutes from `.github/workflows/nowcast.yml` (GitHub Actions). It saves each radar
frame, runs the forecast, and scores forecasts from 30 and 60 minutes earlier against what the radar then
showed, side by side with "no change" (the radar kept as it is), which the forecast has to beat.
Results go to the `nowcast-data` branch: `score_summary.md` (the table to read), `scores.csv`, `latest.json`,
and 30 days of frames. Nothing on the website changes. GitHub only runs scheduled jobs from `main`.
