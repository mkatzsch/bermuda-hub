"""Gazette miner: reads old Royal Gazettes printed on a given calendar day, for a person to check.

Part of De Rock (Bermuda Hub) | github.com/mkatzsch/bermuda-hub
Version: 1.0
Last Updated: 2026-12-04

Change Log
  1.0 2026-12-04  First release. Reads the Bermuda National Library digital collection (Royal Gazette 1784 to
                  1983, two collections on bnl.contentdm.oclc.org). For each calendar day asked for it finds
                  every issue printed on that day in any year, reads the scanned text of the first pages, and
                  keeps short passages around news words (wreck, hurricane, fire, opened and so on), those
                  that name a Bermuda place first. Nothing
                  here reaches De Rock by itself: each passage is checked against the page image and retold
                  in the app's own words before it goes into onthisday.json.

Depends on: Python 3.9 or later (standard library only) and the internet (bnl.contentdm.oclc.org). Run it with
gazette_mine.bat. Reads events/data/onthisday.json to mark dates the app already has. Writes
events/data/gazette_candidates.json (kept off GitHub: the library marks the papers "Copyright", so the scanned
text stays on the laptop and in the OneDrive copy). Keeps a list of every issue in
events/.cache/gazette_index.json and each page read in events/.cache/gazette/, so a second run is quick.

How to use:
  gazette_mine.bat                 today and the six days after it
  gazette_mine.bat 12-25           one day (month then day)
  gazette_mine.bat 12-25 3         that day and the two after it
Options for the Python line: --from-year 1784 --to-year 1929 --max-pages 4 --reindex

Things to know when checking a passage:
  The date is the day the paper was printed. The event itself usually happened a day to a week earlier, and
  overseas news can be months old. Only add an On this day entry when the page gives the day of the event.
  The scanned text is rough (it was read by machine from microfilm). Open the link and read the page image.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "events", "data")
CACHE = os.path.join(ROOT, "events", ".cache")
PAGES = os.path.join(CACHE, "gazette")
INDEX = os.path.join(CACHE, "gazette_index.json")
OUT = os.path.join(DATA, "gazette_candidates.json")
HAVE = os.path.join(DATA, "onthisday.json")
BASE = os.environ.get("GAZETTE_BASE", "https://bnl.contentdm.oclc.org")  # GAZETTE_BASE is for the test only
UA = "DeRock/1.0 (+https://github.com/mkatzsch/bermuda-hub)"
PAUSE = float(os.environ.get("GAZETTE_PAUSE", "0.4"))  # seconds between requests, to be polite to the library

# The two Royal Gazette collections. Their years overlap (1928 to 1965), so a day can have an issue in each.
COLLECTIONS = [("BermudaNP02", "Royal Gazette 1784 to 1964"), ("BermudaNP17", "Royal Gazette 1965 onwards")]

# News words to look for, by subject. A passage that touches more subjects is ranked higher.
WORDS = {
    "wreck": r"wreck\w*|stranded|foundered|aground|went ashore|driven ashore|total loss|derelict",
    "storm": r"hurricane|tempest|heavy gale|severe gale|waterspout|tornado|earthquake",
    "fire": r"destroyed by fire|conflagration|burnt down|burned down|fire broke out|alarm of fire",
    "death": r"drowned|funeral of|melancholy accident|fatal accident|inquest|murder\w*",
    "first": r"was opened|formally opened|opening of the|foundation stone|corner stone|consecrat\w+|"
             r"inaugurat\w+|was launched|launch of|first time|unveil\w+",
    "sport": r"regatta|cricket match|cup match|yacht race|dinghy race|horse race|boat race|football match",
    "state": r"his excellency arrived|new governor|sworn in|proclamation|general election|house of assembly "
             r"was|prorogued|dissolved|royal visit|prince of wales|princess louise",
    "forces": r"regiment arrived|regiment embarked|garrison|floating dock|dockyard|prisoners of war|"
              r"blockade runner|privateer|prize court|convict\w*",
    "health": r"yellow fever|epidemic|quarantine|small ?pox|cholera|influenza",
    "freedom": r"emancipat\w+|apprentice\w*|slave\w*|friendly society|franchise|suffrage|segregat\w+",
    "works": r"lighthouse|causeway|railway|telegraph cable|telephone|electric light|motor car\w*|"
             r"flying boat|aeroplane|airship|air mail|airport|wireless|swing bridge|ferry service",
    "nature": r"whale\w*|turtle\w*|lily fields|onion crop|cedar blight|comet|eclipse|meteor",
}
RX = {k: re.compile(r"\b(?:%s)\b" % v) for k, v in WORDS.items()}
# Words that mark a passage as being about Bermuda. A test read of the 5 December issues on 4 December 2026 showed
# most passages were overseas news or adverts, so passages that name a place here are listed first.
LOCAL = re.compile(r"\b(?:bermuda\w*|these islands|hamilton|st\.? george'?s?|st\.? david'?s?|somerset|ireland island|"
                   r"dockyard|paget|warwick|pembroke|devonshire|smith'?s parish|southampton|sandys|flatts|"
                   r"harrington sound|castle harbour|north rock|mangrove bay|ely'?s harbour|spanish point|"
                   r"prospect|tucker'?s town|bailey'?s bay|murray'?s anchorage|five fathom hole)\b")
WINDOW = 230      # characters kept either side of a news word
PER_ISSUE = 8     # passages kept per issue, best first


def get(path: str):
    """One JSON answer from the library site. Tries three times, waiting longer each time."""
    err = None
    for wait in (0, 3, 10):
        if wait:
            time.sleep(wait)
        try:
            req = urllib.request.Request(BASE + path, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                body = json.load(r)
            time.sleep(PAUSE)
            return body
        except (urllib.error.URLError, TimeoutError, ValueError, OSError) as e:
            err = e
    raise RuntimeError("could not read %s (%s)" % (path, str(err)[:80]))


def field(item: dict, name: str) -> str:
    for f in item.get("metadataFields", []):
        if f.get("field") == name:
            return f.get("value") or ""
    return ""


def build_index() -> dict:
    """{"YYYY-MM-DD": [[collection, item id], ...]} for every issue the library has scanned.

    Asked for one month at a time (the Month field of the collection) so no single list runs too long."""
    index, said = {}, []
    for coll, label in COLLECTIONS:
        count = 0
        for month in range(1, 13):
            page = 1
            while True:
                doc = get("/digital/api/search/collection/%s/searchterm/%02d/field/month/mode/exact/conn/and"
                          "/order/date/ad/asc/page/%d/maxRecords/1000" % (coll, month, page))
                items = doc.get("items") or []
                for it in items:
                    d = field(it, "date")
                    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) and [coll, str(it.get("itemId"))] not in index.get(d, []):
                        index.setdefault(d, []).append([coll, str(it.get("itemId"))])
                        count += 1
                if len(items) < 1000 or page * 1000 >= int(doc.get("totalResults") or 0):
                    break
                page += 1
            print("  index: %s, month %02d done (%d issues so far)" % (label, month, count), flush=True)
        said.append("%s: %d issues" % (label, count))
    os.makedirs(CACHE, exist_ok=True)
    with open(INDEX, "w", encoding="utf-8") as f:
        json.dump({"read": dt.datetime.now().isoformat(timespec="seconds"), "collections": said, "issues": index}, f)
    print("index written: " + "; ".join(said))
    return index


def load_index(fresh: bool) -> dict:
    if not fresh and os.path.exists(INDEX):
        with open(INDEX, encoding="utf-8") as f:
            return json.load(f).get("issues", {})
    print("Listing every issue in the library collection (first run only, about a minute).", flush=True)
    return build_index()


def page_list(node) -> list:
    """[(page title, page id)] from a compound object answer, whatever its shape (one page, many, or nested)."""
    out = []
    if isinstance(node, list):
        for n in node:
            out += page_list(n)
    elif isinstance(node, dict):
        if "pageptr" in node:
            out.append((str(node.get("pagetitle") or ""), str(node["pageptr"])))
        for key in ("page", "node"):
            if key in node:
                out += page_list(node[key])
    return out


def page_text(coll: str, ptr: str) -> str:
    """The scanned text of one page, from the cache when it has been read before."""
    path = os.path.join(PAGES, "%s_%s.txt" % (coll, ptr))
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return f.read()
    info = get("/digital/bl/dmwebservices/index.php?q=dmGetItemInfo/%s/%s/json" % (coll, ptr))
    text = info.get("fullte")
    text = text if isinstance(text, str) else ""  # an empty field comes back as {} rather than ""
    os.makedirs(PAGES, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return text


def passages(text: str) -> list:
    """[(score, subjects, passage)] around the news words in one page of scanned text, best first.

    The score is 10 for each different Bermuda place named (3 at most) plus 1 for each subject touched."""
    text = re.sub(r"\s+", " ", text)
    low = text.lower()
    spans = []
    for subject, rx in RX.items():
        for m in rx.finditer(low):
            spans.append((max(0, m.start() - WINDOW), min(len(text), m.end() + WINDOW), subject))
    spans.sort()
    merged = []
    for a, b, subject in spans:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
            merged[-1][2].add(subject)
        else:
            merged.append([a, b, {subject}])
    out = []
    for a, b, subjects in merged:
        bit = text[a:b].strip()
        letters = sum(c.isalpha() or c == " " for c in bit)
        if len(bit) < 80 or letters < 0.8 * len(bit):  # mostly symbols: the scan could not read this part
            continue
        local = min(3, len(set(m.group(0) for m in LOCAL.finditer(bit.lower()))))
        out.append((10 * local + len(subjects), sorted(subjects), bit[:900]))
    out.sort(key=lambda r: (-r[0], -len(r[2])))
    return out


def mine_day(mmdd: str, index: dict, have: set, y0: int, y1: int, max_pages: int) -> tuple:
    """(rows, notes) for one calendar day: the best passages from every issue printed on that day."""
    rows, notes = [], []
    dates = sorted(d for d in index if d[5:] == mmdd and y0 <= int(d[:4]) <= y1)
    for n, d in enumerate(dates, 1):
        for coll, item in index[d]:
            try:
                pages = page_list(get("/digital/bl/dmwebservices/index.php?q=dmGetCompoundObjectInfo/%s/%s/json"
                                      % (coll, item))) or [("Page 1", item)]
                found = []
                for title, ptr in pages[:max_pages]:
                    for score, subjects, bit in passages(page_text(coll, ptr)):
                        found.append((score, subjects, bit, title, ptr))
                found.sort(key=lambda r: (-r[0], -len(r[2])))
                for score, subjects, bit, title, ptr in found[:PER_ISSUE]:
                    rows.append({"d": mmdd, "y": int(d[:4]), "printed": d, "page": title, "about": subjects,
                                 "local": score >= 10, "text": bit, "link": "%s/digital/collection/%s/id/%s" % (BASE, coll, ptr),
                                 "have": (mmdd, int(d[:4])) in have})
                notes.append("%s: %d pages read of %d, %d passages" % (d, min(len(pages), max_pages), len(pages),
                                                                      min(len(found), PER_ISSUE)))
            except Exception as e:  # one bad issue must not stop the run
                notes.append("%s: failed (%s)" % (d, str(e)[:80]))
        print("  %s: %d of %d issues read" % (mmdd, n, len(dates)), end="\r", flush=True)
    print("  %s: %d issues, %d passages kept%s" % (mmdd, len(dates), len(rows), " " * 20), flush=True)
    return rows, notes


def main() -> None:
    ap = argparse.ArgumentParser(description="Lists passages from old Royal Gazettes printed on a calendar day.")
    ap.add_argument("day", nargs="?", help="month and day, like 12-25. Left out: today.")
    ap.add_argument("days", nargs="?", type=int, default=None, help="how many days in a row. Left out: 7, or 1 when a day is given.")
    ap.add_argument("--from-year", type=int, default=1784)
    ap.add_argument("--to-year", type=int, default=1983)
    ap.add_argument("--max-pages", type=int, default=4, help="pages read from each issue, from the front")
    ap.add_argument("--reindex", action="store_true", help="list the library's issues again")
    a = ap.parse_args()
    if a.day:
        try:
            start = dt.datetime.strptime("2000-" + a.day, "%Y-%m-%d").date()  # 2000 is a leap year
        except ValueError:
            sys.exit("The day must be month then day, like 12-25.")
    else:
        today = dt.date.today()
        start = dt.date(2000, today.month, today.day)
    count = a.days if a.days else (1 if a.day else 7)
    wanted = [(start + dt.timedelta(days=i)).strftime("%m-%d") for i in range(count)]

    have = set()
    if os.path.exists(HAVE):
        with open(HAVE, encoding="utf-8") as f:
            have = {(e["d"], e["y"]) for e in json.load(f).get("events", [])}
    index = load_index(a.reindex)

    doc = {"days": {}}
    if os.path.exists(OUT):  # keep the days mined on earlier runs
        try:
            with open(OUT, encoding="utf-8") as f:
                doc = json.load(f)
        except ValueError:
            pass
    doc.setdefault("days", {})
    for mmdd in wanted:
        rows, notes = mine_day(mmdd, index, have, a.from_year, a.to_year, a.max_pages)
        doc["days"][mmdd] = {"read": dt.datetime.now().isoformat(timespec="seconds"),
                             "years": [a.from_year, a.to_year], "issues": notes, "candidates": rows}
    doc["how"] = ("Passages from old Royal Gazettes in the Bermuda National Library digital collection, found by "
                  "gazette_mine.py. The year is the year the paper was printed, not always the year or day of the "
                  "event. Check each one against the page image (the link) and retell it in the app's own words "
                  "before adding it to onthisday.json. Do not copy the paper's wording for issues after 1928.")
    os.makedirs(DATA, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    total = sum(len(doc["days"][d]["candidates"]) for d in wanted)
    print("%d passages for %s written to %s" % (total, ", ".join(wanted), OUT))


if __name__ == "__main__":
    main()
