---
name: de-rock
description: Use before changing, fixing, checking or publishing anything in De Rock (the Bermuda everything app), whether in the private build project or in the public bermuda-hub repo. Explains that bermuda-hub holds only built output, where each part is really made, what must never be hand edited, and how to check a page before it goes live.
---

<!--
De Rock site skill: how the site is built and published, and how to change it safely.
Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub
Version: 1.2
Last Updated: 2026-12-13

Change Log
  1.2 2026-12-13  The published hub.html is now a redirect to index.html (run.py 2.39, Matt's call). Table
                  updated and the open question removed.
  1.1 2026-12-13  Checked against the build code (run.py 2.38) on Matt's laptop. Every UNCONFIRMED item is
                  answered: the source is a private repo, the build runs once a day at 6am (not hourly), and
                  run.py's publish_site() mirrors docs into bermuda-hub, deleting anything not in docs. Fixed:
                  share pages are p-*.html (places) as well as e-*.html (events); sw.js and the manifest are
                  written by run.py, not kept by hand; hub.html is the real build product and index.html is a
                  copy of it; data file paths corrected (deals/landed.json, scripts/repin.py, events/data/...).
                  This file is now copied into the public site on every build.
  1.0 2026-12-13  First version, written in a cloud session from the built pages alone.
-->

# De Rock: build and publish

## Which repo am I in?

* **Private build project** (has `run.py`, `deals/`, `events/`, `site/`, `docs/`): this is the source. Change
  things here.
* **Public `mkatzsch/bermuda-hub`**: build output only. Read the rule below.

## The one rule

**bermuda-hub is build output. Do not hand edit it.** The build mirrors its `docs` folder into bermuda-hub and
**deletes any file that is not in `docs`**, so a hand edit or a hand added file is overwritten or removed by
the next build. That includes this skill file: its master copy lives in the build project at
`.claude/skills/de-rock/SKILL.md`.

A fix belongs in the build source. The source is in a private repo on Matt's laptop and is not visible from
a cloud session on bermuda-hub. If it is not in your session, say so, write the change as instructions or a
patch for the named source file below, and do not commit it to bermuda-hub.

## How a build runs

* A Windows scheduled task runs `run.bat` once a day at 6am (`run.py`). Matt can also run it by hand.
* `run.py` collects data, writes the pages into `site/`, then `publish_github()` copies `site/` into `docs/`
  and commits and pushes the private repo.
* Then `publish_site()` mirrors `docs/` into the laptop clone of bermuda-hub (`Documents\DeRockSite`),
  commits as `Site YYYY-MM-DD HH:MM` and pushes. GitHub Pages serves it at
  https://mkatzsch.github.io/bermuda-hub/.
* Safety: `publish_site()` stops without changing anything if `docs/` has no `index.html` or fewer than 500
  files, and it never touches `.git`.

## What is in bermuda-hub, and what makes it

All paths below on the left are in the published site; "source" paths are in the build project.

| Path | What it is | Made by |
|---|---|---|
| `index.html` | The Hub: one ~2.8 MB page, every tab, with the planner and deals pages inlined (`page-planner`, `page-deals`). A copy of the build project's `site/hub.html`. | `run.py` `front_door()` writes `site/hub.html` (template `FRONT`; version stamped as `BUILD`, from run.py's Version line); `publish_github()` copies it here |
| `hub.html` | The old address: a tiny page that forwards to `index.html`, keeping `?place=` and `#tab`. | `HUB_REDIRECT` in `run.py`, written by `publish_github()` |
| `planner.html` | Bermuda Month Planner (events calendar). | `events/tidewatch/render.py` fills `{{DATA}}` in `events/template/planner.html` |
| `deals.html` | Grocery Deals and the Overseas (landed cost) calculator. | `deals/build.py` with `deals/template.html`; copied to `site/` by `run.py` |
| `s/p-*.html`, `s/e-*.html` | Share pages: one per Explore place (`p-`) and per planner event (`e-`). Added and rewritten, never removed. | `run.py` `share_pages()` |
| `guide/*.jpg` | Field guide photos, one per species, named by iNaturalist number. | `run.py` `fieldguide_collect()` into `site/guide` |
| `guide_own/`, `places/` | Matt's own clips and photos (species, places). | Copied from `site/guide_own`, `site/places`; listed in `events/data/own_guide.json`, `own_photos.json` |
| `streets/*.json` | Street outlines per parish. | `run.py` from `events/data/streets.json` (fetched by `streets.py` every 90 days) |
| `sw.js` | Service worker: network first, saved copy offline, range requests (video) bypass it. | `SW_JS` string inside `run.py` (has its own version header) |
| `manifest.webmanifest`, icons | Home screen name "De Rock", colour `#170f3a`. | `run.py` `write_share_files()` |
| `.nojekyll` | Tells Pages to serve files as they are. | `run.py` `publish_github()` |
| `.claude/skills/de-rock/SKILL.md` | This file. | Copied from the build project by `run.py` `publish_github()` |

## Where the content comes from

Hand kept data in the build project (change these, not the built page):

* `events/data/island.json`: areas, open late and urgent care, school holidays
* `events/data/seasons.json`: occasions such as Christmas and whale season (`?season=xmas` previews)
* `events/data/hurricanes.json`, `dive.json`, `yoga.json`, `pickleball.json`, `clubsports.json`
* `events/data/streets.json`: the streets game and street cards
* `events/data/feedback.json`: feedback form target (writes to a private Google Sheet)
* `events/data/analytics.json`: the analytics site code
* `events/data/explore.json`: Explore cards and pins. Pins marked `approx: true` are checked by
  `scripts/repin.py`. Map pins are looked up, never guessed.
* `events/data/quiz.json`, `ferries.json`, `onthisday.json`, `manual_events.json`
* `deals/landed.json`: duty and shipping rates for the Overseas calculator. Has an `asof` date; check the
  rates every few months and update `asof` when you do.

Fetched by the build: weather, tide, radar, notices and transport news, grocery prices, events (full collect
on Mondays and Fridays), field guide, ships, science news. A build that changes only these is routine; do
not review it line by line.

## House style for source files

Every source file carries a header: what it is, `Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub`,
`Version`, `Last Updated`, a `Change Log` (newest first, saying what changed for the person using the site),
and `Dependencies`. When you change a file, bump its version and add a change log line. When two files must
agree, name both: `evKey` in `events/template/planner.html` and `share_key()` in `run.py` must build the same
key.

Plain English. No dashes as sentence punctuation. Copy shown to users is in De Rock's own words with the
source credited, never quoted from a copyright source.

## Before anything goes live

Check the built output, not just the source. From the site folder (`docs/` in the build project, or the
bermuda-hub root):

```bash
python3 -m http.server 8000   # then open http://localhost:8000/
```

Then, with Playwright or a browser preview, check `index.html`, `planner.html` and `deals.html` at a phone
size (390x844):

1. The page loads with no console errors.
2. Every tab in the Hub opens.
3. No broken images (`img.naturalWidth === 0`).
4. A share page under `s/` opens its item.
5. Reloading with the network off still shows the Hub (service worker; it only registers on github.io, so
   test this on the live site).

Report each as passed or failed, with the error. Do not call a page fine without this check.

## Committing

* bermuda-hub commits are site builds only (`Site YYYY-MM-DD HH:MM`). Never commit hand changes there.
* In the build project, never push, delete files or rewrite history without asking Matt.
* If a change was made in the source, name the source file and version, so the next build carries it.
