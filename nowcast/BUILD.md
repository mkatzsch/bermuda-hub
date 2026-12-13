# Radar build: the parts

Priorities (Matt, 13 Dec 2026): accuracy of the weather first, then design and interface. Keep it calm, not busy.
Nothing goes on the site until the scores show it beats "no change". Who owns what: TEAM.md.

| # | Part | What it does | Status |
|---|---|---|---|
| **A** | **Radar in** | | |
| 1 | Frame fetch | Last half hour of the 100 km radar from weather.bm, every 10 min | Done, running |
| 2 | Colour key | Radar colours to rain in mm/h, from the radar's own key | Done. Weak = 1 mm/h is read from the band spacing, needs one gauge check (11) |
| 3 | Geography | Radar position, scale, Bermuda's outline on the radar grid | Done |
| 4 | Archive | Every frame kept as a small rain picture, 30 days | Done, running |
| **B** | **Forecast** | | |
| 5 | Motion | Which way and how fast the showers move (pysteps) | Done |
| 6 | One hour ahead | Showers carried forward in 6 minute steps | Done |
| 7 | Chance of rain | 20 slightly different runs give a % chance over the island | Done |
| 8 | Summary line | One sentence: "Dry for the next hour", "Showers from about 7:10pm" | Done, wording not yet seen by users |
| **C** | **Accuracy** | | |
| 9 | Scoring | Each forecast checked against the radar 30 and 60 min later, next to "no change" | Running |
| 10 | Score table | score_summary.md on the nowcast-data branch, last 7 days and all time | Running |
| 11 | Gauge check | Radar rain over the airport against the airport's rain readings | Not started, needs a rainy day |
| 12 | Tuning | Rain thresholds, how far ahead to forecast, the island rule, when to say "likely" | Replay tool built (backtest.py); waits on a few days of showers |
| **D** | **Delivery** | | |
| 13 | Runner | GitHub Actions, every 10 min | Running |
| 14 | Feed for the site | latest.json somewhere the site can read it (the data branch is not served) | Not started |
| 15 | Forecast animation | The radar loop with the forecast hour added, published by the runner | Works locally, not published |
| **E** | **Interface** | | |
| 16 | Now tab line | One line under the radar | Not built, waits on 12 |
| 17 | Tap to play | Tapping the radar plays the forecast hour, no new panel | Not built |
| 18 | Design preview | Private mock up of 16 and 17 to judge on a phone | Not built |
| **F** | **Later, only if it earns it** | | |
| 19 | 250 km radar | Sees showers further out, so a longer warning (2 to 3 hours in a trade wind) | Idea |
| 20 | Storm bands | Arrival time of hurricane rain bands | Idea |
| 21 | Beyond the hour | Hand over from radar to the hourly model after 60 min | Idea |
