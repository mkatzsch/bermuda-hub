# Rain nowcast

Short term rain forecast for Bermuda from the Bermuda Weather Service 100 km radar, using pysteps.
It finds how the showers are moving across the last radar frames (one every 6 minutes) and carries
them forward an hour. A 20 member STEPS ensemble gives the chance of rain over the island.

Install (Windows, in this folder):  `py -m pip install -r requirements.txt`
Run:  `py radar_nowcast.py`  (fetches the live frames, about 30 seconds)

Writes `out/nowcast.json` (summary line, shower speed and direction, island rain every 6 minutes),
`out/nowcast.gif` (last half hour of radar, then the forecast) and `out/f+NN.png` overlays.

`sample_2026-12-13_1831.gif` is the first run, on light showers from 6:07pm to 6:31pm on 13 Dec 2026.

Not checked yet: the colour to mm/h table (RAMP in the script) is an estimate because the radar page has
no colour key. Needs comparing with a rain gauge before the numbers are shown to anyone.

Credits: radar, Bermuda Weather Service. Island outline, geoBoundaries (CC BY 4.0). pysteps (BSD-3).
