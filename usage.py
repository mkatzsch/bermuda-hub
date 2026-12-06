"""Usage report: reads De Rock's own visit counts from GoatCounter and writes a plain summary Matt can read.

Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub
Version: 1.1
Last Updated: 2026-12-06

Change Log
  1.1 2026-12-06  The first real run got "404" from GoatCounter and the log did not say why. Now each request
                  is logged with its answer (never the key), GoatCounter's own error text is kept, and the
                  read is tried three ways: by day, plain, and without dates. A day's count is taken from the
                  hourly numbers when the daily one is missing.
  1.0 2026-12-06  First release (Matt's ask: get the results sent to him instead of pasting the GoatCounter page
                  into a chat). Asks GoatCounter for the last 14 days, one row per page or tap, and writes
                  usage_report.txt: real opens per day (taps stripped out), this week against last week, which
                  On this day story led each day and how many people tapped it, the most used areas, what
                  moved up or down, installed opens, shares and countries. Fixed rules only, no AI. A copy
                  goes to OneDrive (BermudaHub-backup) so it can be opened on a phone. Each day's numbers are
                  also kept in usage_history.json so later reports can look back further than GoatCounter's
                  screen does. Both files stay off GitHub (see .gitignore): the website is public, the
                  numbers are not.

Depends on: Python 3.9 or later (standard library only), the internet, and two things kept by hand:
  1. events/data/analytics.json: "goatcounter" is the site code (derock).
  2. .env beside this script: one line, GOATCOUNTER_TOKEN=the key made in GoatCounter (your name in the top
     menu, then API). The key needs only "Read statistics". Matt types it in himself. It never goes to GitHub.
Writes: usage_report.txt and usage_history.json beside this script, and a copy of the report in OneDrive.
Run it with usage.bat, or let run.py call it once a day. With no key it writes a report that says so and stops.
GoatCounter allows four requests a second. This script makes at most eight requests, one a second.
"python usage.py --test FILE" builds the report from a saved answer without going online.
"""
import datetime as dt
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
ANALYTICS_JSON = os.path.join(ROOT, "events", "data", "analytics.json")
OTD_JSON = os.path.join(ROOT, "events", "data", "onthisday.json")
ENV = os.path.join(ROOT, ".env")
REPORT = os.path.join(ROOT, "usage_report.txt")
HISTORY = os.path.join(ROOT, "usage_history.json")
DAYS = 14          # asked for: this week and the week before
MAX_PAGES = 6      # 100 rows a page
PAUSE = 1.0        # seconds between requests

# What the tap groups mean, in the words the report uses. The app sends "group/id" (see hubCount in run.py).
AREAS = {"today": "Today", "planner": "What's on", "whatson": "What's on", "explore": "Explore", "deals": "Deals",
         "shop": "Deals", "weather": "Weather", "ocean": "Ocean", "transit": "Bus and ferry", "guide": "Field guide",
         "sports": "Sports", "list": "List"}


def read_env() -> dict:
    """The keys in .env, one NAME=value a line. Lines that start with # are notes."""
    out = {}
    if os.path.exists(ENV):
        with open(ENV, encoding="utf-8-sig") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def site_code() -> str:
    try:
        with open(ANALYTICS_JSON, encoding="utf-8") as f:
            return str((json.load(f) or {}).get("goatcounter") or "").strip().lower()
    except (OSError, ValueError):
        return ""


def ask(code: str, token: str, path: str, params: list) -> dict:
    url = "https://%s.goatcounter.com/api/v0/%s?%s" % (code, path, urllib.parse.urlencode(params))
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + token, "Content-Type": "application/json",
                                               "User-Agent": "derock-usage-report/1.1"})
    shown = "%s?%s" % (path, urllib.parse.urlencode(params))
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read().decode("utf-8")
            print("usage: asked %s, answer %d, %d characters" % (shown[:150], r.status, len(body)))
            return json.loads(body)
    except urllib.error.HTTPError as e:
        try:
            said = e.read().decode("utf-8", "replace")[:300].replace("\n", " ")
        except OSError:
            said = ""
        print("usage: asked %s, answer %d: %s" % (shown[:150], e.code, said))
        raise


