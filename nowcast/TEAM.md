# The radar team

Five agents (`.claude/agents/`), one per group in BUILD.md. The main chat is the coordinator.

| Agent | Owns (BUILD.md) | Never |
|---|---|---|
| radar-data | A: fetch, colour key, grid, archive; 11 gauge check | changes the forecast or scoring |
| forecaster | B: motion, forecast, chance, summary line; 19 to 21 | judges its own changes |
| scorekeeper | C: scoring, backtests, verdicts | edits the forecast it judges |
| delivery | D: 10 minute job, data branch, feed, animation | changes the live site without Matt's yes |
| designer | E: Now tab line, tap to play, previews | adds panels or badges, publishes anything live |

## The loop

1. Coordinator picks the next part from BUILD.md and gives it to its owner, with the goal and what is known.
2. The owner works on a `claude/` branch and hands back a short status: what changed, what was measured, what is unverified.
3. Any forecast change goes to the scorekeeper: `backtest.py` on the saved frames, same issue times for every
   version, against the current settings and "no change". Verdict: KEEP, DROP or NEED MORE DATA.
4. Wording or look changes go to the designer, then to Matt as a preview on his phone.
5. Coordinator reports to Matt in a few lines. Nothing reaches the live site, or main, without his yes.
6. BUILD.md is updated: status of each part.

## Rules for everyone

- Accuracy of the weather first, then design and interface. The site must not get busy.
- Run agents only for a real job (a part, or a weekly tuning round), not continuously.
- Short replies, plain words, no dashes as punctuation. Matt is often on his phone.

## The replay tool

`nowcast/backtest.py` replays the forecast with any settings over the saved frames and scores it exactly like
the live job. Settings it can change are in PARAMS at the top of `radar_nowcast.py`.
It needs a few days of showers in the archive before a verdict means anything (the scorekeeper's bar is about
30 wet cases per lead time).
