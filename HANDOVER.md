# De Rock (formerly Bermuda Hub) handover, Tuesday 24 November 2026 (updated since: the section dated Friday 4 December, evening, is the newest)

Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub

## Friday 4 December 2026, evening: finds added, second Gazette read, two cards

THIS IS THE NEWEST SECTION. Read it first. The later afternoon section follows it.

SUNDAY 6 December, 11am, WOW BUILD STARTED (newest note, the midday note follows):
- run.py 2.26: "Right now in Bermuda", a living picture at the top of the Today tab (div tlive, classes lv*).
  Sea at the real tide height, sun or moon in place, ferry crossing while the Blue Route runs, three buttons
  (daylight, next ferry, research ship). Redraws each minute. Test built and checked by day, dusk and night.
  Matt saw a mock up first (a Design canvas, "De Rock: a living front page") and said go.
- Matt added three plugins for design help: UI Design Review, audit-suite, Design. Use them to review screens.
- Looked at award winners (Awwwards, Webby, Visit Jersey, Aruba, Madeira Ocean Trails). The pattern: a map that
  is the star, and pictures that carry the story. NEXT IDEAS, not started: pictures on the top stories (need a
  source with clear rights), an illustrated moving map as Explore's front door, "you are standing on
  history" as a headline, 3D wrecks. Offered to study four sites closely and bring back ideas.
- Not yet seen on a real phone. Ask Matt how it feels on his.
- run.py 2.27, after a design review of the Today tab (UI Design Review plugin): the history card now sits
  straight under the living picture (it was about 1,800 px down, the likely reason for "shown 15, tapped 0").
  otd-lead is now counted only when the card is really on screen, so "shown" will read lower from 6 Dec on.
  STILL OPEN from the review, Matt to decide: the nine tiles repeat the bottom tabs and use emoji as icons;
  "On today" lists the first five by clock time, so brunches lead; the header gives prime space to "updated",
  Share and Report; today's lead story has no card to open, so there is nothing to tap but the timeline.
- run.py 2.28, POP BUILD PART 1 (Matt: "I want all of this, let's do a major build"). Done: press and slide
  motion, drawn icons on the nine tiles (TI in the page script), the island of lights at the top of Explore
  (function isle, drawn from the pins), the living picture's headline picks the most pressing thing (last
  ferry, sunset, sunrise, else tide), the history card shows a photo when its place has one, light buzz on
  quiz answers and visits (Android only). Test built and tapped through at phone size.
  POP BUILD PART 2, NOT STARTED, in this order: (1) pictures for the top stories, hand picked from Wikimedia
  Commons with credits, because the automatic collector is strict by design and found only 37; (2) a stamp
  book (places visited by group, quiz streak, mosaics, a small celebration); (3) the whole app changing with
  the island (dusk, rain, storm warning, Cup Match colours); (4) the Today tiles cut to the ones the tabs do
  not cover and "On today" led by the best, not the earliest; (5) sound, off by default.
- PICTURES: explore_photos.json holds only 37 photos, and only 2 of the 63 top stories that open a card have
  one. Filling that in is the next big gain. photos.bat is the collector (Wikimedia Commons, with credits).

SUNDAY 6 December, midday (the later morning note follows):
- BIOGRAPHY CARDS TAKEN DOWN at Matt's word ("the yes was to take the bios down"). The eleven People cards made
  from bermudabiographies.bm are out of explore.json (now 356 cards): Cameron, Perot, Watson, Hodgson, Packwood,
  Hubert Smith, Hayward, Lang, Hunt, Burgess, Wade. Their text is kept on the laptop only, in
  events/data/removed_people_cards.json (in .gitignore), in case permission ever comes. No email to Meredith
  Ebbin was sent and Matt did not ask for one: ignore the earlier draft.
- Five On this day entries lost their card link (Watson twice, Wade twice, Cameron). The entries stay.
- run.py 2.24: RETIRED_PLACES removes those cards' share pages from site/s and docs/s on the next build.
- Four other cards only LINK to that site among other sources (sci-mowbray, story-slavery, people-morrell,
  landmark-city-hall). Left as they are. Matt has been told.
- GROUPING EXPLORE IS LIVE in run.py 2.25 (Matt saw the picture and said yes). Five groups: History and
  stories, Sea and shore, Nature and science, Art and culture, Eat drink and do, plus Everything. The groups
  are EXPLORE_GROUPS in the page script; group taps count as xgroup.
- NEXT BUILD, Matt's word: "make the wow factor of the app". Offered: a living front page (right now in
  Bermuda: tide, sun, ship in port, next ferry, animated) with pictures first. Show him a mock up before
  building. Stays Python for the data, page code for the look.
- Biographies may come BACK built from several independent sources in the app's own words (Matt asked). Not
  started: waiting on his go. Likely Watson, Cameron, Wade, Perot only.

SUNDAY 6 December, later morning (the morning note follows):
- The usage report WORKS against the real GoatCounter (usage.py 1.1, after a 404 on the first try). First real
  report: 43 opens in four days, On this day shown 15 times and tapped 0.
- Scheduled task "De Rock morning stats" runs daily at 6:27am Bermuda (after the 6am build, while the laptop is
  awake). It reads usage_report.txt and sends Matt 60 words or fewer. Read only. If it cannot read the file,
  the Documents folder needs attaching in the task's settings.
- Women's vote entry (6 Dec 1944) dropped to r 3 at Matt's word. Still unconfirmed.
- The library site's robot check came BACK on 6 Dec after a handful of single lookups: the page lookups
  returned a web page in place of data. Stopped at once. Leave that site alone for at least a week.
- Matt's answers to the open queue: Bermuda Biographies "yes" meant TAKE THE CARDS DOWN (first misread as
  ask Meredith Ebbin; see the midday note); CahowCam "check" (done: it is run by Nonsuch Expeditions / LookBermuda and streams
  through YouTube; Cornell stopped carrying it in Oct 2024; permission not yet asked); grouping Explore's
  kinds was explained again and is still undecided; the castaway building game is "not now".
- 3D wrecks: the Bermuda 100 Challenge (UC San Diego with LookBermuda). Site and terms not read yet. LookBermuda
  is behind both this and the CahowCam, so one ask could cover both.

SUNDAY 6 December, morning (newest note):
- USAGE REPORT built (Matt: "how can I automate getting results to me"). New files usage.py 1.0 and usage.bat;
  run.py is 2.23 and calls usage.py once a day on a collecting run (or with --usage). It reads 14 days from
  GoatCounter's API and writes usage_report.txt in plain words (opens per day, On this day shown against
  tapped, most used areas, countries), with a copy in OneDrive\BermudaHub-backup as "De Rock usage report.txt".
  The report and usage_history.json are in .gitignore: the site is public, the numbers are not.
- It does NOTHING until Matt adds the key. He was given these steps: in GoatCounter tap his name (top right),
  then API, make a key with only "Read statistics" ticked, copy it, open .env in the BermudaHub folder with
  Notepad, add one line GOATCOUNTER_TOKEN=the key, save, then double-click usage.bat. Claude must not type
  the key for him.
- Tested with made up numbers and in a cloud test build ("hub done"). NOT tested against the real GoatCounter:
  the first real run is the test. If the report looks wrong, read usage_output.log first. The countries
  section in particular was written from the API's documentation and may need a fix.
- First real numbers (Matt pasted the GoatCounter page): about 43 opens in the first four days, 80% Bermuda,
  96% iPhone, 7 opens from a home screen icon. The Nancy wreck led On this day 13 times on 5 Dec and was
  tapped fewer than 5 times. Too early to judge. Look again around 18 Dec.