def fetch(code: str, token: str, start: dt.date, end: dt.date) -> dict:
    """Every page and tap row for the days asked for, with its count for each day, and the countries."""
    span = [("start", start.strftime("%Y-%m-%dT00:00:00Z")), ("end", end.strftime("%Y-%m-%dT23:00:00Z"))]
    try:  # who the key belongs to: tells a bad address from a bad request in the log
        ask(code, token, "me", [])
        time.sleep(PAUSE)
    except (urllib.error.URLError, ValueError, OSError):
        pass
    ways = [span + [("limit", "100"), ("group", "day")], span + [("limit", "100")], [("limit", "100")]]
    rows, seen, extra = [], [], None
    for _ in range(MAX_PAGES):
        if extra is None:
            for w in ways:
                try:
                    doc = ask(code, token, "stats/hits", w)
                    extra = w
                    break
                except urllib.error.HTTPError as e:
                    last = e
                    time.sleep(PAUSE)
            if extra is None:
                raise last
        else:
            doc = ask(code, token, "stats/hits", extra + [("exclude_paths", str(i)) for i in seen])
        got = doc.get("hits") or []
        rows += got
        seen += [h.get("path_id") for h in got if h.get("path_id") is not None]
        if not doc.get("more") or not got:
            break
        time.sleep(PAUSE)
    places = []
    try:
        time.sleep(PAUSE)
        places = (ask(code, token, "stats/locations", span + [("limit", "10")]).get("stats")) or []
    except (urllib.error.URLError, ValueError, OSError):
        pass  # the countries are a nicety
    return {"hits": rows, "locations": places}


def by_day(doc: dict) -> dict:
    """{"2026-12-05": {"/hub": 20, "otd-lead/12-05 1795": 13, ...}, ...}"""
    days = {}
    for h in doc.get("hits") or []:
        name = str(h.get("path") or "")
        for s in h.get("stats") or []:
            n = int(s.get("daily") or sum(s.get("hourly") or []) or 0)
            if n:
                days.setdefault(str(s.get("day"))[:10], {})[name] = n
    return days


def total(days: dict, which: list, test) -> int:
    return sum(n for d in which for p, n in days.get(d, {}).items() if test(p))


def is_open(p: str) -> bool:
    return p.startswith("/")  # a real page view; every tap is "group/id" with no leading slash


def headline_for() -> dict:
    """{"12-05 1795": "Gone to pieces in a few hours", ...} so the report can name the stories."""
    try:
        with open(OTD_JSON, encoding="utf-8") as f:
            ev = json.load(f).get("events") or []
    except (OSError, ValueError):
        return {}
    return {"%s %s" % (e.get("d"), e.get("y")): (e.get("h") or str(e.get("t") or "")[:60]) for e in ev}


def pct(now: int, before: int) -> str:
    if not before:
        return "new this week" if now else "none either week"
    if before < 10:
        return "last week %d, too few to compare" % before
    ch = round(100 * (now - before) / before)
    return "level with last week" if ch == 0 else ("up %d%% on last week" % ch if ch > 0 else "down %d%% on last week" % -ch)


def report(days: dict, places: list, today: dt.date) -> str:
    this = [(today - dt.timedelta(days=i)).isoformat() for i in range(6, -1, -1)]
    last = [(today - dt.timedelta(days=i)).isoformat() for i in range(13, 6, -1)]
    L = ["De Rock usage report", "Written %s by usage.py. Numbers are from GoatCounter. Your own phone is counted unless you opened the site once with ?notrack=1." % today.strftime("%A %d %B %Y").replace(" 0", " "), ""]
    o_now, o_before = total(days, this, is_open), total(days, last, is_open)
    L.append("OPENS (people opening the app, taps not counted)")
    L.append("This week: %d (%s). Last week: %d." % (o_now, pct(o_now, o_before), o_before))
    for d in this:
        n = total(days, [d], is_open)
        L.append("  %s  %3d  %s" % (dt.date.fromisoformat(d).strftime("%a %d %b"), n, "#" * min(n, 60)))
    inst_now, inst_before = total(days, this, lambda p: p == "open/installed"), total(days, last, lambda p: p == "open/installed")
    L.append("Opened from a home screen icon: %d (%s)." % (inst_now, pct(inst_now, inst_before)))
    sh = total(days, this, lambda p: p.endswith("/share") or p.startswith("share/"))
    L.append("Share taps: %d." % sh)
    L.append("")
    L.append("ON THIS DAY (shown as the lead, then taps on Read the story)")
    heads = headline_for()
    any_lead = False
    for d in this:
        leads = {p[len("otd-lead/"):]: n for p, n in days.get(d, {}).items() if p.startswith("otd-lead/")}
        taps = {p[len("otd-story/"):]: n for p, n in days.get(d, {}).items() if p.startswith("otd-story/")}
        for key, n in sorted(leads.items(), key=lambda x: -x[1]):
            any_lead = True
            t = taps.get(key, 0)
            L.append("  %s  shown %d, tapped %d  %s" % (dt.date.fromisoformat(d).strftime("%a %d %b"), n, t, heads.get(key, key)))
    if not any_lead:
        L.append("  No lead was counted this week.")
    shown = total(days, this, lambda p: p.startswith("otd-lead/"))
    tapped = total(days, this, lambda p: p.startswith("otd-story/"))
    more = total(days, this, lambda p: p.startswith("otd-more/"))
    tl = total(days, this, lambda p: p.startswith("otd-timeline/"))
    if shown:
        L.append("Week: shown %d, tapped %d (%d in every 100). More from this day opened %d times, the timeline %d." % (shown, tapped, round(100 * tapped / shown), more, tl))
        L.append("A story can only be tapped when it opens a card. A lead with no card will always show 0.")
    L.append("")
    L.append("MOST USED AREAS (page opens inside the app)")
    def area_counts(which):
        out = {}
        for d in which:
            for p, n in days.get(d, {}).items():
                if p.startswith("page/"):
                    a = AREAS.get(p[5:], p[5:])
                    out[a] = out.get(a, 0) + n
        return out
    a_now, a_before = area_counts(this), area_counts(last)
    for a, n in sorted(a_now.items(), key=lambda x: -x[1])[:8]:
        L.append("  %3d  %-14s %s" % (n, a, pct(n, a_before.get(a, 0))))
    if not a_now:
        L.append("  Nothing counted this week.")
    quiet = [a for a in a_before if a not in a_now]
    if quiet:
        L.append("Used last week, not at all this week: %s." % ", ".join(sorted(quiet)))
    L.append("")
    L.append("WHAT PEOPLE TAPPED MOST (top ten taps of any kind)")
    taps = {}
    for d in this:
        for p, n in days.get(d, {}).items():
            if not is_open(p) and not p.startswith(("open/", "land/", "otd-lead/")):
                taps[p] = taps.get(p, 0) + n
    for p, n in sorted(taps.items(), key=lambda x: -x[1])[:10]:
        L.append("  %3d  %s" % (n, p))
    if places:
        L.append("")
        L.append("WHERE (last 14 days)")
        for s in places[:6]:
            L.append("  %3d  %s" % (int(s.get("count") or 0), s.get("name") or s.get("id") or "unknown"))
    L.append("")
    if o_now + o_before < 200:
        L.append("CAUTION: with this few opens, three or four people's habits move every number. Look at the direction over several weeks, not at one week.")
    return "\n".join(L) + "\n"