- derock.com is NOT Matt's: his screenshot shows another owner's parked page at OVHcloud ("Site en
  construction"). The app still lives at mkatzsch.github.io/bermuda-hub.

LATE NIGHT, 4 December (Matt asked for "a big build tonight"; this is the last work of the day):
- TEST BUILD DONE in the cloud with the laptop's files (run.py --events --build, deals page copied in): the
  log ended "hub done", hub.html was written, and it opened at phone size with no errors of its own. The new
  entries, the Ramona card and the Paget ghost card are in the built page. Not seen on a real phone.
- On this day is now 311 (35 fives, 90 fours, 54 threes, 55 twos, 77 ones). Three held finds were confirmed by
  single lookups and added: the B-47 over Ferry Reach (1955), Teddy Tucker's gold bar (1965, a 5), the QE2's
  first call (1971). Notes are in onthisday_drafts.json under held_confirmed_4dec and still_held_4dec.
- Daily quiz: 21 new questions and 6 kids questions from today's finds (quiz.json now 81 and 31).
- LIBRARY SITE, what its own files say (read once the robot check had cleared): there is no terms of use
  page. The About page only describes the collection. robots.txt says Crawl-Delay: 1 and disallows the
  search pages (/digital/search/ and each collection's /search/). The two big reads on 4 Dec broke both:
  they ran about five requests a second and listed issues through the search service. From now on: one
  request at a time, at least two seconds apart, issue pages only (the issue lists are already saved in the
  browser's storage, so no search is needed), and small batches.
- BERMUDA BIOGRAPHIES TERMS ARE STRICTER THAN THIS FILE SAID. The site's About page says the site should be
  acknowledged as the source where appropriate and that all other uses are strictly prohibited without its
  prior permission. The eleven People cards made on 4 Dec retell facts in the app's own words with credit.
  No more cards from that site until Matt decides whether to ask Meredith Ebbin. He has been told.

MATT'S PACING RULE (4 December, 9pm): "not rush things, spread it out, we have time." For every source:
- Read the site's terms of use BEFORE any reading by script, and tell Matt what they say.
- No bulk reads in one sitting. Small batches, one request at a time with a pause, spread over days.
- If a site shows a robot check, stop. Never work around it.
- Library terms: looked for on 4 Dec and NOT found. A web search turned up no terms page for the digital
  collection, and the site's own pages were behind the robot check. Each issue is marked "Copyright". Until the
  terms are read, single lookups to check a fact only. Matt does not want to email the library for now.

Where things stand:
- All saved on the laptop, live with the next build (6am or build_now.bat). NOT test built this session, and
  nothing seen on a phone. The data files were checked only for valid JSON, ids and order.
- On this day had 308 entries at this point (311 by the end of the night, see the late night note above). Every 4 and 5 has a headline.
- Explore has 367 cards (30 wrecks, 7 hauntings).

What was added:
- The 21 finds from the first Gazette read. Matt saw the list and said "love it add it in".
- Twelve more from a SECOND read of the year (firsts, famous visitors, oddities). Matt asked for "a major
  build", so these went in WITHOUT a list first. He was told which ones in chat but has not gone through
  them. If he cuts any, set r to 1 or 2 rather than deleting. They are in onthisday_drafts.json under
  gazette_year2_drafts, with gazette_year2_held for the ones needing a check (Woodrow Wilson's 1912 visit,
  the QE2's first call in 1971, Eugene O'Neill 1926, the Edison films shot in Bermuda).
- Wreck card "ramona" (1967, five lost off North Rock, rough pin) and hauntings card "haunt-paget-ghost"
  (the bell in Paget churchyard, 1907, pin approximate: run repin.bat). The matching On this day entries
  carry those ids.
- Somerset cemetery card: two lines in War graves (four Bermuda Militia Artillery men killed putting up
  the Daniel's Head wireless tower in 1915, five Jamaican soldiers dead of pneumonia in 1916).

Still to check (said to Matt):
- Women's first vote, 6 Dec 1944: only the paper printed before the vote was read.
- The first steamer (31 Dec 1833): the day rests on reading "Tuesday week", and the scan garbles her name.
- Everything from both reads is machine read text. Nobody has opened a page image.

The Gazette, for whoever goes back:
- Both reads are kept in the Claude browser pane's own storage on the laptop (IndexedDB "gz" and "gz2" on
  bnl.contentdm.oclc.org). They hold short kept passages, not whole pages, and stay off GitHub.
- The second read found about one keeper a month. More word lists will not pay. What would: reading pages
  five onward (only the first four were read), and the other papers (Recorder, Bermuda Times).
- Python or tokens (Matt asked): the reading is a script and costs no tokens. Tokens go on judging the
  short list and writing. Keep it that way.

War graves (source 4), updated later the same evening: First World War names for Somerset, St George's and
Prospect are now read (from astreetnearyou.org, which republishes the Commission's records). Two stories were
checked in the Gazette and added: Private Linford (3 June 1918, drowned trying to save a boy, a 4) and the
Daniel's Head accident (17 Feb 1915, a 3). On this day is now 308. The three cemetery cards have new War graves
lines, and a wrong line (all four Daniel's Head men at Somerset) was corrected. Leads are in onthisday_drafts.json
under war_graves_leads. The Royal Naval Cemetery and the Second World War graves are still unread.
The library site began showing a "Just a moment" robot check on its pages after two full reads in one day.
Do not run another bulk read soon, and never try to get past that check: ask Matt to open the page himself.
What was written before this update: started only. The facts above came from one Royal Gazette article. The casualty
lists (about 140 names) are still unread. Leads: Daisy Vallis, the only Bermudian servicewoman to die in war
service (St John's, Pembroke, 1946), and Private Edward Simons, 17, the youngest (St Mary's, Warwick).

Next, in the order offered to Matt: war graves casualty lists, Bermuda Biographies (pick by the bar), sports
archives. Reef Pilot (the game idea) is not in the queue until he says so.

## Friday 4 December 2026, later afternoon: the whole year of Gazettes read

Earlier than the evening section above. The afternoon's section follows it.

- Matt said "do the whole year". Done the same day: every Royal Gazette printed from 1 January to 4 December
  (1784 to 1983, about 26,000 issues, first four pages each) was read in the browser pane on the laptop.
  With 5 to 31 December from the earlier session, the full calendar year has now had one pass.
- NOTHING from this pass is in onthisday.json yet. Matt's rule is report before adding. The finds are in
  events/data/onthisday_drafts.json: gazette_year_drafts (21 entries, two 5s and nineteen 4s, each with a
  headline, page links and how the day was worked out) and gazette_year_held (three likely 4s or 5s that
  need one more check, some 3s, and three undated cool facts). gazette_year_what explains the method.
- Matt was shown the list in chat. Add only the ones he says yes to. When adding: copy d, y, t, r, h and id
  into onthisday.json, and update the "how" text and the counts in this file.
- Ids used: madiana, sci-whales, people-morrell, sight-point-pleasant. Check each fits before adding. Old
  Devonshire Church, the Ramona and the Reina del Pacifico have no card yet: wreck cards are worth making.
- How it was done (faster than the week at a time method): a script run in the library page lists a month
  with the Month field, reads four pages of each issue seven at a time, and keeps its results in the
  page's own storage (IndexedDB "gz" on bnl.contentdm.oclc.org in the Claude browser pane). About 250
  issues a minute. A second pass ranks the kept passages. The scanned text never leaves the laptop browser.
- Limits, said plainly: only the first four pages of each issue, only about 60 ranked passages a month were
  read by Claude out of roughly 300, and all of it is machine read text. A second pass with different news
  words (firsts, famous visitors, sport) would find more. The laptop went offline once mid run and
  November was read again afterwards.
- Also done this session: the 36 fours without a headline got one (all 88 fives and fours have one now).
- Matt asked if there is enough for a video game. Answer given: yes, "Reef Pilot" (steer a ship through the
  real reefs past the real wrecks, daily run). Not built, not in the queue until he says so.

## Friday 4 December 2026, afternoon: source mining, ratings, and what is next

THIS IS THE NEWEST SECTION. Read it first. The morning's section follows it.

Where things stand:
- Everything below is saved on the laptop in C:\Users\Matt\Documents\BermudaHub and goes live with the
  next build (6am, or build_now.bat). GitHub does NOT have it until that build pushes. A new cloud session
  that clones GitHub before then will see the old files: stage the laptop files instead.
- run.py is 2.22. On this day has 273 entries. Explore has 365 cards (26 people, 29 wrecks).
- Test built in the cloud with the laptop's files: the log ended "hub done". Checked in a phone sized
  browser. Nothing from today has been seen on a real phone.

MATT'S BAR (4 December). Apply it to every source, not only On this day:
- "I only want cool facts, interesting stories." "It's all about clicks and keeping people's interest."
- Nobody cares about vestry votes, routine meetings, minor fires or procedural news.
- Wrecks, rescues, explosions, big fires, famous names and firsts people can picture are what he wants.
- Bring him fewer, better finds. Only show him the 4s and 5s.

The rating (run.py 2.22, Matt's scale):
- Every entry in events/data/onthisday.json has "r", 1 to 5, 5 the best. A 5 ticks every box: you would
  tell a friend, you can picture it, it could only be Bermuda, it opens a card ("id"), it has a headline
  ("h", eight words or fewer).
- The Today card leads with the best of the day, headline first, and folds the rest under "More from this
  day". On a tie the entry that opens a card leads. With nothing on the day it shows the best within a week.
- Nothing is deleted. A dull entry is a 1 and never leads.
- All 273 were rated by Claude as a first pass (29 fives, 59 fours, 53 threes, 55 twos, 77 ones). Matt saw
  examples and said "that's great" but has not gone through them. All 88 fives and fours now have a headline
  (the last 36 were written in the second afternoon session on 4 December; Matt has not seen them).
- GoatCounter counts otd-lead, otd-story, otd-more and otd-timeline. After a few weeks, re-rate from those.
- When adding entries: rate each, write a headline for every 4 and 5, add an id when a card exists.

How Matt works (learned today):
- He is on his phone. Keep replies short. He answers "keep building" to most things.
- Rule from the morning: report before adding. In practice he said yes to everything until he read a list
  closely and cut it hard. So do not pad a list to look productive: he reads it as noise.
- He once answered "keep building" to a yes or no question. It was taken as yes and he did not object.
- House rules as before: no dashes as sentence punctuation, a version line and change log on every file
  changed, Close pill top right on every card over the page, beginner level steps for anything he does.

Source queue, with what is done:
 1. Old Royal Gazettes (Bermuda National Library). STARTED. December read from the 5th to the 31st: 30
    entries added from about 2,000 issues, two wreck cards (british-merchant, nancy-1795). See the Gazette
    notes below. Next: January, a week at a time. Held items that need one more check are in
    events/data/onthisday_drafts.json under gazette_held.
 2. Books from before 1929 (old guidebooks, Lefroy's Memorials). Not started. Twain is done.
 3. UNESCO nomination file for St George's: building by building detail for Landmarks. Not started.
 4. War graves (CWGC). LOOKED AT. The cemetery pages only give counts and coordinates, and the app's four
    cemetery cards already had them (Somerset's War graves section and the Prospect pin were fixed). The real
    job is the casualty lists behind "Find these casualties": about 120 names with unit, date and next of
    kin. Look for the stories: who they were and how they died. Not read yet.
 5. Bermuda Biographies. STARTED. Eleven People cards added (Cameron, Perot, Watson, Hodgson, Packwood,
    Hubert Smith, Hayward, Lang, Hunt, Burgess, Wade). About 40 lives left in the index at
    bermudabiographies.bm/bio-index.html. Pick by Matt's bar, not by completeness. Terms: non commercial use
    with credit. If De Rock is ever monetised, ask Meredith Ebbin first. The Earl Cameron page loops on a
    redirect and would not load.
 6. Smithsonian Folklife, Bermuda Connections (2001). Not started.
 7. Old surveys and maps (Savage, about 1900): a then and now layer. Not started.
 8. eBird: birds seen this week. Needs a free API key in .env and a collector. Not started.
 9. NOAA: hurricane tracks and buoy sea temperature. A collector. Not started.
10. The Official Gazette: planning notices, liquor licences, road closures. Not started.
11. Department of Statistics: the price index beside grocery prices. Not started.
12. 3D models of Bermuda wrecks from university projects. Not started.
13. Stamps and coins. Not started. The new Perot card is a way in.
14. Sports archives: Cup Match scorecards, Newport Bermuda Race, 24 May derby winners. Not started. The
    new Hunt and Burgess cards are a way in.
Also still to mine: the other Wikivoyage parish pages (only Sandys was read).

Gazette notes (source 1), for whoever reads the next month:
- The collection: Royal Gazette 1784 to 1964 (collection BermudaNP02, 22,624 issues) and 1965 to 1983
  (BermudaNP17, 5,921 issues) at bnl.contentdm.oclc.org, plus the Recorder, Bermuda Times, Bermuda Sports
  and others. Every page has machine read text. It is rough.
- The library marks every issue "Copyright". Nothing is quoted. Entries are retold in the app's own words
  and the scanned text stays off GitHub.
- The cloud session cannot open the site from its shell or with the fetch tool. It works through the
  browser pane of the Claude desktop app on the laptop: ask to open bnl.contentdm.oclc.org (Matt allows it),
  then run fetch calls in the page. The site's addresses are in gazette_mine.py.
- What worked: list the month's issues with the Month field, keep the wanted days, read the first four pages
  of each, keep passages that name a Bermuda place and a news word, then keep those that say "yesterday",
  "last night" or "Sunday last" so the day of the event is known. About seven minutes for a week.
- Give each request 30 seconds: one run hung on a request that never answered.
- The paper's date is the printing day, not the event day. From 1921 it is daily and says "yesterday". Before
  that it is weekly or twice weekly: work the day out from the weekday named.
- Everything added came from the machine read text. Nobody opened the page images. Names and figures could
  be misread. Each entry's page link and how its day was worked out are in onthisday_drafts.json
  (gazette_drafts to gazette_drafts_4).
- gazette_mine.py 1.0 and gazette_mine.bat are in the folder: the same job in Python for the laptop. Matt has
  NOT run it and it has never run against the real site. If he runs it, read gazette_mine_output.log first.
  It does not yet apply Matt's bar or the ratings.
- Good finds waiting for a check: Gina Swainson's Miss World half day holiday (10 Dec 1979), the Hamilton
  store fire beside the Mid-Ocean News (16 Dec 1960), the new cinema with the Mechanics' Association (16 Dec
  1937), the Cathedral bell ringing again (Christmas 1956), the St George's channel opening (1 Jan 1917).

Still open from the morning (Matt has not answered):
- Grouping Explore's kinds under a few headings. Offered four times. There are 27 kinds now.
- Live video in the app (CahowCam). Check where it is hosted and whether embedding is allowed first.
- New pins are approximate: run repin.bat. The two new wreck pins are rough by nature and say so.

## Friday 4 December 2026, morning: what changed

Saved on the laptop on 4 December (each goes live with the next build):

1. The app is called De Rock. run.py 2.19: page title, header, home screen name, share text, link previews
   and the wording that said "the Hub". The web address, the GitHub repository, the folder and the
   scheduled task keep the old name on purpose, so links already shared keep working.
2. Johnny Barnes: a People card with an approximate pin at Crow Lane, and two On this day entries.
3. Deals has a fourth button, Overseas: a landed cost calculator (deals/template.html 1.4, deals/build.py
   1.4, rates kept by hand in deals/landed.json). Duty is worked on the price of the goods only. If a real
   ZipX or Mailboxes invoice shows freight is counted, change the sum in lcCalc in the template.
4. Explore has six new kinds from a comparison with the travel guides (run.py 2.20): Taste of de rock, How
   things work here, Landmarks and churches, Pubs and nightlife, Made in Bermuda, Best for. 46 cards.
5. On the water (5 cards, kind onwater) is shown in Ocean, not Explore (run.py 2.21). Matt asked for that.
6. Two cards from new kinds of source: Mark Twain's 1877 account (Island stories) and the CahowCam (Science).

Not checked on a real phone: all of the above. Checked in a phone sized browser on a test build only. The
deals build could not be run in the cloud session (the collected data is only on the laptop), so the
Overseas tab was tested with that morning's data pasted into the new template.

Open after today:
- Explore now lists 26 kinds. Matt has said twice that the app is overwhelming. Grouping the kinds under a
  few headings is the next layout job. It was offered three times on 4 December and not yet answered.
- New pins are approximate (approx: true). Run repin.bat.
- Flanagan's, the Docksider and the Pickled Onion are named on the pub guide card but have no cards: they
  could not be confirmed open from a current source.
- Taxi fares differ between sources. The card uses the Tourism Authority's figures.

Live video (Matt asked on 4 December how to get one in the app; he has not yet said build it):
- Works on the website copy only, in a frame, like the Windy map and the BELCO map. Not in the artifact.
- Build it tap to play: a still picture and a play button, and the player loads only on the tap.
- Use the embed that follows a channel's current live stream, so it does not break each season.
- Not yet checked: where the CahowCam is hosted and whether embedding is allowed. Check that first.
  Suggest Matt sends LookBermuda a short note before it goes live. The longtail camera is a second one.

How this session worked, for the next one:
- The cloud session cannot open most websites from its shell. GitHub works: clone
  github.com/mkatzsch/bermuda-hub to read the code. Web pages are read with the search and fetch tools.
- Changes were made on a copy, tested with "python run.py --all --build" (the planner step fails in the
  cloud for want of the ephem package, which is fine), checked in a phone sized browser, then copied to
  C:\Users\Matt\Documents\BermudaHub through the desktop app's folder link. Ask for that folder.
- Stage each laptop file first and compare it with GitHub before writing, in case another chat changed it.
- Nothing is live until the 6am build or build_now.bat. The cloud session cannot run either.
- House rules: no dashes as sentence punctuation in prose or comments. A version line and a change log
  entry on every file changed. Every card over the page has the Close pill top right. Run ideas past Matt
  before building anything big. Beginner level steps for anything he has to do himself.

## Start here

1. A full build ran at 5:19pm on Tuesday 24 November with the laptop awake. The log ended "hub done" and
   pushed to GitHub. EVERYTHING in this note is now live on the website: run.py 1.96, 216 On this day
   events, 298 Explore places. The section below headed "Saved on the laptop, waiting for a build" is
   therefore live too. Read it as a list of what was added, not as work still waiting.
2. The built page was opened in a phone sized browser: no page errors, 18 cards on Today, 22 kinds in
   Explore. Nothing from 1.90 to 1.96 has been checked on a real phone yet.
3. `otd_mine.bat` was run at 5:25pm with otd_mine.py 1.1: 396 candidates, 269 of them on dates not yet in
   the Hub. The extra titles found nothing new and 14 titles still have no article (see
   otd_mine_output.log). All 269 were then read: 17 were added to onthisday.json (233 events now, sources
   in onthisday_drafts.json under mined_drafts) and went live with the 5:40pm build, which ended "hub
   done". The rest were lists, citation dates, politics, not about Bermuda, or dates that disagree.
   Still worth a read of the full article: six candidates from the 1649 to 1652 standoff with Parliament
   (Governor of Bermuda article) and five garrison and Dockyard lines that do not name the unit or ship.
4. The Claude artifact has not been republished since 7:03am. The website is the current copy.
5. Christmas is live now (Matt said yes to the look on 24 Nov and asked for it at once). seasons.json: the
   Christmas occasion starts 11-24, not 12-01. Next year set the start date again. run.py 1.97: the planner
   events for an occasion are put in date order and days gone are dropped before the cut to 60 (the cut used
   to come first and lost late events). Built 5:45pm, "hub done". The built page was opened at phone size
   with no ?season on the address: lights, tree, Today card and a list of 64 from 25 Nov to 21 Dec, no page
   errors. Later dates roll in as days pass. run.py 1.98 (built 5:51pm, "hub done"): the Today card leads
   with the next three things on, and planner events listed twice under two names (same day, same time,
   names and venues sharing words) show once. Left alone because the two listings disagree: the Nutcracker
   on 11 Dec (6.30pm Earl Cameron Theatre or 7.30pm Ruth Seaton James), the UberVida parade cruise on 6 Dec
   (5pm or 6.45pm). Still twice: the UberVida Ugly Sweater party on 18 Dec (venues worded differently). Not seen on a real phone.
6. Close buttons (Matt's ask, 24 Nov): run.py 1.99 and events/template/planner.html 1.2, built 5:56pm, "hub
   done". Every card that opens over the page has the same Close pill in the top right (class hubx): Explore
   sheets, the timeline, the occasion list, the search panel, the Report form and the planner's event card.
   The real build was opened at phone size and each one closed, no page errors. The Explore sheets still
   have their old Close in the row of buttons at the bottom as well. Map pin bubbles keep the map's own x.
7. Christmas list broken up (Matt found it a little overwhelming and agreed the plan, 24 Nov): run.py 2.0,
   built 6:15pm, "hub done" (the 6:11pm build could not push: the laptop had lost its internet). The same thing on several days is one line that carries its days (Tea with
   Santa, the four camps, Santa Sundays, Santa Brunch, the Nutcracker, the Lions tag days). The list is in
   one folding group for each week, only This week open. The four main dates sit in their week with a pink
   bar and open on a tap for the note and source. Up to 80 planner events, not 60: all 66 to New Year's
   Eve are in. The real build was opened at phone size: six groups (5, 13, 6, 11, 21, 14), no page errors.
   A folded event shows only in the week of its next date. Buttons by kind were offered and held back.
   Matt has not yet seen it on his phone.
8. Fixed in the evening session (item 9): the Criterium note that ended in a cut off email address.
9. Evening session, 24 Nov (new chat, laptop linked). Built 6:24pm, "hub done", pushed.
   The built planner page was read back: "president@" is gone. Nothing was opened in a browser. This note
   itself reaches GitHub with the next build.
   - tidewatch util.py 0.4, sources/runsignup.py 0.3, render.py 0.5: email addresses are taken out of
     RunSignup descriptions before they are shortened, and a cut off address at the end of any saved note
     is dropped as the planner page is written. Tested against a copy of the real database: "president@"
     is gone and the booking emails typed into the seed events are untouched.
   - Seed events still show about 25 contact emails that were typed in on purpose (camps, bookings). A
     few are personal looking addresses (hotmail, gmail, named staff). They are public on the organisers'
     own pages. Matt to say whether they stay.
   - Accuracy pass on the "still unchecked" list. Confirmed: Cup Match first played 12 June 1902
     (CricketArchive); Chesley Trott 1930 to 2024 (Royal Gazette); Sir Henry Tucker as a banker, general
     manager of the Bank of Bermuda from 1938; Sir Edward Richards as a lawyer and the first Black
     Bermudian to lead the Government (December 1971); the Dame Lois Browne-Evans Building at 58 Court
     Street. Changed: Emily 1987 now says hundreds of trees and more than 200 roofs (Royal Gazette), the
     80 to 90 per cent line had no source; U-505 says about 1,700 miles and that accounts differ;
     Gladys Morrell is a founder and secretary of the Suffrage Society (Rose Gosling was president); the
     1 June 1730 trial date is gone from the slavery card and from On this day (Wikipedia says 1 June,
     Sankofa Bermuda says 2 June). Left as it was: about 4,000 freed in 1834 (The Royal Gazette says
     4,200).
   - On this day: 237 events. Five added on the 1649 to 1652 standoff (5 July, 25 and 27 September 1649,
     29 May 1650, 25 February 1652), sources in onthisday_drafts.json. The Act banning trade moved from
     30 October to 3 October 1650, the date on the Act itself. Not added: 18 December 1649, 1 January
     1650 and the November 1650 assizes (too thin to tell in a line). The five garrison and Dockyard
     lines that do not name the unit or ship are still unread.

10. run.py 2.1 (the earlier chat, built 6:44pm, pushed): the header sits 12px lower, because on Matt's iPhone
    the top row (name, date, Share) fell inside the soft blur the phone draws under its status bar. Not
    seen on his phone yet: if the blur still touches it, raise the first number in the header padding.
    Seen on his screenshot and not fixed: the full stop after "5 or more things on today" wraps onto a line
    of its own (fixed in 2.2, item 11). Two chats wrote to this folder on the evening of 24 Nov: stage run.py
    fresh before any edit.
11. Second evening session, 24 Nov (new chat, laptop linked). run.py 2.2, built 7:52pm, "hub done", pushed.
    - Today brief: each phrase and its full stop are held together (class tbw), so the full stop cannot drop
      onto its own line. The real build was opened at 375px wide: all three full stops sit on the line of
      their phrase, no page errors. Not seen on Matt's phone.
    - Occasions: two listings also count as one when the venue of one is named in the title of the other.
      The Christmas list went from 66 to 64: the UberVida Ugly Sweater party on 18 Dec and the UberVida
      Christmas Eve mini cruise each show once. The Ugly Sweater line carries 18 and 19 Dec because one
      source lists it on the 19th: nobody has checked whether it runs both nights.
    - The Red Cross Jingle Bell Run and Walk (13 Dec) is on the planner (Adults and Sports), so it does not
      need adding to manual_events.json. The older note further down is out of date.
    - Nothing new was built. Everything left needs Matt (see "Waiting on Matt") or a yes from him first.
    - The Claude artifact was not republished. The website is the current copy.
12. Same session. run.py 2.3, built 8:02pm, "hub done", pushed. Ocean has a row of buttons at the top (Ships,
    Boat day, Beaches, Tides, Science, All) and shows one part at a time (Matt's ask: too much scrolling). It
    opens on Ships and the phone remembers the last pick (key hub-oc). window.hubOcean('tides') and the like
    switch it from elsewhere. The real build was opened at phone size: every button works, the page is about
    1,000 to 1,900px tall for one part against 5,300 for All, no page errors. Not seen on Matt's phone.
    Matt also asked whether the front page is getting busy. He was given options (one search not two, a
    shorter Christmas card, smaller tiles, fewer cards chosen by the day). Nothing built: waiting for his pick.
13. Same session. run.py 2.4, built 8:14pm, "hub done", pushed. Matt said yes to three of the four options.
    - One search: the header Search button is hidden while Today is open (the bar is the search there).
    - The occasion card on Today shows the next one thing on, not three.
    - Cards in view: On today, one history card (On this day only when something happened on this date,
      otherwise Did you know) and the Daily quiz. Power joins on a day with a cut, Roads when a notice is
      dated today, the holiday card on the day and the day before. The rest, weather and Somewhere to go
      included, are under "More for today". The rule is the KEEP list in the Today script.
    - The real build at phone size: the Today tab is about 2,600px tall, down from about 3,570, no page
      errors. Not seen on Matt's phone. Smaller tiles (the fourth option) were not asked for and not built.
14. Same session. run.py 2.5, built 8:30pm, "hub done", pushed. Matt did not like "What is near me?" and
    "History near me" stacked on the home screen and suggested the What's on section. They went to the top
    of Explore, Places instead (box id xnearbox), side by side: both list places, not events, and What's on
    is the planner page in its own frame. Matt was told and can ask for What's on if he still prefers it.
    Tested on the real build at phone size with a stand in location in Hamilton: both lists fill, a tap
    opens the place sheet, no page errors. The Places page still has its older "Near me" button beside the
    search box (it puts the cards in nearest first order): three near me buttons on one page may be one too many.
15. Morning session, 25 Nov. run.py 2.6: the older "Near me" button on Explore, Places is removed (Matt's
    call). Tested by patching a copy of the 6am build: no page errors. SAVED ON THE LAPTOP, NOT BUILT: Matt
    was at his computer, so the build was left to him (build_now.bat) or to the 6am run. He was given the
    steps for the Report button (Google Sheet), GoatCounter and the OpenAlex key. There is no flights code
    in run.py and nothing reads .env yet: the flights card needs a provider chosen and the card built.
16. Same morning. Matt set up the Report button: Google Sheet "Bermuda Hub reports", script deployed as a
    web app (Execute as Me, access Anyone), address in events/data/feedback.json. The address was opened in
    a separate browser and answered "Bermuda Hub report receiver is running." Matt ran build_now.bat at
    8:32am: the live page has the Report button and the old Near me button is gone. Nobody has sent a real
    report yet: Matt to try one from his phone and look for the row and the email. The script's permission
    covers all his Google Sheets as Google words it: adding @OnlyCurrentDoc would narrow it to this sheet.
    Remote builds by double clicking failed this morning: the BermudaHub window was not on the screen the
    session could see (probably a second monitor), so Matt runs build_now.bat himself when he is at the laptop.
17. run.py 2.7, SAVED, NOT BUILT (goes live with the next build_now.bat or the 6am run). A warning the
    forecast lists twice shows once. On the Weather page a Small Craft Warning is one line in the "Heading
    out on the water?" card, not a yellow banner. Other warnings keep the banner, and Ocean shows them all.
    Tested on a patched copy of the 8:32am build at phone size, no page errors. The duplicate comes from the
    weather collector in tidewatch (weather.json holds it twice): not fixed at the source.
    Matt built 2.7 at 8:37am, "hub done".
18. run.py 2.8, SAVED, NOT BUILT. Weather has three buttons at the top (Now, The week, More) and shows one
    part at a time. It always opens on Now (houses, radar, today and tonight, next 24 hours). Tested on a
    patched copy of the 8:37am build at phone size: Now is about 1,900px, The week 900, More 2,200, against
    4,600 before, no page errors. The radar was not checked (it does not load in the test browser).
19. run.py 2.9, SAVED, NOT BUILT. Christmas houses on the Weather page (Matt asked why they were not
    Christmassy, saw a test picture of sun, rain and night, and said "looks great"). Lights along each
    roof, a wreath on the front row doors, lights up the middle palm, a glow after dark and in rain. It is
    switched by the same "lights" occasion as the header, or ?season=xmas on the address. Rendered on a
    patched copy of the 8:37am build, no page errors. Not seen on a phone.
20. Thursday 26 Nov, afternoon. The last build on the laptop is still Wednesday 8:37am (run.py 2.7): 2.8 and
    2.9 were never built, and site/hub.html shows no 6am run on Thursday. Worth checking the 6am task ran.
21. run.py 2.10 and events/template/planner.html 1.3, SAVED, NOT BUILT. Share one thing (Matt's ask).
    - A Share button on every Explore place sheet and every planner event card. It opens the phone's share
      sheet with a line of text and a link, or copies the link where there is no share sheet.
    - The link is a small page the build writes for each place and event: site/s/p-<id>.html and
      site/s/e-<key>.html, copied to docs/s/. Each has its own title and description for the message
      preview (places use their photo where explore_photos.json has one, otherwise the Hub icon), then sends
      the visitor to the Hub with ?place=<id> or ?event=<key>, which opens that sheet or card.
    - The event key is month, day and the name in plain letters. share_key in run.py and evKey in the
      planner template must stay the same. Inside the Hub the planner has no address of its own, so the key
      is passed through window.hubWantEvent.
    - Old share pages are never deleted, so the folder grows. Today: 298 place pages and 948 event pages.
    - Tested with the real data: the page writer ran, and a patched copy of the 8:37am build opened
      ?place=fort-st-catherine and ?event=1204-bnt-christmas-walkabout-st-george-s on the right sheet and
      card, with a stand in for the share sheet. No page errors. NOT tested: a real build, the redirect
      from a share page on GitHub Pages, the real share sheet on a phone, and the preview in WhatsApp.
    - Not done yet: Share on deals, story walks and Sports.
22. Thursday 26 Nov, 4:57pm: Matt ran build_now.bat. run.py 2.10 built, share pages written (298 places, 948
    events), pushed, "hub done". So 2.8, 2.9 and 2.10 are live. Matt has not yet reported trying Share on
    his phone. The 6am run did not happen on Thursday (laptop not awake). A catch up run started at 4:34pm
    when he opened it and was stopped 17 seconds in (run_output.txt ends ^C), probably the window was closed.
    Matt then ticked "Wake the computer to run this task" on the Bermuda Hub scheduled task. "Run task as
    soon as possible after a scheduled start is missed" was already ticked. Still for Matt: Allow wake
    timers in the Windows power plan. Check Friday's log for a 6am run.
    Remote control note: Task Scheduler runs with administrator rights and ignores clicks from the session.
23. run.py 2.11 and planner template 1.4, SAVED, NOT BUILT. Share opens the Hub's own menu first: WhatsApp,
    Text message, Copy link, More (the phone's share sheet). Matt found WhatsApp buried in the phone's list.
    Places, events and the header Share button all use it (window.hubShare). Tested on a patched copy of the
    4:57pm build with stand ins: the menu opens, WhatsApp builds a wa.me link with the text and address, the
    event card closes before the menu shows. NOT tested on a phone: whether wa.me opens the WhatsApp app and
    whether the sms: link fills in the message on iPhone and Android.
24. run.py 2.12, SAVED, NOT BUILT. New app icon, picked by Matt after several rounds (he found a Santa hat
    version corny): the striped sunset with a palm in silhouette. Two pictures, 1024 pixels square, in the
    new icons folder: icon.png (plain) and icon-lights.png (lights up the palm trunk). The build makes
    icon-512, icon-192 and apple-touch-icon from icon-lights.png while a "lights" occasion in seasons.json
    is on, otherwise from icon.png. Matt was asked seasonal or all year and did not answer: seasonal was
    chosen. Tested by running the icon step with today's seasons.json: the lights version came out at all
    three sizes. A phone that already has the Hub on its home screen keeps its old icon until the Hub is
    removed and added again. The drawings were made as SVG in the chat session and are not kept as source.
25. run.py 2.13, SAVED, NOT BUILT. Open late is its own card over the page (Matt did not like the tile
    scrolling him down the Today tab, and asked for subcategories). Buttons at the top: Open now, Pharmacies,
    Urgent care, Emergency. It opens on Open now. The old card is gone from "More for today". It reuses the
    timeline's pop up (tldlg) and opens with window.hubHelp(). Tested on a patched copy of the 5:45pm build
    at phone size: the tile opens the card without scrolling, each button lists the right places, and the
    timeline still opens in the same pop up. The data has only health places (9 pharmacies, urgent care and
    the Emergency Department). Matt was asked whether Open late should also cover late food, gas stations
    and shops, which would need new data.
    Rule to keep: nothing on the home screen should scroll you down the page. A tile opens a tab or a card.
26. run.py 2.14 and events/data/island.json, SAVED, NOT BUILT. Open late now covers food, gas and groceries
    (Matt said to dive into it). 24 places added to help.places with kinds food (7), gas (8) and grocery (9),
    each with its source in "src". Buttons: Open now, Food, Gas, Groceries, Pharmacies, Urgent care,
    Emergency. Hours past midnight work (closing at or before opening means the next morning, 00:00 is
    midnight). Open now lists who stays open longest first and names the kind on each line.
    Tested on a patched copy of the build with the clock set to Thursday 6pm, Saturday 2:30am and Sunday
    11am Bermuda time: the lists and closing times came out right, no page errors.
    WEAK POINTS, tell Matt again if he asks: every hour came from directory listings (mostly
    gotobermuda.com and bermuda.com) and old holiday notices, none confirmed with the business. Known
    doubts: Esso City (24 hours in several lists, 6am to 3am in a 2023 list, the shorter one is used and it
    has no street address), MarketPlace Shelly Bay and Heron Bay (10pm or 9pm), Collector's Hill Esso (10pm
    or 11pm), Bermuda Bistro (bar hours, food to midnight). Not included because hours were not found:
    MarketPlace Victoria Street, Supermart, Miles, Maximart, Docksider, KFC, the other gas stations.
    Public holidays are not allowed for: the card only warns.
27. run.py 2.15 and island.json, SAVED, NOT BUILT. Matt confirmed Esso City is open 24 hours (now "always").
    He is not sure about the MarketPlace closing times, so those stay as listed with their note. He named
    "Jorge's" as a late food truck: taken to be Jor-Jay's Takeout in the Front Street parking lot (listed
    as open until 4am at weekends). Its hours were not found, so it is listed with a "say" line and never
    shows under Open now. Matt was asked to confirm the name and the hours.

28. Sunday 29 Nov, late evening (phone session, laptop linked but its screen was locked). run.py 2.16, streets.py 1.0
    and streets_mine.bat, saved (see item 29: run, built and pushed later the same night).
    - Street game (Matt's idea, 29 Nov): card td-street under the Daily quiz on Today, kept in view (KEEP list).
      One parish a day (nine, west to east, counted from 1 Jan 2026 like the quiz), five streets, tap the map
      with no names, up to 100 points a street by distance, score squares, Share through window.hubShare, and
      practice rounds that bring back missed streets. It opens full screen in dialog stdlg with the usual Close.
      Kept on the phone under hub-street.
    - The map: streets.py asks OpenStreetMap (Overpass) for roads, parish boundaries and coastline and writes
      events/data/streets.json. run.py calls it when that file is missing or 90 days old (or --streets), so the
      next 6am run or build_now.bat fetches it. The build writes site/streets/<parish>.json and copies them to
      docs/streets. The game loads the day's file when Today opens and stays hidden if it cannot.
    - NOT TESTED ON REAL MAP DATA. This session could not reach Overpass and could not run anything on the
      laptop. The game was played end to end at phone size on a patched copy of the page with a made up map:
      no page errors. Unknown until the first real run: whether the nine parish boundaries are found by name
      (streets.py refuses to write the file if fewer than nine come out, and lists what it found in
      run_output.txt or streets_mine_output.log), whether the coastline joins up, how small lanes look.
    - For that reason the card is hidden from everyone until streets.json says "checked": true. To look at it
      first, add ?streets=1 to the address. When the map has been looked at, set "checked": true by hand in
      events/data/streets.json and build. A later run of streets.py keeps the value.
    - Coast names (Matt's idea after seeing a chartplotter, 29 Nov): streets.py also collects every named bay,
      point, island, rock, reef and beach from OpenStreetMap, one position each ("coast" in streets.json, whole
      island at the top and those in view inside each parish). The game offers a "Coast names" round after a
      round when the parish view has five or more. How many names Bermuda really has is unknown until the
      first run: the log line "coast names: N" says. Matt wants to see the list. Ideas agreed in principle,
      not built: coast names on the Ocean map, name stories in Explore. A second source to try if the list is
      thin: the US GEOnet Names Server country file for Bermuda (free, positions approximate).
    - Not built: zooming the map, the artifact copy (it cannot load the parish files, so the card stays hidden
      there), a count of plays.
    - FOUND: no build has reached GitHub since Thursday 26 Nov 4:57pm. Every run since 5:58pm that day logged
      "commit failed ... .git/index.lock: File exists" (a git stopped part way left the lock behind). The
      website has been showing run.py 2.10 while the laptop built 2.11 to 2.15 every morning. run.py 2.16
      removes a lock older than 15 minutes before the commit, so the next build should push everything.
      Check log.txt for "github: pushed build" after it.

29. Same night, 11pm (Matt unlocked the laptop). THE STREET GAME IS BUILT AND PUSHED, IN PREVIEW.
    - streets.py 1.1 ran by double click on streets_mine.bat. overpass-api.de was down (502) and
      overpass.private.coffee timed out twice; overpass.openstreetmap.fr answered in 5 seconds. Result:
      all nine parish boundaries found by name, 2,851 road ways, 105 land pieces, 414 coast names (159 island,
      150 bay, 62 point, 32 beach, 7 channel, 4 peninsula). events/data/streets.json is 562 KB. Streets long
      enough to ask, by parish: Sandys 121, Southampton 101, Warwick 102, Paget 90, Pembroke 143, Devonshire
      102, Smith's 83, Hamilton Parish 86, St George's 83.
    - The real map was loaded into the game in a phone sized browser: every parish drew correctly (land,
      parish outline, roads), a street round and a coast round were played on Pembroke, no page errors.
      Names are clean (the only numbered ones are the Tribe Roads, which are real).
    - build_now.bat ran at 11:09pm: run.py 2.16 built, the stale lock was removed ("github: removed a lock
      file"), "github: pushed build 2026-11-29 23:09", "hub done". So 2.11 to 2.16 and three days of builds
      are on GitHub. Not confirmed from this session: that the public website shows them (GitHub Pages could
      not be opened from the session).
    - The game is still hidden from everyone: streets.json says "checked": false. Preview address:
      https://mkatzsch.github.io/bermuda-hub/?streets=1 . Matt has not yet tried it on his phone or said yes.
      To switch it on: set "checked": true in events/data/streets.json, then build.
    - Known rough edges on the real map: Sandys is long and thin, so its streets are small on a phone (no
      zoom yet). A few minor roads count as "main" because OpenStreetMap tags them that way (Clocktower
      Parade, Cahow Way). Ten coast names occur twice or more (Church Bay three times): a coast round does not
      yet say which one it means.
    - Coast name stories (Matt: "I'm sure there's good stories there"): the Hub held four (Hog Bay, Ferry
      Island, Paget Island, Town Cut). Leads found, NOT yet written into the Hub: Jews Bay, Spanish Point,
      Clarence Cove (once Abbott's Bay), Deborah's Bay, Daniel's Island, Bailey's Bay; from
      bermuda-online.org/islands.htm (first 100,000 characters of 146,000 read): Agar's, Denslow's,
      Bartram's, Cross (once Sober), Cooper's, Ireland, Castle (once King's), Coney, Gibbet, Halfway Rock,
      Ely's; from its St David's page: St David's, Smith's, Governor's, Nonsuch, Annie's Bay, Clearwater.
      bermuda-online is a lead to confirm, not a final source. The best single source is a printed book,
      Bermuda's Atlas and Gazetteer by G. Daniel Blagg: ask Matt if he can get a copy. Plan agreed in
      outline: match stories to the 414 names, mark each firm, folklore or unknown, and show the story after
      a guess in the coast round.
    - The English Market (Matt asked again, 29 Nov): still no readable price source. Its own website could
      not be opened from the session and a web search did not find it. The Affordable Bermuda Basket deal
      (10 per cent off basket items, gov.bm 3 Dec 2025) ran to 31 July 2026, so it is not listed. Needs from
      Matt: the store's web address, or photos of its flyer or shelf specials. Fallback stands: a store
      button with the two locations and no weekly prices.
    - 11:20pm: Matt asked why he could not see the game on his phone, so it was SWITCHED ON for everyone:
      "checked": true in streets.json, build_now.bat, "hub done", and the page on GitHub (build 2.16 23:20)
      carries "checked": true. Earlier lines here that say it is hidden are out of date.
    - The English Market on Facebook (read in the built in browser, where Matt is signed in): page
      facebook.com/p/The-English-Market-100063999524024/. Hamilton, 55 Front Street, Mon to Fri 7am to 8pm,
      Sat and Sun 8am to 7pm, (441) 249-3000. St George's, 2 Rose Hill at the Esso station, same hours,
      441 297 1622. Now partnered with Sainsbury's. Posts are mostly restock notices: of eight read, none
      carried a price, and one older post did (local corn $11.99 a bag). Its website theenglishmarket.com does
      not load (its security certificate is for a different address). So: enough for a store button with
      locations, hours and what it stocks, not for weekly prices.
    - A check in this chat was set for 6:45am on 30 Nov to look at the 6am run.

## Totals (live since the 5:19pm build)

- run.py 1.96.
- explore.json: 298 places, 24 walks, 17 Island stories cards, 19 cards under People (14 of their own, 5 shared).
- onthisday.json: 216 events. quiz.json: 60 questions and 25 for kids.
- New files on 24 Nov: seasons.json, quiz.json, feedback.json, feedback_script.gs, papers_mine.py and .bat.

## Check on a real phone

- Today: the Daily quiz and its kids switch, the timeline button, History near me, the Christmas card with
  ?season=xmas on the address, and that tapping the tree opens the list with real planner events under it.
- Explore: the People tile, a story walk (the "Read the story" button), the map after picking a kind.
- That the Report button stays hidden (no address in feedback.json yet).
- Page weight. It was 2.6 MB before 24 Nov and is heavier now.
- Whether the planner lists the Red Cross Jingle Run, the Walkabout, the MarketPlace parade and the Boat
  Parade. The "match" words in seasons.json should stop them showing twice in the Christmas list.
- Christmas switches on by itself on 1 December, Bermuda time.

## The English Market (asked for on 24 Nov, not built)

- Matt wants it on the Deals page. The Hamilton store moved in February 2026 from the Washington Mall to
  55 Front Street. Second store at the Esso station, Rose Hill, St George's.
- No readable price source found. Facebook blocks automated reading. Its own site, theenglishmarket.com,
  may show prices but could not be opened from the phone session: Matt needs to paste the link into chat.
- Standing discounts reported in the press (10 per cent on Tuesdays, 5 per cent for seniors) are from 2022
  and 2023 and need confirming before they go on the page.
- Fallback: list the store with its locations and confirmed standing discounts, no weekly prices.

## What is live (website, built 7:24am, run.py 1.89)

- Today is a home screen: search bar, a one line brief, nine tiles, "What is near me", "Your shortcuts"
  (most opened, kept on the phone), five cards in view and the rest under "More for today".
- Explore opens on kinds of place (tiles with counts). Map and cards appear after a kind is picked.
- Sports is three groups: On the water, On land, Fitness and classes.
- Timetable layout (day buttons, a button per gym, time column, fact card per gym) for Gyms, CrossFit,
  Dance and Yoga.
- Today cards: Open late and urgent care, School holidays, On this day, Roads (Bernews and Royal Gazette),
  Power (BELCO blocks its map from being embedded, the build rechecks every run).
- Works with no signal (site/sw.js). Already installable from the browser.
- Explore group "Island stories": Hamilton street names, St George's alleys, Hurricanes.
- War graves sections on three cemetery cards. BIOS card has "The long records".
- Deals: MarketPlace button stays visible when it has no ad. Gorham's line in Hamilton retail.

## Saved on the laptop, waiting for a build

- run.py 1.90: "Read the story" button on On this day events that carry an Explore card id.
- run.py 1.91: a "Report" button in the header (short form, sent to a private Google Sheet), the Hub's own
  error reports (three a day per phone at most) and a "Fixed lately" line on the Today tab. All of it is
  switched off until events/data/feedback.json holds the web app address. Tested in a phone sized browser
  with a stand in for Google, not against the real sheet.
- run.py 1.92: story walks. A route in explore.json can carry "story" (an Island stories card id). It is
  then labelled "Story walk" and gets a "Read the story" button. Three walks use it: `walk-freedom`
  (Hamilton), `walk-convicts` (Dockyard) and `walk-blockade` (St George's). Three new pinned sights in
  Hamilton (`sight-we-arrive`, `sight-when-voices-rise`, `sight-sally-bassett`), pins from Waymarking.
  Explore and the On this day card were test rendered in a phone sized browser with today's real
  explore.json and onthisday.json: every new card and walk opened, with no page errors. A full build has
  still not been run.
- run.py 1.93: Daily quiz card on Today (events/data/quiz.json, 48 questions, one a day in order), a
  "See the whole timeline" button on the On this day card, "History near me" beside "What is near me",
  and a new Explore kind, People, with the eight National Heroes (`people-...`). A fourth story walk,
  `walk-boers`. All of it was test rendered with the real data files in a phone sized browser with a
  stand in location in Hamilton: no page errors. Still no full build.
- Added after 1.93 (data only): People cards for Pilot James Darrell, Joseph Rainey, the Progressive Group
  and Chesley Trott; a pinned card for Pilot Darrell's House (pin from the Historical Marker Database);
  walks `walk-freedom-stg` and `walk-wars`; four single person cards also listed under People through
  the "also" field; 52 quiz questions.
- run.py 1.94: the Daily quiz has a kids list (20 questions under "kids" in quiz.json) and a link to
  switch. Also data only: `people-somers`, pinned cards `sight-somers-garden` (pin from the Historical
  Marker Database) and `sight-somers-statue` (pin from Waymarking), walks `walk-sea-venture` and
  `walk-mary-prince`, the Mary Prince Emancipation Park note on `devonshire-bay-beach`, 54 quiz questions.
  Test rendered with the real files, no page errors.
- Park walks (24 Nov, data only, no run.py change): `walk-ferry-reach`, `walk-spittal-pond` and
  `walk-coopers`, with story cards `story-ferry-reach`, `story-spittal-pond`, `story-hog-bay` and two
  new pins, `sight-lovers-lake` (Ramsar site map) and `sight-portuguese-rock` (OpenStreetMap). Hog Bay
  has `walk-hog-bay` (Somerset Bridge pin to the park pin, the loop told in words): no pins were found for
  its kiln, cottages or Sugar Loaf Hill. Its cards now say 32 acres (National Trust), not 38. Jeffrey's
  Cave, the Checkerboard, Ferry Island Fort and Burnt Point Fort also have no pins yet. Best fixed by
  standing on each spot with a phone and noting the position. The line that the railway closed in 1948
  rests on my own knowledge.
- run.py 1.95: seasonal trim on the Hub header only (Matt's idea, 24 Nov). December: coloured lights and a
  tree. January to March: a pale line and a whale. Other months plain. Try one with ?season=xmas, winter or
  off on the address. Matt has seen test pictures but not said yes to the look. Spring, summer and autumn
  looks, and the Events and Deals pages inside the Hub, are not done. Also new walks from existing pins:
  `walk-walsingham` and `walk-scaur`.
- run.py 1.96: occasions replace the fixed looks of 1.95. `events/data/seasons.json` (new, kept by hand)
  holds Christmas (1 Dec to 1 Jan) and whale season (1 Mar to 30 Apr). While one is on, the header emblem is
  a button and Today has a card at the top; both open the main dates plus planner events that match the
  occasion's words. Try with ?season=xmas or whales. The 2026 dates in it (Walkabout 4 Dec, MarketPlace
  parade 6 Dec, Boat Parade 12 Dec) were checked on 24 Nov. The parade date comes from a directory listing,
  not a MarketPlace press release, and the route is the 2023 to 2025 one: check again nearer the day. Tested
  with a made up planner page, not a real build. More occasions to add: Good Friday kites, Bermuda Day, Cup
  Match, Harbour Nights.
- Charities, first pass (24 Nov): `story-reserves` (Audubon Society and Buy Back Bermuda), a new pin
  `sight-somerset-long-bay-west` (Ramsar position) and `walk-long-bay`. No pin was found for Seymour's Pond,
  so it has no card of its own. Not yet mined: Keep Bermuda Beautiful, BEST, the St George's Foundation,
  the Historical Society, the Garden Club, the Turtle Project, the SPCA, and charity walks and tag days for
  the Events page.
- Sculptures (Matt's idea, 24 Nov): `sight-qe-sculpture`, `sight-point-pleasant`, `sight-figurehead` (on the
  Great Head Park pin, marked approximate), `people-ming`, a bandstand and obelisk section on
  `park-victoria-park`, and `walk-hamilton-art`. No list of sculptures in Victoria Park was found beyond the
  bandstand and the Rifle Corps obelisk: ask Matt what is there. The Queen Elizabeth Park list is three
  pieces from news reports of 2007, so it may be out of date.
- Charities, second pass: `house-historical-society` (pinned) and `story-kbb`. The St George's Foundation's
  World Heritage Centre has closed, so it has no card. The kids quiz line that hog money shows a pig is
  from Claude's own knowledge. Still to mine: BEST, the Garden Club, the Turtle Project, the SPCA, and
  charity walks and tag days for the Events page.
- The Red Cross Jingle Run and Walk (13 Dec) is in seasons.json only. It is not in manual_events.json because
  the right view and cat values for a charity run were not known. Check the planner picks it up, or add it.
- Accuracy pass, 24 Nov: all story and People cards reread. Fixed: first enslaved people 1616 not 1617 (the
  Edwin); the Enterprise came six months after Emancipation, not seven; the regular garrison left in 1957
  (the 1 May 1953 date was a plan in Hansard, and the On this day entry for it is removed); 1968 was the
  first election with one equal vote for every adult (adults over 25 voted in 1963, with an extra vote for
  owners of property, which is from Claude's own knowledge); Boer camps were on more than five islands.
  The "still unchecked" list and the heroes lines were checked in the evening session: see item 9.
- feedback_script.gs: the Google Apps Script that receives the reports. The setup steps are at its top.
- events/data/onthisday.json: 216 events. About 32 came from Hansard and say
  what was said or done in Parliament that day.
  events/data/onthisday_drafts.json keeps the sources for the seven added by research.
- events/data/explore.json: Island stories now also has `story-boycott` (1834 to 1968), `story-blockade`,
  `story-boers`, `story-censors`, `story-portuguese`, `story-convicts` and `story-summits`. `story-slavery` gained Sally Bassett and Enterprise sections.
- events/data/manual_events.json: Clave Thursdays for 26 Nov and 3, 10, 17 Dec on the Planner (music view).
  The planner only merges this file on a full run (the 6am task on Mondays and Fridays, or run.bat), not
  on build_now.bat.
- otd_mine.py 1.1 with corrected article titles.
- papers_mine.py 1.0 and papers_mine.bat: lists research papers about Bermuda and the Sargasso Sea from
  Crossref (no key) into events/data/papers_candidates.json. Written without a live test. It also asks
  OpenAlex when OPENALEX_API_KEY is in .env (a free key, required by OpenAlex since February 2026).
- Hansard (api.parliament.uk/historic-hansard) is a good dated source: the date and the title are in each
  address. No miner yet. Samples found by web search on 24 Nov: the convict hulks (22 May 1860), the
  Dockyard closing (3 May 1950), the 1977 executions (1 and 5 December 1977).

## How On this day is built

- `otd_mine.py` reads about 90 Wikipedia articles (the TITLES list) and writes every sentence with a full
  date to events/data/onthisday_candidates.json. Nothing reaches the Hub from there.
- Each candidate is checked and rewritten by hand into events/data/onthisday.json as
  {"d": "MM-DD", "y": year, "t": text, "id": optional Explore card id}.
- Left out on purpose: footnotes and citation dates, recent politics and police matters about living
  people, dates where sources disagree.
- Done by research on 24 Nov: Theatre Boycott, Enterprise, 1977 (corrected), Princess Hotel opening.
  Still to add: exact days for the blockade runners and the censors.
- Held back because sources disagree: the first Boer prisoners (26 or 28 June 1901), Sally Bassett's
  execution (6 or 21 June 1730), the end of the 1943 Bermuda Conference (28, 29 or 30 April).

## Waiting on Matt

- Pins by walking: the kiln, cottages and Sugar Loaf Hill at Hog Bay; Jeffrey's Cave and the Checkerboard at
  Spittal Pond; Ferry Island Fort and Burnt Point Fort; Seymour's Pond. Drop a pin on the spot and send it.
- What sculptures are really in Victoria Park and Queen Elizabeth Park.
- The English Market website link, and whether its discounts still run.
- More occasions need a yes: Good Friday kites, Bermuda Day, Cup Match, Harbour Nights.
- Analytics: he was offered GoatCounter (free for non commercial use, no cookies, custom events). He must
  create the account and send the site code. Then track tab opens, home tiles, sport and Explore kind, and
  searches with no result. Not built.
- Report button: create the Google Sheet and deploy feedback_script.gs (steps at the top of that file),
  then put the web app address (it ends in /exec) in events/data/feedback.json and build.
- Someone who knows the history should read the slavery card and the new `story-boycott` card before the
  Hub is shared more widely. They rest on Wikipedia, the National Museum of Bermuda, The Royal Gazette,
  Bernews and Sankofa Bermuda. Sally Bassett, the Enterprise, segregation and the Theatre Boycott are now
  covered, each in a few lines.
- eMoo and Property Skipper: left off the Hub for now (his call, 24 Nov). A longer term idea.
- Check on a real phone: the Explore map after picking a kind (it starts hidden now), turtle sighting by
  tapping the map, "What is near me".
- Tracked ticket links and the staples "interested?" card: still need a yes.
- Flights card: needs a free key in .env.

## Not done

- Gym timetables inside booking systems: Court House (members only, no drop in rate found), Alchemy,
  Beyond Fit. LifeThyme publishes no class times.
- Gorham's and Masters prices are in flyer pictures. Reading them needs the OCR step and a test run.
- Clave Thursdays: on the Planner to 17 Dec only (manual_events.json). Later dates need adding, and
  Christmas Eve and New Year's Eve were left out because nothing confirms them.
- Named houses, research papers from Bermuda, old maps and photos: not started.
- The same fact card for every place (item 4 of the volume plan): only gyms and yoga so far.
- Graves by name: the War Graves Commission lists could not be read. Cards link to them.
- Quality debt: about 65 approximate pins, six cards on the Aquarium pin, page weight 2.6 MB.
- Report button: one button for the whole Hub, not a link on each card. It records the last card tapped.

## Things the next session must know

- Saving files from a phone session: a file changed in the outputs folder seconds before it is sent to
  the laptop can arrive as its older version. On 24 Nov three small corrections were lost this way and
  had to be redone. Write each file once, wait, send it, then read it back from the laptop and compare.

- House rules: no dashes as sentence punctuation. Every code file has the header (what it is, the credit
  line above, Version, Last Updated, Change Log newest first, dependencies). The repo is public, so no
  private phone numbers or emails. Secrets go in .env, never in chat. Pins must be looked up, not guessed.
  New features are run past Matt first. Web facts in replies carry citations. Card text is in our own
  words with the source linked.
- Building by remote control: commit files, then double click `build_now.bat` in File Explorer (zoom in
  to find the row first, the list moves). A build takes about 10 seconds. Check build_output.log for
  "hub done". It fails silently when the screen is locked.
- The Claude artifact "Bermuda Hub" was last published by something else at 7:03am (probably the Tuesday
  deals task). The website is the reliable copy. Read the artifact's version before publishing to it.
- The Tuesday deals task rewrites deals/editorial.json and may overwrite the Gorham's line.
- Testing so far is in a phone sized browser only. Maps cannot be tested there.