def keep_history(days: dict) -> None:
    hist = {}
    if os.path.exists(HISTORY):
        try:
            with open(HISTORY, encoding="utf-8") as f:
                hist = json.load(f)
        except (OSError, ValueError):
            hist = {}
    saved = hist.setdefault("days", {})
    saved.update(days)  # a day read again replaces its older count
    hist["_note"] = "Written by usage.py. One entry per day: every page and tap with its count. Stays off GitHub."
    with open(HISTORY, "w", encoding="utf-8") as f:
        json.dump(hist, f, indent=1, sort_keys=True)


def write(text: str) -> None:
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write(text)
    base = os.environ.get("OneDrive") or os.environ.get("OneDriveCommercial") or os.environ.get("OneDriveConsumer")
    if base and os.path.isdir(base):
        dest = os.path.join(base, "BermudaHub-backup")
        os.makedirs(dest, exist_ok=True)
        shutil.copy2(REPORT, os.path.join(dest, "De Rock usage report.txt"))
        if os.path.exists(HISTORY):
            shutil.copy2(HISTORY, os.path.join(dest, "usage_history.json"))
        print("usage: report copied to %s" % dest)
    else:
        print("usage: no OneDrive folder found, the report is only in %s" % REPORT)


def main(argv: list) -> int:
    today = dt.datetime.now(dt.timezone.utc).date()
    if "--test" in argv:
        with open(argv[argv.index("--test") + 1], encoding="utf-8") as f:
            doc = json.load(f)
        text = report(by_day(doc), doc.get("locations") or [], today)
        print(text)
        return 0
    code, token = site_code(), read_env().get("GOATCOUNTER_TOKEN", "")
    if not code or not token:
        write("De Rock usage report\n\nNot set up yet. %s\nSteps are at the top of usage.py and in HANDOVER.md.\n" % (
            "There is no site code in events/data/analytics.json." if not code else "There is no GOATCOUNTER_TOKEN line in the .env file."))
        print("usage: not set up (%s missing)" % ("site code" if not code else "token"))
        return 0
    try:
        doc = fetch(code, token, today - dt.timedelta(days=DAYS - 1), today)
    except urllib.error.HTTPError as e:
        why = {401: "GoatCounter did not accept the key (401). Check the GOATCOUNTER_TOKEN line in .env.",
               403: "The key is not allowed to read statistics (403). Make a new one with Read statistics ticked."}.get(e.code, "GoatCounter answered %d." % e.code)
        print("usage: " + why)  # the last good report is kept
        return 0
    except (urllib.error.URLError, OSError, ValueError) as e:
        print("usage: could not reach GoatCounter (%s), the last report is kept" % str(e)[:80])
        return 0
    days = by_day(doc)
    keep_history(days)
    write(report(days, doc.get("locations") or [], today))
    print("usage: report written, %d days with visits" % len(days))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
