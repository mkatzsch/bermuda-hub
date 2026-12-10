"""De Rock (formerly Bermuda Hub) orchestrator: one scheduled run for the deals collector and the what's-on planner.

Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub
Version: 2.31
Last Updated: 2026-12-09

Change Log
  2.31 2026-12-09  The nightly OneDrive backup now also copies map_build (the chart engine, the 3D town engine and
                   their data) and map_art (the painted pieces). Both were only on the laptop and GitHub.
                   Nothing on the page changes.
                   Depends on: the map_build and map_art folders beside this script. Skipped when missing.
  2.30 2026-12-09  Our own clips and photos on Field guide species (Matt filmed a golden silk spider on his
                   phone). A species sheet now shows our own video or photo first, credited "De Rock", with the
                   shared iNaturalist photo under it. A clip plays where it sits, silent, when tapped, and stops
                   when the sheet closes. The species list is unchanged.
                   Depends on: events/data/own_guide.json (which file goes on which species, by iNaturalist
                   number) and the files in site/guide_own. Both are optional: without them nothing changes.
                   Writes: docs/guide_own (a copy of site/guide_own for GitHub Pages). The list is backed up.
                   Service worker 1.1: it leaves video range requests alone, so clips play on iPhones.
  2.29 2026-12-08  Our own photos on Explore places (Matt sent the first nine from his phone: Ferry Reach and the
                   Admiralty House tunnel). A place can now carry several pictures: its sheet shows them in a row
                   you swipe, each with its caption, own photos first and the Wikimedia one after (or the other
                   way round when the place asks for it). The On this day card uses a place's own photo when it
                   has one. Own photos are credited "Photo: De Rock".
                   Depends on: events/data/own_photos.json (which photo goes on which place, with captions) and
                   the picture files in site/places. Both are optional: without them nothing changes.
                   Writes: docs/places (a copy of site/places for GitHub Pages). The list is also backed up.
  2.28 2026-12-06  First part of the "make it pop" build (Matt: "I want all of this, let's do a major build").
                   Touch: buttons and cards press in when tapped, a place's card slides up as it opens, and a tab
                   fades in. All short (under a third of a second) and off when the phone asks for less motion.
                   Icons: the nine Today tiles use drawn line icons in place of emoji.
                   Island of lights: Explore opens on a picture of every place as a glowing dot, coloured by its
                   group, so the shape of Bermuda and its reefs appears. Tap it for the full map.
                   Voice: the living picture's headline now says the most pressing thing: the last ferry when it
                   is within 30 minutes, then sunset or sunrise within 30 minutes, otherwise the tide.
                   Pictures: the day's history card shows its place's photo when one is saved (few are yet).
                   A light buzz on a quiz answer and on marking a place visited (Android phones; iPhones do not
                   allow web pages to vibrate). Taps on the island picture count as xgroup/island.
  2.27 2026-12-06  The day's history card moves up to sit straight under the living picture. A design review found
                   it about 1,800 px down the Today tab, under the tiles and the events list, which is the likely
                   reason it was "shown" 15 times and tapped 0. "Shown" (otd-lead) was counted when the page
                   loaded; it is now counted only when the card is really on screen, so the numbers mean what
                   they say (expect "shown" to read lower from today). Also: the High and Low labels on the tide
                   post sit on dark pills so they can be read over sky or sea (white on teal failed contrast).
  2.26 2026-12-06  "Right now in Bermuda": a living picture at the top of the Today tab (Matt: "make the wow factor of
                   the app"; he saw the mock up and said go). The sea sits at the real tide height and rolls, the
                   sun sits where it is on its path (a moon and stars after dark), and a ferry crosses while the
                   Blue Route is running. The headline says what the tide is doing and when it turns. Three
                   buttons under it give daylight left, the next ferry from Hamilton and the research ship, and
                   open Weather, Bus and ferry, and Ocean. It redraws each minute. Motion stops for anyone whose
                   phone asks for reduced motion. Taps are counted as live/sun, live/ferry, live/ship.
                   Depends on: weather-data (tides, days), ferry-data and ae-data, all already on the page.
  2.25 2026-12-06  Explore opens on five groups, not 26 kinds (Matt: "group the explorer"). Tap a group to see its
                   kinds, then a kind as before. Nothing was removed: it is one more tap, with a way back at the
                   top. A kind that is in no group shows under "More". The groups are EXPLORE_GROUPS in the page
                   script. Group taps are counted as xgroup.
  2.24 2026-12-06  The share pages of places that were taken down are now removed (RETIRED_PLACES), starting with
                   the eleven People cards made from bermudabiographies.bm (Matt: "take the bios down").
  2.23 2026-12-06  Usage report (Matt's ask: have the results sent to him). Once a day on a collecting run, or
                   with --usage, this run calls usage.py (new), which reads the week's counts from GoatCounter
                   and writes usage_report.txt in plain words, with a copy in OneDrive. Nothing on the page
                   changed. It needs a GOATCOUNTER_TOKEN line in .env; without one it says so and moves on.
  2.22 2026-12-04  On this day (Matt: it is all about clicks and keeping people's interest). Every entry in
                   onthisday.json can carry "r", a rating from 1 to 5 where 5 is the best and ticks every box, and
                   "h", a short headline. The Today card now leads with the best rated event of the day, headline
                   first, and folds the rest under a "More from this day" button. With nothing on the day it
                   shows the best rated event within a week. Nothing is deleted: a dull entry is rated 1 and
                   never leads. Usage counts: which entry led, taps on Read the story, More and the timeline.
  2.21 2026-12-04  On the water moved to Ocean (Matt: it belongs there). Ocean has an On the water button, and the
                   five cards (jet skis, parasailing, glass bottom boats, rentals, fishing charters) are shown
                   there in full. The kind is no longer listed among the Explore kinds; search still finds it.
  2.20 2026-12-04  Explore: seven new kinds, added after comparing De Rock with the travel guides (Matt's ask):
                   Taste of de rock, How things work here, Landmarks and churches, Pubs and nightlife, On the
                   water, Made in Bermuda and Best for. 51 cards in events/data/explore.json, each with its own
                   colour here. Landmarks also count for History near me. Nothing else in the code changed.
  2.19 2026-12-04  New name (Matt's decision): the app is now called De Rock. Changed where people see it: the
                   page title ("De Rock: the Bermuda everything app"), the header, the home screen name in the
                   manifest, the share text and link previews, the GoatCounter page label, and the wording
                   that said "the Hub". Not changed: the web address, the GitHub repository, the folder, the
                   scheduled task and the file headers, so every link already shared keeps working.
  2.18 2026-11-29  Street game: the small streets are drawn thicker and brighter. On Matt's phone the main roads
                   stood out and the lanes were hard to see.
  2.17 2026-11-29  Usage counts (Matt's ask): the website can now count visits and what people open, through
                   GoatCounter (no cookies, nothing that names a person). It is off until the site code is typed
                   into events/data/analytics.json as "goatcounter". Counted: each visit and where it landed, tab
                   and page opens, home tiles, the brief's links, sports, Explore kinds and places, the Share,
                   Search and Report buttons, and whole Hub searches that found nothing. Only the github.io
                   website counts: the laptop copy and the Claude artifact never do. Open the site once with
                   ?notrack=1 on the address to leave a phone out of the counts (?notrack=0 puts it back).
  2.16 2026-11-29  Street game (Matt's idea): a card under the Daily quiz on Today. One parish a day, five streets,
                   tap where each one is on a map with no names, points for how near you were, a score to share
                   and practice rounds that bring back the streets you missed. After a round there is a coast
                   round too: five named bays, points, islands and rocks. The map comes from OpenStreetMap
                   through streets.py (new), which this run calls when events/data/streets.json is missing or 90
                   days old, or with --streets. The build writes one small file per parish to site/streets and
                   copies them to docs/streets. The card shows for everyone only once streets.json says
                   "checked": true (add ?streets=1 to the address to try it before that).
                   Also: a build no longer fails to reach GitHub because of a lock file a stopped git left
                   behind (.git/index.lock). One older than 15 minutes is removed before the commit. Every
                   build from the evening of 26 Nov to 29 Nov was kept off the website by one.
  2.15 2026-11-26  Open late: a place whose hours could not be found can carry a "say" line in island.json. It is
                   listed with that line and is never counted as open now (first use: the Jor-Jay's food truck).
  2.14 2026-11-26  Open late now covers late food, gas stations and groceries as well as health (Matt's ask), with
                   a button for each. 24 places added to events/data/island.json with the source of each. Hours
                   that run past midnight are understood (a closing time at or before the opening time is the
                   next morning). Open now is in order of who stays open longest, and each line says what kind
                   of place it is.
  2.13 2026-11-26  Open late no longer scrolls you down the Today tab (Matt's ask). The tile opens its own card
                   over the page, with buttons at the top: Open now, Pharmacies, Urgent care, Emergency. It
                   opens on Open now. The old Open late card is gone from "More for today". The card reuses the
                   timeline's pop up (tldlg) and is opened with window.hubHelp().
  2.12 2026-11-26  New app icon (Matt picked it): the striped sunset with a palm in silhouette. While an occasion
                   with the "lights" look is on (Christmas), the palm has coloured lights up its trunk. The two
                   pictures are kept in the icons folder (icon.png and icon-lights.png, 1024 pixels square) and
                   the build makes the three sizes from whichever applies. Without those files it draws the old
                   icon as before.
  2.11 2026-11-26  Share opens the Hub's own short menu first (Matt: WhatsApp was buried in the phone's list
                   behind apps that are not for messages). Four choices: WhatsApp, Text message, Copy link and
                   More, which opens the phone's full share sheet. The planner's event card uses the same menu
                   (planner template 1.4). The header Share button uses it too.
  2.10 2026-11-26  Share one thing (Matt's ask): an Explore place sheet and a planner event card each have a Share
                   button that opens the phone's share sheet (WhatsApp, Messages and so on) with a line of text
                   and a link. The link is a small page the build writes for each place and event (site/s/, copied
                   to docs/s/) that carries its own title and description for the message preview and then opens
                   the Hub on that item (?place=<id> or ?event=<key> on the address). The planner side is in
                   events/template/planner.html 1.3. Old share pages are kept so a link sent last month still opens.
  2.9  2026-11-25  The houses on the Weather page dress for Christmas (Matt asked why they did not). While an
                   occasion with the "lights" look is on (season-data, the same dates as the header lights), or
                   with ?season=xmas on the address, each cottage gets coloured lights along its roof, the front
                   row gets a wreath on the door, and the middle palm gets lights up its trunk. The lights glow
                   after dark and in the rain. The weather still shows through as before.
  2.8  2026-11-25  Weather: three buttons at the top (Now, The week, More) show one part of the page at a time
                   (Matt's ask, to end the long scroll). Now holds the houses, the radar, today and tonight and
                   the next 24 hours. The week holds the week ahead and the dials. More holds the boat card,
                   Rain for the tank, Tropics, Storms Bermuda remembers, the cameras and the links. The page
                   always opens on Now. Warnings stay in view on all three.
  2.7  2026-11-25  Weather warnings (Matt: a Small Craft Warning showed twice and was too prominent for people
                   who are not boating). A warning listed twice by the forecast now shows once, on every page.
                   On the Weather page a Small Craft Warning is no longer a yellow banner at the top: it is one
                   line in the "Heading out on the water?" card at the bottom. Every other warning (gale, storm,
                   hurricane, thunderstorm) keeps the banner. The Ocean page still shows them all at the top.
  2.6  2026-11-25  Explore, Places: the older "Near me" button beside the search box is gone (Matt's call). The
                   two near me buttons at the top of the page do the job.
  2.5  2026-11-24  "What is near me?" and "History near me" left the Today tab (Matt did not like them stacked
                   there). They now sit side by side at the top of Explore, Places, above the kinds of place,
                   with their list underneath. They work the same way as before.
  2.4  2026-11-24  A calmer Today tab (Matt asked if the front page was getting busy and said yes to three
                   changes). One search: the Search button in the header is hidden while Today is open, since
                   the search bar is right there. The occasion card (Christmas) shows the next one thing on, not
                   three. Three cards in view, not seven: On today, one history card (On this day when something
                   happened on this date, otherwise Did you know) and the Daily quiz. A card joins them only on
                   a day it matters: Power when there is a cut, Roads when a notice is dated today, the public
                   holiday on the day and the day before. Everything else is under "More for today".
  2.3  2026-11-24  Ocean: a row of buttons at the top (Ships, Boat day, Beaches, Tides, Science, All) shows one part
                   of the page at a time, so there is far less scrolling (Matt's ask). It opens on Ships and the
                   phone remembers the last pick (key hub-oc). A button with nothing behind it is hidden. Weather
                   warnings stay in view whichever button is picked. The wind sports card moved up beside the
                   boat day, ahead of the tides.
  2.2  2026-11-24  Today brief: the full stop after a phrase stays with it and no longer drops onto a line of
                   its own (seen on Matt's iPhone after "5 or more things on today"). Occasions: two listings
                   of one event also count as the same when the venue of one is named in the title of the
                   other (the UberVida Ugly Sweater party on 18 Dec and the Christmas Eve mini cruise).
  2.1  2026-11-24  The header sits 12px lower. On Matt's iPhone the top row (the name, the date and Share) fell
                   inside the soft blur the phone draws under its status bar.
  2.0  2026-11-24  The next number after 1.99, not a rewrite. Occasion list made easier to read (Matt found
                   Christmas a little overwhelming). The same thing on several days (Tea with Santa every
                   weekend, a camp that runs all week) is one line that carries its days. The list is in
                   folding groups, one for each week (This week, Next week, then the dates), the first open.
                   The main dates sit in their week, marked, and open to show their note and source. Up to 80
                   planner events are listed, not 60.
  1.99 2026-11-24  One Close button, the same pill in the top right, on every card that opens over the page:
                   Explore sheets, the timeline, the occasion list, the Report form and the search panel (class
                   hubx). The occasion list and the Report form lose their Close and Cancel at the bottom.
                   The planner's event card gets the same button in events/template/planner.html 1.2.
  1.98 2026-11-24  Occasions: the card on Today now leads with the next three things on, main dates and planner
                   events together, instead of always the first three main dates. Planner events listed twice
                   under two names (same day, same time, names and venues that share words) are shown once.
  1.97 2026-11-24  Occasions: the planner events found for an occasion are put in date order and days already
                   gone are dropped before the list is cut to 60. Before, the cut came first, in the planner's
                   own order, so events late in a long occasion (Christmas Eve onwards) could be lost.
  1.96 2026-11-24  Occasions. events/data/seasons.json (kept by hand) lists occasions with their dates, a look for
                   the header and the main events. While one is on, the emblem beside the name is a button and
                   Today has a card: both open a list of the main dates plus every planner event that matches
                   the occasion's words. Two to start: Christmas (December) and whale season (March and April).
                   This replaces the fixed December and January to March looks of 1.95.
  1.95 2026-11-24  Seasonal trim on the Hub header. In December a string of coloured lights and a tree beside the
                   name. From January to March a pale winter line and a whale, for whale season. Other months
                   are unchanged, and the dusk colours stay all year. The month is read on Bermuda time.
  1.94 2026-11-24  Daily quiz: a second list of easier questions for children ("kids" in events/data/quiz.json).
                   A link on the card switches between the two, the choice is remembered on the phone, and
                   each list keeps its own answer and run of days.
  1.93 2026-11-24  Today: a "Daily quiz" card, one question a day from events/data/quiz.json (kept by hand), with
                   the answer, a line of why and a count of days in a row kept on the phone. The On this day
                   card has a "See the whole timeline" button: every dated event, oldest first, by century,
                   with the story buttons. "History near me" beside "What is near me" lists the forts, ruins,
                   houses, cemeteries, kilns and monuments within a kilometre, with a line of each story.
                   Explore: a new kind, People (the National Heroes), with its own colour.
  1.92 2026-11-24  Story walks: a route in events/data/explore.json can name the Island stories card it follows
                   (the "story" field). The route is then labelled "Story walk" and its sheet has a "Read the
                   story" button that opens that card. Three walks use it.
  1.91 2026-11-24  A "Report" button in the header opens a short form (what went wrong, and an optional name or
                   email). The page in view, the last card tapped, the build and the phone type go with it. The
                   Hub also sends its own script errors, three a day per phone at most. Both go to a private
                   Google Sheet through the web address in events/data/feedback.json (see feedback_script.gs
                   for the setup). With no address there, the button and the error reports are left out.
                   A "Fixed lately" line on the Today tab reads the "fixed" list in the same file.
  1.90 2026-11-24  On this day: an event can name the Explore card that tells its story (the "id" field in
                   onthisday.json), and the Today card then shows a "Read the story" button that opens it.
  1.89 2026-11-24  Explore: a new group, Island stories (street names, the St George's alleys, hurricanes), with
                   its own colour. Today: an "On this day" card reads events/data/onthisday.json (kept by hand)
                   and shows when a dated event falls today or within a week of today.
  1.88 2026-11-24  Explore opens on the kinds of place, one tile each with its count, instead of every pin at
                   once. Picking a kind brings up the map and the cards for that kind only. Search and Near me
                   still work from the first screen, "Everything" is one of the tiles, and "All kinds" goes back.
  1.87 2026-11-24  Yoga now uses the same timetable layout as Gyms, CrossFit and Dance: day buttons first, then
                   a button per studio, the time in its own column, and a fact card per studio.
  1.86 2026-11-24  Home screen: "Your shortcuts" shows the six pages, sports and places you open most, counted
                   on this phone only (nothing is sent anywhere, and Clear wipes it). Sports: the row of
                   fifteen buttons is now three groups (On the water, On land, Fitness and classes) with the
                   sports of the chosen group underneath.
  1.85 2026-11-24  Sports: a sport in events/data/clubsports.json can now carry "classes" and "venues". It is
                   then drawn as a timetable: pick a day, pick a gym, and the classes are listed in time order,
                   with one fact card per gym underneath. Dance, CrossFit and Gyms use it. Power card: the
                   build checks whether BELCO allows its outage map to be shown inside another page, and the
                   website shows the live map in the card when it does.
  1.84 2026-11-24  Today tab is now a home screen. At the top: a search bar, one short brief for the day whose
                   phrases are links, a grid of nine tiles for the main places in the Hub, and "What is near
                   me", which lists the closest Explore places by distance. Five cards stay in view and the
                   rest fold into "More for today". The website now works with no signal: site/sw.js (written
                   by write_share_files) keeps the last copy on the phone. Roads card: letters and opinion
                   pieces from The Royal Gazette are left out.
  1.83 2026-11-24  Today tab: an "Open late and urgent care" card (pharmacy hours, the urgent care centre and the
                   emergency department, with what is open right now) and a "School holidays" card (the next
                   break, the term dates and holiday camps). Both read events/data/island.json. Roads card: a
                   second source, The Royal Gazette roadworks page, is read beside Bernews. Sports: Dance,
                   CrossFit and Gyms and classes are new sections in events/data/clubsports.json (no code change).
  1.82 2026-11-23  Power card: the BELCO pages are now read with Windows' own certificate checking (the
                   truststore module, which pip carries), because Python's check refused BELCO's certificate
                   chain. Checking stays on. If the module is missing the card says it could not read the map.
  1.81 2026-11-23  Credit line changed in every file of the project: the Hub is a personal project and no longer
                   carries a company name. Web requests now identify themselves by the project address only.
  1.80 2026-11-23  Turtle sightings: tap the map to place the pin, so a sighting can be logged from anywhere and
                   without sharing your location. "Use where I am now" is still offered. Before this the log
                   only worked from the spot, with location allowed, and its messages were easy to miss.
  1.79 2026-11-23  Today tab: Roads and Power cards. notices_collect reads road and lane closure notices as
                   Bernews reports them (titles, dates and links only) and what the BELCO outage pages
                   showed at build time, saved as events/data/notices.json. The power card always links
                   to the live BELCO map, because the Hub's copy is only as fresh as the last build.
  1.78 2026-11-23  Explore: a new group, Art, writers and music, with its own pin colour.
  1.77 2026-11-23  Today tab: a "Did you know" card at the top shows one Bermuda story a day, taken from the
                   Explore places that carry a fact line in explore.json. One tap opens the full card, and
                   "Another one" steps to the next.
  1.76 2026-11-23  Atlantic Explorer: two schedule labels now have plain names (Pedrosa is the Oceanic Flux
                   Program, NOPP2-GIW is the Global Internal Waves study).
  1.75 2026-11-23  BIOS news: bios_collect reads the headlines of the BIOS newsletter feed (Currents) once a day
                   and checks the BIOS events page, saved as events/data/bios_news.json. Ocean has a
                   "Science from BIOS" card and the BIOS card in Explore lists the latest headlines.
                   Only titles, dates and links are kept, never the articles themselves.
  1.74 2026-11-23  R/V Atlantic Explorer: ae_collect reads the BIOS cruise schedule (a calendar grid in a PDF) once
                   a day and saves it as events/data/atlantic_explorer.json. Ocean has a card saying where she
                   is scheduled to be today and what comes next, Today has a short line, and her Explore
                   card lists the coming sailings. Needs pdfplumber; without it the saved copy is kept.
  1.73 2026-11-23  Explore: a new group, Playgrounds and rainy days, with its own pin colour.
                   Today tab: two daily life cards. Trash and recycling (pick your area once, then it shows your
                   next trash day, the next recycling day and a flag when a holiday falls that week) and Next
                   public holiday. Both come from the hand kept events/data/island.json (island_doc).
  1.72 2026-11-23  The build log now records the size of the saved GitHub history after each push (repo_size),
                   with a warning from 500 MB, so growth is visible well before the recommended 1 GB.
  1.71 2026-11-23  Field guide: the month view now names what the group holds in other months (so Mammals and
                   whales no longer looks whale free in November), with a note on the humpback season and a
                   Show all year link.
  1.70 2026-11-23  Bus & ferry: a folded history of Bermuda's ferries below the timetable, from the "history"
                   list in events/data/ferries.json.
  1.69 2026-11-23  Weather: a new card, Storms Bermuda remembers, folded by century, from the hand kept file
                   events/data/hurricanes.json (storms_doc, embedded as storms-data).
  1.68 2026-11-23  Golf: every course has its own button. Choosing one shows its facts (par, yards, course rating,
                   slope, designer, year, green fee), the signature hole, the full scorecard hole by hole, every
                   tee with rating and slope, and a satellite map of the course (website only). A sport in
                   clubsports.json may now carry a "courses" list.
  1.67 2026-11-23  Explore: a new group, Lime kilns, with its own pin colour. The group and its places come from
                   events/data/explore.json as before.
  1.66 2026-11-23  Place sheets: a Close button now stays in view at the top right however far you scroll, and an
                   open Deep dive carries a Back to the summary button that stays in view too.
                   Explore tab: the Field guide is now its own button in the header row, and the row reads Places,
                   Field guide, Ocean, Bus & ferry (Bus & ferry moved to the end). The old Places and Field guide
                   switch inside the page is hidden and driven from the header. New address ending #guide.
  1.65 2026-11-23  Sports: Golf added (courses under Where to play, the association, the year's tournaments) and
                   Sailing widened to all the clubs, Wednesday Night Racing, the fitted dinghy season and the
                   Comet race. A sport in clubsports.json may now carry a "places" list. New retire() step
                   deletes the files named in RETIRED_FILES (the two superyacht data files) so they leave the
                   folder and the repo.
  1.64 2026-11-23  Sports: five new sections, Running, Cycling, Triathlon, Sailing and Power boats, all drawn by
                   one block from events/data/clubsports.json (kept by hand, with a review date): who runs each
                   sport, the weekly sessions, the races coming up and the usual calendar. A sport section can now
                   add itself to the switch from its data (hubSportAdd), and each has its own address ending
                   (#running, #cycling, #triathlon, #sailing, #powerboats). Search covers them.
  1.63 2026-11-23  Explore: a new group, "Islands" (its entries live in events/data/explore.json; this file gains
                   the map colour). A place can also belong to a second group through "also", so a fort that
                   stands on an island shows under Islands as well as Forts. Place sheets show a "Camping"
                   section when a place has one ("camp").
  1.62 2026-11-23  Explore place sheets show two new fields when a place has them: "What went wrong" (cause) and
                   "Lives lost" (lost). They are used by the wrecks in events/data/explore.json, which now holds
                   26 wrecks, 20 of them at the positions the Government publishes for its open shipwrecks.
  1.61 2026-11-23  Layout: five main tabs along the bottom of the screen in place of nine in a strip at the top:
                   Today, What's on (Events, Sports), Shop & eat (Deals, List), Weather, and Explore (Places,
                   Bus & ferry, Ocean). The row of buttons in the header now shows only the pages of the tab in
                   view. Every old address ending (#transit, #pickleball and the rest) still opens its page.
  1.60 2026-11-23  Superyachts removed: the Ocean card, its search entries, superyachts_collect and
                   superyachts_doc are gone (no free source shows which yachts are in port, so the card had
                   little use). The two data files stay in events/data but nothing reads them. The List: on
                   the website each phone now keeps its own private list in the browser; the Claude artifact
                   keeps the shared list. In both, an item that matches one of this week's grocery specials
                   shows the cheapest special whose name contains it, marked as a possible match.
  1.59 2026-11-22  Snorkel and Scuba each have a map: snorkel spots coloured by the call for the chosen day, wrecks
                   and dive operators on the scuba map. Tapping a wreck or a snorkel spot opens its own sheet in
                   place (the Explore sheet, with Deep dive) and no longer jumps to the Explore tab. New
                   photos_collect (--photos, or every 30 days): finds a reusable photo for Field guide species
                   that have none (other iNaturalist photos, then the Wikipedia picture) and for Explore places
                   (Wikimedia Commons), and saves the credit and licence with each. Writes
                   events/data/explore_photos.json and events/data/photos_report.json. Place sheets show the
                   photo and its credit on the website copy. A place photo is taken only when the file's own
                   name names the place, and maps, stamps and drawings are skipped.
                   (Island Eats in short pages with food buttons is in deals/template.html 1.2.)
  1.58 2026-11-22  Bus and ferry: rebuilt around "Where to?". Pick a start and an end (a stop, a ferry dock, a
                   beach or fort from Explore, or your own location) and it gives the next departures, the ride
                   time and where to get off, with one change of bus when nothing runs direct, and ferries from
                   the typed in schedule. A map shows every stop (tap one to start or end there) and draws the
                   chosen ride. The full timetable is folded away underneath. transit_doc now passes the ferry
                   dock positions to the page. Pickleball: a button per venue plus "All venues" narrows the
                   sessions, events and details to one place. Leaflet is now loaded once and shared by the maps.
                   (Deals: section buttons, compact specials and a narrow Head to head are in deals/template.html 1.2.)
  1.57 2026-11-22  Fix: the Explore map felt frozen on a phone. Its edges were pinned so tightly to Bermuda that
                   at the opening zoom there was no room to slide up or down, and a finger on the map could not
                   scroll the page either. The edges now sit well out to sea, the pull back at the edge is
                   gentle, and the map opens fitted to the island on any screen size.
  1.56 2026-11-22  Explore: two new groups, "Bermuda Triangle" and "Haunted Bermuda", each with a guide and
                   pinned places. The entries live in events/data/explore.json. This file only gains their
                   two map colours. Yoga: a row of buttons, one per studio or hotel plus "All studios",
                   narrows the classes, the special sessions and the directory to that one place.
                   (The planner's Today button and folded past days are in events/template/planner.html 1.1.)
  1.55 2026-11-22  Sports: Snorkel and Scuba sections. Snorkel is beaches you can swim out from, ranked each day
                   by whether the wind blows onto them; scuba is boat diving, with the operators, the wrecks
                   and a weather call. Both are kept by hand in events/data/dive.json and reuse the beaches
                   and wrecks already in Explore. Explore: two new groups, "Science and conservation" and
                   "Lionfish", and a place can now carry its own headed sections ("sections" in explore.json).
                   The addresses ending #snorkel and #scuba open those sections. Search covers all of it.
  1.54 2026-11-22  Whole Hub search: a Search button in the header opens one box that looks across events,
                   grocery specials, everyday prices, restaurants and menu items, shops, Explore places, the
                   Field guide, bus stops and routes, ferries, pickleball, yoga, ships and superyachts. Tapping
                   a result opens the right tab and fills in that tab's own search box where it has one.
                   Superyachts: the news list is headed "Notable visits in the news", since the stories are
                   occasional and can be months old.
  1.53 2026-11-22  Ocean: a Superyachts card. Recent visits come from the Bernews super yacht stories, read once
                   a day by superyachts_collect into events/data/superyachts_news.json (or on demand with
                   --yachts). Where they berth, the size each berth takes and the season are kept by hand in
                   events/data/superyachts.json. No free source lists the yachts in port right now, so the card
                   links to the VesselFinder port pages for Hamilton and St George's.
  1.52 2026-11-22  Yoga: the timetables of Shamana Circle and Salt Yoga are now read by the laptop. Both studios
                   book through TeamUp, whose public data service lists every class. yoga_collect asks it for
                   the next eight days and saves the classes in events/data/yoga_live.json. It runs once a day
                   with the normal run, or on demand with --yoga, and a failure keeps the copy already saved.
                   The page shows these classes by date beside the hand kept weekly ones.
  1.51 2026-11-22  Ocean: tap a ship in "Due in port this week" for a small panel: what it is, when it was built
                   and how long it is (where looked up), what the schedule called it, and links that open the
                   ship on VesselFinder and MarineTraffic to see where it is now. A test showed AISStream has no
                   receiver within range of Bermuda, so live positions stay with those two sites. Ships looked
                   up by hand are in SHIP_INFO with their IMO numbers, which makes the link exact; any other
                   ship gets a search by name. The saved file moves to format 3.
  1.50 2026-11-22  Explore: tattoo studios get their own colour on the map and cards. The five studios themselves
                   are in events/data/explore.json under a new kind, "Tattoo studios".
  1.49 2026-11-22  Sports: a Yoga section. Pick a day to see every class across the studios and hotels whose
                   timetables could be read, then special sessions coming up, then a directory of every studio
                   and hotel with a link to its own schedule. Kept by hand in events/data/yoga.json with a
                   review_after date. Today gets a Yoga card, and the address ending #yoga opens the section.
                   The Sports switch is now its own small piece of code: each sport turns its button on once
                   its data has loaded.
  1.48 2026-11-22  Sports: a Pickleball section beside Wind sports, picked with a switch at the top of the tab. It
                   shows a call on outdoor play for today and the next four days (hour by hour wind and chance
                   of rain, from the saved forecast), the regular drop in sessions for the week ahead, what is
                   coming up, every place to play with a Public, Indoor or Members filter, and how to join or
                   find a coach. The details are kept by hand in events/data/pickleball.json, read from the
                   Pickleball Association of Bermuda website, with a review_after date like the ferries. Today
                   gets a Pickleball card. The address ending #pickleball opens the section directly.
  1.47 2026-11-22  Ship list tidy. The schedule story sometimes gives a ship by a short form of its name and
                   uses port jargon for its type, so three small tables kept by hand now put those into plain
                   words. SHIP_NAMES: "CCL Eclipse" reads "Celebrity Eclipse". SHIP_KNOWN: a ship whose type
                   and usual cargo have been looked up shows that (Cartagena is a general cargo ship, Grit
                   Cement IV a cement ship). SHIP_KINDS: any other "discharge ship" reads "bulk cargo ship".
                   The wording the story used is kept beside each one in events/data/ships.json ("said_name",
                   "said_kind"). The saved file carries a format number (SHIPS_V) and is read again whenever
                   that number changes.
  1.46 2026-11-22  Bus & ferry: "Next bus at a stop". Type part of a stop name, or on the website tap Near me, and
                   the page lists the closest stops with the next buses through each one, worked out from the
                   stop patterns and running times saved in 1.45.
  1.45 2026-11-22  The timetable reader now keeps every bus stop and the time each bus reaches it, stored
                   compactly (each distinct run of stops once, each distinct set of running times once), so the
                   page can show the next buses at a stop. The saved file carries a format number (TRANSIT_V) and
                   is read again whenever that number changes.
  1.44 2026-11-22  Ferries on the Bus & ferry tab: the winter schedule in force from 2 Nov 2026, kept by hand in
                   events/data/ferries.json because the official feed still holds the summer one. Each route
                   shows its table for the chosen day (weekday, or weekend and public holiday), the next ferry
                   from Hamilton, and Today names the next ferry too. The build log warns once the file passes
                   its review_after date, and the page then says the times may be out of date.
  1.43 2026-11-22  A "Bus & ferry" tab: every bus route with its next departures and the full day, for today and
                   the six days after, from the saved timetable feed (transit_doc picks the services that run on
                   each date, holidays included). Today gets a "Next buses from Hamilton" card. Where the feed
                   has let a timetable run out (its Sunday buses stop on 1 Nov), the last one published is shown
                   with a warning. Ferry times are not shown: the feed still holds the summer ferry timetable.
  1.42 2026-11-22  Bus and ferry timetables: transit_collect reads the official Bermuda bus and ferry feed (the
                   standard GTFS zip the Department of Public Transportation publishes through Trillium) and
                   saves every departure in events/data/transit.json. Runs once a week with the normal run, when
                   the saved feed has run out, or on demand with --transit. Nothing is shown on the page yet.
  1.41 2026-11-22  Ocean: a "Best beaches" card. Each beach in events/data/explore.json now carries the compass
                   bearing it faces ("faces") and whether a cove shelters it ("cove"). The page sets the saved
                   hourly wind against that bearing to say where the water should be calmest for the rest of
                   today, or tomorrow once the sun is down. Tap a beach to open its Explore sheet.
  1.40 2026-11-22  Ocean: a card of the ships due in port this week (cruise ships, container ships and the rest),
                   read by ships_collect from the Department of Marine and Ports weekly schedule as Bernews
                   publishes it each Saturday, and saved in events/data/ships.json. Runs once a day with the
                   morning run, or on demand with --ships. Today: a wind sports card with the day's call.
  1.39 2026-11-22  Made for sharing. A Share button in the header sends the website link for the tab you are on
                   (or copies it). The site now has a home screen icon and name (site/manifest.webmanifest and
                   three icon pictures, drawn by write_share_files with Pillow), a link preview title and
                   description for messages, and a one time tip on phones showing how to add it to the home
                   screen. Depends on: Pillow for the icons; without it the icons are skipped and all else works.
  1.38 2026-11-22  An Ocean tab. The live ship map moves there from the Weather map panel and sits at the top, with
                   the boat day planner, the sea state, the marine forecast and the tides under it. Weather keeps
                   the sky: radar, Windy, the forecast, the dials, the week and the tank. Sports stays separate.
  1.37 2026-11-22  Explore: half-day routes. Eight outings built from places already in the guide (explore.json
                   "routes": a name, how to get around, how long to allow and the stops in order). Each route
                   opens a sheet with the stops numbered, the distance between them, a tick for the ones you have
                   been to, the whole route in Google Maps, and a line drawn on the Hub's own map.
  1.36 2026-11-22  Sports tab: one wind sports view instead of a Kite, Wing foil and Windsurf switch, since the three
                   said nearly the same thing. A light wind day is now called out as a foil day.
  1.35 2026-11-22  A Sports tab, starting with wind sports: kite, wing foil and windsurf. For today and the next four
                   days it shows the daylight wind hour by hour, the best window, a rough kite size, and which
                   Bermuda spots work in that wind direction, with what the water is like and what to watch for.
                   Uses the hourly wind already in weather.json, so it needs nothing new from the morning run.
                   Spot directions and notes follow the Bermuda Kitesurfing community spot guide.
  1.34 2026-11-22  Explore: a Near me button beside the search box sorts the places by how far they are from you,
                   shows the distance on each card and puts a dot for you on the map (website copy only, since
                   the artifact cannot ask for a location). Read it to me on every place sheet and every Field
                   guide sheet reads the story aloud with the phone's own voice; tap again to stop.
  1.33 2026-11-22  One dusk look across the whole Hub. What's on and Deals get the Weather and Explore colours (dark
                   navy, teal, pink), the Outfit font and rounded cards through DUSK_SKIN, a style block added to
                   each page as it is embedded in hub.html; their own templates under events and deals are not
                   changed. The header, the tab bar and the List tab use the same colours. Clear all on the
                   List now asks with a second tap, because the artifact ignores the browser's confirm box.
  1.32 2026-11-22  The Field guide is saved into the Hub. The morning run asks iNaturalist once for each group (all
                   year, this month, only in Bermuda, native, introduced), keeps each species' description,
                   conservation status and latest sightings in events/data/fieldguide.json, and keeps a small copy
                   of each shared photo in site/guide. The page reads that saved copy, so the Field guide opens
                   instantly and also works in the Claude artifact. Run with --guide to refresh it on demand.
                   The site/guide photos are copied to docs/guide for GitHub Pages.
  1.31 2026-11-22  A Today tab that opens first: the weather in a few lines, the boat verdict, what is on today and
                   tomorrow, the best buys and somewhere to go. Boat day on the Weather tab: the daytime wind for
                   today and tomorrow with the anchorages that sit out of it. Explore: badges for finishing sets,
                   and trails with their length and time.
  1.30 2026-11-22  Ships view: MarineTraffic is now the default source (more vessels, and a satellite layer on the
                   map itself), with VesselFinder as the alternative.
  1.29 2026-11-22  Turtles stand alone: our own sighting log (a pin with date and time, kept on the device, photo
                   optional) replaces the links to the outside turtle app; the hotline stays. On the artifact copy
                   the Field guide and Deep dive say plainly that they need the website instead of failing.
  1.28 2026-11-22  Weather map panel: a Ships view beside Radar and Windy, with live ship positions around Bermuda
                   from VesselFinder (around the island, or zoomed out to ships on the way).
  1.27 2026-11-22  Explore: Bermuda National Trust places (museums, protected houses, reserves, cemeteries) with a
                   National Trust filter, and a sea turtle card in the Field guide (report a sighting, follow
                   tagged turtles, the hotline for a turtle in trouble).
  1.26 2026-11-22  Explore title is plain bold, without the script or the glow.
  1.25 2026-11-22  Explore: a Field guide beside Places. Birds, fish, mammals and whales, lizards and turtles, snails,
                   insects, plants and trees, corals and fungi recorded in Bermuda, by this month or all year, with
                   only in Bermuda, native and introduced filters, photos, a summary, latest sightings, a deep
                   dive and a tick for the ones you have seen. Live from iNaturalist. Parks and reserves added to
                   Places. Weather: the hourly wind arrows now point the way the wind blows, matching the dial.
  1.24 2026-11-22  Explore: tag street art with a photo. Tag a mosaic takes a photo, then drops a pin where you are
                   standing; any place can also have a photo added, changed or removed from its sheet. Photos are
                   shrunk and kept on the device.
  1.23 2026-11-22  Explore: a Deep dive button on every place brings the full Wikipedia article (or articles) for
                   it onto the page, with headings, minus the reference lists. Titles are set per place in
                   explore.json (wiki); places with no article of their own get their parish or area.
  1.22 2026-11-22  Explore map background fixed: the CARTO map now demands an account key, so it uses OpenStreetMap
                   streets (darkened to suit the page) with a Map / Satellite switch to Esri satellite pictures.
  1.21 2026-11-22  Explore tab rebuilt: an interactive map of the island (GitHub Pages copy) with a coloured pin for
                   each place, filters, a search box, and a story sheet that opens on the page when you tap a pin or
                   a card. The sheet has room for who built it, who has been there, what is only here and other
                   facts (built, visitors, unique, tidbits in explore.json). Same dusk look as the Weather tab.
                   The hunt: tick off places you have been and Invader mosaics you have found, with a tally, and pin
                   mosaics of your own where you are standing. Kept on each device.
  1.20 2026-11-22  Toned the neon script down: section headings are plain bold again, and the headline keeps the
                   script with a much softer glow.
  1.19 2026-11-22  Rain for the tank uses Bermuda's own figures: Imperial gallons, the Department of Health yield,
                   the 55.5 inch average year, the Government's tank size formula and fill to half advice, and a
                   box for your own roof size (kept on that device).
  1.18 2026-11-22  Weather tab extras: feels like and a comfort word, a line on the rain over the coming hours,
                   Go / Maybe / Skip for beach, boat, snorkel, run and laundry, dials for wind, sun, UV and moon,
                   a sea state card, the best daytime low tide for the beach, rain for the tank, the NHC tropics
                   outlook in hurricane season (GitHub Pages copy only), and links to live cameras.
  1.17 2026-11-22  Tide graph: the rise and fall at St George's across today and tomorrow against the clock, each
                   high and low labelled, with a line at the time now and whether the tide is rising or falling.
  1.16 2026-11-22  Weather scene redrawn as Harbour Road at dusk: proper Bermuda cottages (stepped hip roofs,
                   chimneys, shutters, arched doors) in two rows on a hillside, a moongate, hibiscus hedge, palms.
  1.15 2026-11-22  Weather tab restyled as a tropical neon dusk: purple to pink to orange sky, striped setting sun,
                   palm silhouettes, glowing script headings (Yellowtail, with Outfit for the rest), teal and hot
                   pink accents. The Bermuda houses with white stepped roofs stay. One palette for light and dark.
  1.14 2026-11-22  Weather tab redesign: a Bermuda scene at the top (pastel houses, white stepped roofs, the sea, a
                   sky that follows the conditions and the time of day), its own island palette in light and dark,
                   Fraunces for headings. Radar and Windy share one map panel with a Radar / Windy toggle, and the
                   radar has plus and minus buttons that step through the five views.
  1.13 2026-11-22  Live radar moved to the top of the Weather tab, straight under the headline.
  1.12 2026-11-22  Weather tab: Windy forecast map (Wind, Gusts, Rain, Waves buttons) under the live radar, on the
                   GitHub Pages copy. It is the official Windy embed, centred on Bermuda, wind in knots.
  1.11 2026-11-22  Live radar: five view buttons that step outward (Parishes, Satellite, 100 km, 250 km, 500 km),
                   each its own BWS animation. The last view picked is remembered on that device.
  1.10 2026-11-22  Weather tab: live Bermuda Weather Service radar animation (100 km) on the GitHub Pages copy. The
                   page finds the newest frames itself, so it stays current between laptop runs. The artifact
                   copy keeps the links only, because the artifact viewer blocks outside images.
                   GitHub Pages home page: docs/index.html is now a copy of hub.html, so Weather and Explore
                   have their data there (the laptop front door has none inside it).
  1.9  2026-11-22  GitHub: the built pages are copied to docs/ (the folder GitHub Pages serves) and each run
                   commits and pushes with the git that GitHub Desktop installed. A failed push is logged, never fatal.
  1.8  2026-11-21  Explore tab: forts and batteries, wrecks, abandoned sites, from events/data/explore.json
                   (filters, cards, a detail sheet; coordinates kept for the map once the site is on GitHub).
  1.7  2026-11-21  Weather tab: BWS warnings, latest conditions, headline, today and tonight, hourly strip, the
                   week, marine with seas inside and outside the reef, tides, radar links. Built from
                   events/data/weather.json.
  1.6  2026-11-21  Weather collected every morning (tidewatch weather) and the planner re-rendered daily.
  1.5  2026-11-21  List tab on the Hub: a shared grocery list (artifact db capability, both of them edit it
                   from their phones, kept across republishes) with this week's best buys per store as one
                   tap adds, tick in the aisle, clear ticked. site/index.html shows it read only.
  1.4  2026-11-21  Links inside the embedded pages are handed to the front door to open: the artifact viewer
                   lets the outer page open a new tab but not a nested frame, so ticket and venue links did
                   nothing on the published Hub.
  1.3  2026-11-16  site/hub.html: one self contained page with the planner and the deals page folded inside
                   (each as an inline frame), the file that becomes the single Bermuda Hub artifact.
  1.2  2026-11-16  Report planner step failures instead of "ok".
  1.1  2026-11-16  Nightly backup of the data that only exists on this laptop to OneDrive (BermudaHub-backup).
  1.0  2026-11-16  First release. Wraps deals/collect.py (daily) and events/ Tidewatch (Mondays and
                   Fridays), copies both pages into site/ and writes the front door site/index.html.

Usage:  python run.py            deals every day; events only on Mondays and Fridays
        python run.py --all      both, now
        python run.py --deals    deals only
        python run.py --events   events only
        python run.py --build    rebuild the pages from existing data, no collection

Dependencies: deals/ (BermudaDeals collector, its own config.json and data/), events/ (Tidewatch, its
own config.yaml and data/tidewatch.sqlite). Output: site/deals.html, site/planner.html, site/index.html.
"""
import datetime as dt
import html
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DEALS = os.path.join(ROOT, "deals")
EVENTS = os.path.join(ROOT, "events")
SITE = os.path.join(ROOT, "site")
DOCS = os.path.join(ROOT, "docs")  # what GitHub Pages serves: a copy of site/ made at the end of every run
LOG = os.path.join(ROOT, "log.txt")
EVENT_DAYS = (0, 4)  # Monday, Friday
# The dusk look for the two embedded pages. Both pages are styled through their own CSS variables, so the skin only
# has to set those variables again and round a few corners. It is added in front_door(); the templates stay as they are.
DUSK_SKIN = """<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800&display=swap">
<style id="dusk-skin">
:root:root:root{color-scheme:dark;
  --bg:#170f3a;--paper:#241552;--ink:#fdf3ff;--ink-2:#cdbbea;--line:#4b2d8a;--muted:{{MUTED}};
  --fg:#fdf3ff;--rule:#4b2d8a;--chip:#2e1a66;--save:#ff4fa3;
  --accent:#2af0d9;--accent-ink:#170f3a;--today:#ff4fa3;--past:#8f7cbd;
  --c-hallow:#ff9452;--c-arts:#c3a6ff;--c-sport:#5bdf97;--c-fest:#ff6fb0;--c-nature:#2af0d9;--c-camp:#ffc83d;--c-story:#8fb0ff;--c-water:#5db3ff;--c-build:#f79a5b;--c-sky:#b9bbff;
  --ok:#5bdf97;--warn:#ffc83d;--off:#a596c9;--shadow:0 10px 30px rgba(0,0,0,.45);
  --mp:#ff8fc0;--ld:#c3a6ff;--sm:#7fe3b0;--ml:#ffc66a;--pr:#8fc0ff;--fm:#b6e07a;--prc:#ff9a9a;
  --display:Outfit,"Segoe UI",system-ui,sans-serif;--body:Outfit,"Segoe UI",system-ui,sans-serif}
html{background:#170f3a}
body{background:linear-gradient(#170f3a,#2a1058 900px,#3d1260 2200px) #3d1260;color:#fdf3ff}
h1,h2,h3{letter-spacing:0;font-stretch:100%}
h1{font-weight:800}
.store{color:#170f3a}
.day.today .num span,.aday.today .num{color:#170f3a}
.months button[aria-pressed="true"],#leagueTabs .chip[aria-pressed="true"]{background:#2af0d9;color:#170f3a;border-color:#2af0d9}
.month,.aday,.card,table,dialog{border-radius:18px}
.note,.best .card,.deal,.pl,.others .o{border-radius:18px}
.tablewrap{border-radius:18px;overflow:hidden;overflow-x:auto}
.topsearch{background:#170f3a;border-bottom-color:#4b2d8a}
.topsearch input,input[type=search]{border-radius:14px}
.filters button{border-radius:999px}
.views{border-radius:999px}
.pl .dl{border-radius:999px}
.best .card .store{align-self:flex-start}
td.num.win,.win{color:#2af0d9}
</style>"""
FERRY_JSON = os.path.join(EVENTS, "data", "ferries.json")  # the ferry schedule in force, kept by hand
ONTHISDAY_JSON = os.path.join(EVENTS, "data", "onthisday.json")  # dated events for the On this day card, kept by hand
FEEDBACK_JSON = os.path.join(EVENTS, "data", "feedback.json")  # where bug reports are sent, and the "Fixed lately" line, kept by hand
ANALYTICS_JSON = os.path.join(EVENTS, "data", "analytics.json")  # the GoatCounter site code for usage counts, kept by hand
QUIZ_JSON = os.path.join(EVENTS, "data", "quiz.json")  # the daily quiz questions, kept by hand
STREETS_JSON = os.path.join(EVENTS, "data", "streets.json")  # the street game's map, written by streets.py
STREETS_DAYS = 90  # how old the street map may get before it is read again
SEASONS_JSON = os.path.join(EVENTS, "data", "seasons.json")  # occasions (Christmas, whale season), kept by hand
ISLAND_JSON = os.path.join(EVENTS, "data", "island.json")  # trash days, recycling weeks and public holidays, kept by hand
NOTICES_JSON = os.path.join(EVENTS, "data", "notices.json")  # road closure notices and the BELCO outage snapshot
BIOS_JSON = os.path.join(EVENTS, "data", "bios_news.json")  # BIOS newsletter headlines, read by bios_collect
AE_JSON = os.path.join(EVENTS, "data", "atlantic_explorer.json")  # the BIOS research ship's schedule, read by ae_collect
STORMS_JSON = os.path.join(EVENTS, "data", "hurricanes.json")  # the storms Bermuda remembers, kept by hand
CLUBSPORTS_JSON = os.path.join(EVENTS, "data", "clubsports.json")  # running, cycling, triathlon, sailing, power boats, kept by hand
PICKLEBALL_JSON = os.path.join(EVENTS, "data", "pickleball.json")  # pickleball venues, sessions and events, kept by hand
YOGA_JSON = os.path.join(EVENTS, "data", "yoga.json")  # yoga studios, hotel classes and timetables, kept by hand
YOGA_LIVE_JSON = os.path.join(EVENTS, "data", "yoga_live.json")  # classes read from the studios' booking service
DIVE_JSON = os.path.join(EVENTS, "data", "dive.json")  # snorkel spots and scuba operators, kept by hand
TRANSIT_JSON = os.path.join(EVENTS, "data", "transit.json")  # bus and ferry departures
TRANSIT_FEED = "https://data.trilliumtransit.com/gtfs/bermuda-bm/bermuda-bm.zip"  # official GTFS feed
TRANSIT_V = 2  # format of transit.json: 2 added stops, patterns and timings
SHIPS_JSON = os.path.join(EVENTS, "data", "ships.json")  # ships due in port this week
GUIDE_JSON = os.path.join(EVENTS, "data", "fieldguide.json")  # the saved Field guide (species, counts, stories)
OWN_PHOTOS_JSON = os.path.join(EVENTS, "data", "own_photos.json")  # our own photos: which file goes on which Explore place
PLACE_PHOTOS = os.path.join(SITE, "places")  # the photo files themselves, already shrunk for phones
GUIDE_PHOTOS = os.path.join(SITE, "guide")  # one small photo per species, named by its iNaturalist number
OWN_GUIDE_JSON = os.path.join(EVENTS, "data", "own_guide.json")  # our own clips and photos: which file goes on which species
GUIDE_OWN = os.path.join(SITE, "guide_own")  # those files, already shrunk for phones, location data removed
GUIDE_API = "https://api.inaturalist.org/v1/"
GUIDE_PLACE = 8638  # Bermuda on iNaturalist
GUIDE_AGENT = "BermudaHub/1.32 (+https://github.com/mkatzsch/bermuda-hub)"
GUIDE_GROUPS = ["Aves", "Actinopterygii", "Mammalia", "Reptilia,Amphibia", "Mollusca", "Insecta,Arachnida", "Plantae",
                "Animalia", "Fungi"]  # must match GROUPS in the Explore script
GUIDE_STATUS = {"EX": "Extinct", "EW": "Extinct in the wild", "CR": "Critically endangered", "EN": "Endangered",
                "VU": "Vulnerable", "NT": "Near threatened", "LC": "Least concern", "DD": "Data deficient"}


def log(msg: str) -> None:
    line = "[%s] %s" % (dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), msg)
    print(line)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def run(cmd: list[str], cwd: str, label: str) -> bool:
    log("%s: %s" % (label, " ".join(cmd)))
    r = subprocess.run([sys.executable] + cmd, cwd=cwd)
    log("%s: %s" % (label, "ok" if r.returncode == 0 else "exit %d" % r.returncode))
    return r.returncode == 0


def deals(collect: bool) -> None:
    if collect:
        run(["collect.py"], DEALS, "deals collect")
    else:
        run(["build.py"], DEALS, "deals build")
    src = os.path.join(DEALS, "report.html")
    if os.path.exists(src):
        shutil.copy(src, os.path.join(SITE, "deals.html"))


def events(collect: bool) -> None:
    db = os.path.join(EVENTS, "data", "tidewatch.sqlite")
    if not os.path.exists(db):
        run(["-m", "tidewatch", "seed"], EVENTS, "events seed")
    ok = run(["-m", "tidewatch", "run" if collect else "render"], EVENTS, "events " + ("run" if collect else "render"))
    if not ok:
        log("events: one or more steps failed; see run_output.txt for the lines starting with !!")


BACKUP_ITEMS = [
    "events/data/tidewatch.sqlite", "events/config.yaml", "events/data/football_fixtures.txt", "events/data/football_results.csv",
    "events/data/manual_events.json", "events/data/manual_blocks.json", "events/data/weather.json",
    "events/data/own_photos.json", "events/data/own_guide.json",
    "deals/history.csv", "deals/editorial.json", "deals/config.json", "deals/status.json",
    "deals/data/latest.json", "deals/data/menus.json", "deals/data/menus_meta.json", "deals/data/flyers",
    "map_build", "map_art",
]


# Files a retired feature left behind. The build removes them once, so the folder and the repo stay tidy. They
# remain in the GitHub history if one is ever wanted back.
RETIRED_FILES = ["events/data/superyachts.json", "events/data/superyachts_news.json"]
# Explore places that were taken down. Their share pages are removed from site/s and docs/s so old links stop
# showing the card's title and first line. A shared link to one then opens the app's front page.
RETIRED_PLACES = ["people-cameron", "people-perot", "people-watson", "people-hodgson", "people-packwood", "people-hubert-smith",
                  "people-hayward", "people-lang", "people-hunt", "people-burgess", "people-wade"]


def retire() -> None:
    """Delete the files named in RETIRED_FILES, and the share pages of RETIRED_PLACES, if they are still on disk.
    Depends on: nothing but the two lists."""
    gone = ["%s/s/p-%s.html" % (top, sid) for sid in RETIRED_PLACES for top in ("site", "docs")]
    for rel in RETIRED_FILES + gone:
        path = os.path.join(ROOT, rel)
        if os.path.isfile(path):
            try:
                os.remove(path)
                log("retire: removed %s" % rel)
            except OSError as e:
                log("retire: could not remove %s (%s)" % (rel, str(e)[:80]))


def backup() -> None:
    """Copy the files that exist nowhere else to OneDrive. Code is backed up by GitHub; flyer images and
    the rendered pages are rebuildable, so they stay local. Skipped quietly when OneDrive is not present."""
    base = os.environ.get("OneDrive") or os.environ.get("OneDriveCommercial") or os.environ.get("OneDriveConsumer")
    if not base or not os.path.isdir(base):
        log("backup: no OneDrive folder found, skipped")
        return
    dest = os.path.join(base, "BermudaHub-backup")
    n = 0
    for rel in BACKUP_ITEMS:
        src = os.path.join(ROOT, rel)
        if not os.path.exists(src):
            continue
        tgt = os.path.join(dest, rel)
        os.makedirs(os.path.dirname(tgt), exist_ok=True)
        if os.path.isdir(src):
            shutil.copytree(src, tgt, dirs_exist_ok=True)
        else:
            shutil.copy2(src, tgt)
        n += 1
    # keep the last 14 daily deal snapshots too
    snaps = os.path.join(ROOT, "deals", "data")
    if os.path.isdir(snaps):
        days = sorted(d for d in os.listdir(snaps) if len(d) == 10 and d[4] == "-")[-14:]
        for d in days:
            shutil.copytree(os.path.join(snaps, d), os.path.join(dest, "deals", "data", d), dirs_exist_ok=True)
    log("backup: %d items copied to %s" % (n, dest))


def find_git() -> str | None:
    """git on the PATH, or the copy GitHub Desktop installs under the user's profile."""
    import glob
    if shutil.which("git"):
        return "git"
    for pat in (os.path.join(os.environ.get("LOCALAPPDATA", ""), "GitHubDesktop", "app-*", "resources", "app", "git", "cmd", "git.exe"),
                os.path.join(os.environ.get("PROGRAMFILES", ""), "Git", "cmd", "git.exe")):
        hits = sorted(glob.glob(pat))
        if hits:
            return hits[-1]
    return None


SHARE_BASE = "https://mkatzsch.github.io/bermuda-hub/"  # the public address every shared link starts with


def share_key(m, d, name) -> str:
    """The key of a planner event in a shared link: month and day, then the name in plain letters.
    events/template/planner.html builds the same key (evKey there), so keep the two in step."""
    return ("%02d%02d-%s" % (int(m), int(d), re.sub(r"[^a-z0-9]+", "-", (name or "").lower()).strip("-")))[:70]


def share_pages() -> None:
    """Write one small page for each Explore place and each planner event into site/s/.

    A shared link points at one of these. It carries the title, a line of description and a picture for the
    preview that WhatsApp, Messages and others show, then sends the visitor into the Hub at that item.
    Depends on: events/data/explore.json, events/data/explore_photos.json (optional, for the picture) and the
    built planner page site/planner.html. Pages are only added or rewritten, never removed."""
    out = os.path.join(SITE, "s")
    os.makedirs(out, exist_ok=True)
    esc = lambda t: html.escape(str(t or ""), quote=True)
    icon = SHARE_BASE + "icon-512.png"

    def page(fname, title, desc, target, image):
        url = SHARE_BASE + "s/" + fname
        doc = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
               '<title>%s | De Rock</title><meta name="description" content="%s">'
               '<meta property="og:type" content="website"><meta property="og:site_name" content="De Rock">'
               '<meta property="og:title" content="%s"><meta property="og:description" content="%s">'
               '<meta property="og:image" content="%s"><meta property="og:url" content="%s"><meta name="twitter:card" content="summary">'
               '<meta http-equiv="refresh" content="0;url=%s"><script>location.replace(%s)</script></head>'
               '<body style="font-family:sans-serif;background:#170f3a;color:#fff;padding:24px"><p>%s</p><p><a style="color:#2af0d9" href="%s">Open it in De Rock</a></p></body></html>'
               % (esc(title), esc(desc), esc(title), esc(desc), esc(image), esc(url), esc(target), json.dumps(target), esc(title), esc(target)))
        with open(os.path.join(out, fname), "w", encoding="utf-8") as f:
            f.write(doc)

    places = events_n = 0
    photos = {}
    try:
        with open(PHOTOS_JSON, encoding="utf-8") as f:
            photos = json.load(f) or {}
    except (OSError, ValueError):
        photos = {}
    try:
        with open(os.path.join(EVENTS, "data", "explore.json"), encoding="utf-8") as f:
            sites = (json.load(f) or {}).get("sites") or []
    except (OSError, ValueError):
        sites = []
    for s in sites:
        sid = str(s.get("id") or "")
        if not re.match(r"^[a-z0-9][a-z0-9-]*$", sid) or not s.get("name"):
            continue
        story = " ".join(str(s.get("story") or "").split())
        cut = story.find(". ")
        line = story[:cut + 1] if 0 < cut < 190 else story[:180]
        where = s.get("parish") or ""
        desc = ((where + ". ") if where else "") + line
        pic = (photos.get(sid) or {}).get("u") if isinstance(photos.get(sid), dict) else None
        page("p-%s.html" % sid, s["name"], desc, "../?place=" + sid, pic or icon)
        places += 1
    month = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    fp = os.path.join(SITE, "planner.html")
    if os.path.exists(fp):
        with open(fp, encoding="utf-8") as f:
            html_in = f.read()
        seen = set()
        for key in ("K", "A", "M", "S"):
            m = re.search(r"const EVENTS_%s = (\[.*?\]);\n" % key, html_in, flags=re.S)
            try:
                rows = json.loads(m.group(1)) if m else []
            except ValueError:
                rows = []
            for e in rows:
                try:
                    if not isinstance(e, dict) or e.get("remove") or not e.get("name"):
                        continue
                    k = share_key(e.get("m"), e.get("d"), e.get("name"))
                    mo = month[int(e.get("m"))]
                except (TypeError, ValueError, IndexError):
                    continue
                if k in seen:
                    continue
                seen.add(k)
                bits = ["%d %s" % (int(e["d"]), mo)] + [str(x) for x in (e.get("t"), e.get("venue")) if x]
                page("e-%s.html" % k, e["name"], ", ".join(bits), "../?event=" + k, icon)
                events_n += 1
    log("share: %d place pages and %d event pages written to site/s" % (places, events_n))


def publish_github() -> None:
    """Copy site/ to docs/, commit everything the ignore file allows, push. Skipped when the folder is not a repository."""
    if not os.path.isdir(os.path.join(ROOT, ".git")):
        log("github: not a repository yet, skipped")
        return
    git = find_git()
    if not git:
        log("github: git not found (install GitHub Desktop or Git for Windows), skipped")
        return
    os.makedirs(DOCS, exist_ok=True)
    for name in os.listdir(SITE):
        src = os.path.join(SITE, name)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(DOCS, name))
    if os.path.isdir(GUIDE_PHOTOS):  # the Field guide photos, copied only when new or changed
        os.makedirs(os.path.join(DOCS, "guide"), exist_ok=True)
        for name in os.listdir(GUIDE_PHOTOS):
            src, dst = os.path.join(GUIDE_PHOTOS, name), os.path.join(DOCS, "guide", name)
            if os.path.isfile(src) and (not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src)):
                shutil.copy2(src, dst)
    if os.path.isdir(GUIDE_OWN):  # our own Field guide clips and photos
        shutil.copytree(GUIDE_OWN, os.path.join(DOCS, "guide_own"), dirs_exist_ok=True)
    if os.path.isdir(PLACE_PHOTOS):  # our own Explore photos
        shutil.copytree(PLACE_PHOTOS, os.path.join(DOCS, "places"), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(SITE, "streets")):  # the street game's map, one small file per parish
        shutil.copytree(os.path.join(SITE, "streets"), os.path.join(DOCS, "streets"), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(SITE, "s")):  # the share pages: added and rewritten, never removed
        shutil.copytree(os.path.join(SITE, "s"), os.path.join(DOCS, "s"), dirs_exist_ok=True)
    hub = os.path.join(SITE, "hub.html")
    if os.path.isfile(hub):  # the Pages home page is the full Hub: site/index.html has no weather or explore data inside
        shutil.copy2(hub, os.path.join(DOCS, "index.html"))
    with open(os.path.join(DOCS, ".nojekyll"), "w") as f:  # serve files as they are
        f.write("")
    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    def g(*args):
        return subprocess.run([git, "-C", ROOT] + list(args), capture_output=True, text=True)
    lock = os.path.join(ROOT, ".git", "index.lock")  # left behind when a git was stopped part way: it blocks every commit
    try:
        if os.path.isfile(lock) and dt.datetime.now().timestamp() - os.path.getmtime(lock) > 900:
            os.remove(lock)
            log("github: removed a lock file a stopped git left behind (.git/index.lock)")
    except OSError as e:
        log("github: the lock file could not be removed (%s)" % str(e)[:80])
    g("add", "-A")
    r = g("commit", "-m", "Build " + stamp)
    if r.returncode != 0 and "nothing to commit" in (r.stdout + r.stderr):
        log("github: nothing new to commit")
    elif r.returncode != 0:
        log("github: commit failed: " + (r.stderr or r.stdout).strip()[:200])
        return
    r = g("push")
    if r.returncode == 0:
        log("github: pushed build " + stamp)
    else:
        log("github: push failed (open GitHub Desktop and press Push origin): " + (r.stderr or r.stdout).strip()[-200:])
    repo_size()


def repo_size() -> None:
    """Log how big the saved history is, so growth is seen long before GitHub's recommended 1 GB.

    Depends on: the .git folder beside this script. Adds up the files in it. It reads only, and never stops a build."""
    try:
        total = 0
        for base, _dirs, files in os.walk(os.path.join(ROOT, ".git")):
            for name in files:
                try:
                    total += os.path.getsize(os.path.join(base, name))
                except OSError:
                    pass
        mb = total / 1048576
        note = "" if mb < 500 else " (GitHub recommends staying under 1,000 MB: time to trim the history)"
        log("github: saved history is %.0f MB%s" % (mb, note))
    except Exception as e:  # a size check must never break a build
        log("github: could not measure the history (%s)" % str(e)[:80])


def front_door() -> None:
    """site/index.html: a shell with a What's on / Deals switch that loads the two pages (for the laptop),
    and site/hub.html: the same shell with both pages embedded, one file that can be published anywhere."""
    stamp = dt.date.today().strftime("%d %b %Y").lstrip("0")
    html = FRONT.replace("{{STAMP}}", stamp)
    version = re.search(r"Version: ([\d.]+)", __doc__ or "")
    build = "%s %s" % (version.group(1) if version else "?", dt.datetime.now().strftime("%Y-%m-%d %H:%M"))
    html = html.replace("{{BUILD}}", build).replace("{{FEEDBACK}}", json.dumps(feedback_doc(), ensure_ascii=False).replace("</", "<\\/"))
    html = html.replace("{{ANALYTICS}}", json.dumps(analytics_doc()))
    try:
        write_share_files()
    except Exception as e:  # the icons are a nicety: never let them stop a build
        log("share files: skipped (%s)" % str(e)[:80])
    with open(os.path.join(SITE, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    pages = {}
    for name in ("planner", "deals"):
        fp = os.path.join(SITE, name + ".html")
        if os.path.exists(fp):
            with open(fp, encoding="utf-8") as f:
                html_in = f.read()
            # a nested frame may not open new windows in the artifact viewer, so links are passed up to the front door
            relay = ("<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');"
                     "if(!a)return;var h=a.getAttribute('href')||'';if(!/^https?:/i.test(h))return;e.preventDefault();"
                     "try{parent.postMessage({hubOpen:a.href},'*')}catch(x){}},true);</script>")
            html_in = html_in.replace("</body>", relay + "</body>", 1) if "</body>" in html_in else html_in + relay
            # the dusk skin goes at the very end of the page so it wins over the page's own colours. The two pages
            # use the name --muted differently (a background tint on the planner, soft text on deals).
            skin = DUSK_SKIN.replace("{{MUTED}}", "#2e1a66" if name == "planner" else "#cdbbea")
            head, sep, tail = html_in.rpartition("</body>")
            html_in = head + skin + sep + tail if sep else html_in + skin
            pages[name] = html_in.replace("</script", "<\\/script")  # keep the embedded page out of its holder tag
    if len(pages) == 2:
        best = best_buys(os.path.join(SITE, "deals.html"))
        hub = html.replace("<title>De Rock: the Bermuda everything app</title>", "<title>De Rock: the Bermuda everything app</title>" + "".join(
            '\n<script type="text/plain" id="page-%s">%s</script>' % (n, pages[n]) for n in ("planner", "deals"))
            + '\n<script type="application/json" id="best-buys">%s</script>' % json.dumps(best, ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="weather-data">%s</script>' % json.dumps(weather_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="explore-data">%s</script>' % json.dumps(explore_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="today-data">%s</script>' % json.dumps(today_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="transit-data">%s</script>' % json.dumps(transit_doc(), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            + '\n<script type="application/json" id="ferry-data">%s</script>' % json.dumps(ferry_doc(), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            + '\n<script type="application/json" id="ships-data">%s</script>' % json.dumps(ships_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="pickleball-data">%s</script>' % json.dumps(pickleball_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="clubsports-data">%s</script>' % json.dumps(clubsports_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="storms-data">%s</script>' % json.dumps(storms_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="notices-data">%s</script>' % json.dumps(notices_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="bios-data">%s</script>' % json.dumps(bios_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="ae-data">%s</script>' % json.dumps(ae_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="island-data">%s</script>' % json.dumps(island_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="otd-data">%s</script>' % json.dumps(onthisday_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="quiz-data">%s</script>' % json.dumps(quiz_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="streets-data">%s</script>' % json.dumps(streets_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="season-data">%s</script>' % json.dumps(seasons_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="yoga-data">%s</script>' % json.dumps(yoga_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="dive-data">%s</script>' % json.dumps(dive_doc(), ensure_ascii=False).replace("</", "<\\/")
            + '\n<script type="application/json" id="guide-data">%s</script>' % json.dumps(guide_doc(), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
        swap = "f.srcdoc=document.getElementById('page-'+p).textContent.replace(/<\\\\\\/script/g,'</script')"
        assert "f.src=p+'.html'" in hub, "front door template changed: the page swap no longer matches"
        hub = hub.replace("f.src=p+'.html'", swap)
        hub = hub.replace('<iframe id="f" src="planner.html" title="page"></iframe>', '<iframe id="f" title="page"></iframe>')
        with open(os.path.join(SITE, "hub.html"), "w", encoding="utf-8") as f:
            f.write(hub)
        log("hub.html written, %d KB" % (len(hub.encode("utf-8")) // 1024))


# The service worker for the website. It always asks the network first, so a phone with signal gets the newest
# build. Each page it fetches from the Hub's own address is kept on the phone, and that copy is shown when
# there is no signal. Nothing from other websites is kept.
SW_JS = """// Bermuda Hub service worker: keeps the last copy of the Hub for when there is no signal.
// Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub
// Version: 1.1
// Last Updated: 2026-12-09
// Change Log
//   1.1 2026-12-09  Video range requests go straight to the network, so clips play on iPhones.
//   1.0 2026-11-24  First version. Network first, saved copy when offline. Depends on: nothing.
const KEEP = 'bermuda-hub-v1';
self.addEventListener('install', e => { self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(self.clients.claim()); });
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET' || r.headers.has('range') || new URL(r.url).origin !== self.location.origin) return;
  e.respondWith(fetch(r).then(res => {
    if (res && res.ok) { const copy = res.clone(); caches.open(KEEP).then(c => c.put(r, copy)); }
    return res;
  }).catch(() => caches.match(r, {ignoreSearch: true}).then(hit => hit || caches.match('./'))));
});
"""


def write_share_files() -> None:
    """The home screen name and icons for the website: site/manifest.webmanifest, icon-192.png, icon-512.png,
    apple-touch-icon.png and sw.js (the service worker, from SW_JS above). Depends on: Pillow for the pictures;
    icons/icon.png and icons/icon-lights.png (the icon, and the same with Christmas lights, each 1024 pixels
    square); events/data/seasons.json to know whether a "lights" occasion is on today. Without the icon files
    the old icon is drawn here (a dusk sky, a sun and the sea). Without Pillow only the manifest is written."""
    manifest = {"name": "De Rock", "short_name": "De Rock", "description": "The Bermuda everything app",
                "start_url": "./", "scope": "./", "display": "standalone", "background_color": "#170f3a", "theme_color": "#170f3a",
                "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
                          {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}]}
    with open(os.path.join(SITE, "manifest.webmanifest"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)
    with open(os.path.join(SITE, "sw.js"), "w", encoding="utf-8") as f:  # lets the website open with no signal
        f.write(SW_JS)
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return
    lights = False  # is an occasion with the "lights" look running today?
    try:
        with open(SEASONS_JSON, encoding="utf-8") as f:
            md = dt.date.today().strftime("%m-%d")
            for o in (json.load(f) or {}).get("occasions") or []:
                a, b = str(o.get("from") or ""), str(o.get("to") or "")
                if o.get("look") == "lights" and a and b and ((a <= md <= b) if a <= b else (md >= a or md <= b)):
                    lights = True
    except (OSError, ValueError, AttributeError):
        lights = False
    for src in ((["icon-lights.png"] if lights else []) + ["icon.png"]):
        fp = os.path.join(ROOT, "icons", src)
        if os.path.isfile(fp):
            try:
                pic = Image.open(fp).convert("RGB")
                for name, size in (("icon-512.png", 512), ("icon-192.png", 192), ("apple-touch-icon.png", 180)):
                    pic.resize((size, size), Image.LANCZOS).save(os.path.join(SITE, name), "PNG", optimize=True)
                return
            except Exception as e:  # a damaged picture: fall back to the drawn icon
                log("icon: icons/%s could not be read (%s), the old icon is drawn" % (src, str(e)[:80]))
    big = 1024
    im = Image.new("RGB", (big, big), "#170f3a")
    d = ImageDraw.Draw(im)
    for y in range(big):  # dusk sky: navy at the top to purple at the horizon
        t = y / big
        d.line([(0, y), (big, y)], fill=(int(23 + (61 - 23) * t), int(15 + (18 - 15) * t), int(58 + (96 - 58) * t)))
    d.ellipse([big * 0.28, big * 0.22, big * 0.72, big * 0.66], fill="#ff4fa3")  # the sun
    for i, col in enumerate(("#2af0d9", "#16b9c9", "#0f6f8f")):  # three bands of sea
        top = big * (0.56 + 0.13 * i)
        d.rectangle([0, top, big, big], fill=col)
        for x in range(0, big, 128):  # a scalloped wave edge along the top of each band
            d.ellipse([x - 16 + 64 * (i % 2), top - 34, x + 112 + 64 * (i % 2), top + 34], fill=col)
    for name, size in (("icon-512.png", 512), ("icon-192.png", 192), ("apple-touch-icon.png", 180)):
        im.resize((size, size), Image.LANCZOS).save(os.path.join(SITE, name), "PNG", optimize=True)


def today_doc() -> dict:
    """The coming week of what's on, lifted from the planner page's own event lists, for the Today tab."""
    out = {"events": []}
    fp = os.path.join(SITE, "planner.html")
    if not os.path.exists(fp):
        return out
    with open(fp, encoding="utf-8") as f:
        html_in = f.read()
    start = dt.date.today()
    days = {((start + dt.timedelta(days=i)).month, (start + dt.timedelta(days=i)).day) for i in range(8)}
    seen = set()
    for key, view in (("K", "Kids"), ("A", "Adults"), ("M", "Music"), ("S", "Sports")):
        m = re.search(r"const EVENTS_%s = (\[.*?\]);\n" % key, html_in, flags=re.S)
        if not m:
            continue
        try:
            rows = json.loads(m.group(1))
        except ValueError:
            continue
        for e in rows:
            k = (e.get("m"), e.get("d"), (e.get("name") or "").strip().lower())
            if (e.get("m"), e.get("d")) in days and k not in seen and not e.get("remove"):
                seen.add(k)
                out["events"].append({"m": e.get("m"), "d": e.get("d"), "name": e.get("name", ""), "t": e.get("t", ""),
                                      "venue": e.get("venue", ""), "view": view})
    return out


SHIP_DAYS = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]  # the schedule week runs Saturday to Friday
SHIP_DAY_RE = re.compile(r"\b[Oo]n (" + "|".join(SHIP_DAYS) + r")\b")
SHIP_NAME_RE = re.compile(r"\bthe ((?:[A-Z0-9][\w'’.\-]*)(?: (?:of|the|de|del|la|[A-Z0-9][\w'’.\-]*))*)")
SHIP_KIND_RE = re.compile(r"\b((?:[a-z]+(?: and | |/))*?(?:ships?|vessels?|carriers?|tankers?|transfers?|tugs?|yachts?|barges?))\b")


# Kept by hand. Keys are in lower case, as the schedule story prints them. Values are what the page shows.
SHIPS_V = 3  # format number of events/data/ships.json. Raise it whenever these tables or the reader change.
SHIP_NAMES = {
    "ccl eclipse": "Celebrity Eclipse",  # the port schedule shortens Celebrity Cruises to CCL
}
SHIP_KNOWN = {  # ships looked up one by one: the type, and the usual cargo where that is known. These win over the story.
    "cartagena": "general cargo ship",  # IMO 9521863, 150 m, Liberia flag. Usual cargo not established
    "grit cement iv": "cement ship",  # brings bulk cement for the Maxcem silos in Dockyard
}
SHIP_INFO = {  # ships looked up one by one: IMO number (the ship's permanent number), year built, length in metres
    "oleander": {"imo": 9827334, "built": 2019, "length_m": 120},
    "somers isles": {"imo": 9375147, "built": 2012, "length_m": 99},
    "bermuda islander": {"imo": 9234434, "built": 2001, "length_m": 100},
    "cartagena": {"imo": 9521863, "built": 2012, "length_m": 150},
}
SHIP_KINDS = {  # for ships not in SHIP_KNOWN
    "discharge ship": "bulk cargo ship",  # a ship in port to unload loose cargo such as cement or gravel
    "discharge vessel": "bulk cargo ship",
}


def ships_tidy(name: str, kind: str) -> dict:
    """Plain words for one ship: {"name", "kind"}, plus "said_name" and "said_kind" where the story's wording was changed.
    Where the ship is in SHIP_INFO its "imo", "built" and "length_m" are added.
    Depends on: SHIP_NAMES, SHIP_KNOWN, SHIP_INFO and SHIP_KINDS above."""
    shown = SHIP_NAMES.get(name.lower(), name)
    out = {"name": shown, "kind": SHIP_KNOWN.get(shown.lower(), SHIP_KINDS.get(kind.lower(), kind))}
    if out["name"] != name:
        out["said_name"] = name
    if out["kind"] != kind:
        out["said_kind"] = kind
    out.update(SHIP_INFO.get(shown.lower(), {}))
    return out


def ships_parse(text: str) -> list:
    """[(weekday, ship name, kind)] from the sentences of a weekly shipping schedule story, which read
    'On Tuesday the Celebrity Apex cruise ship is expected, on Wednesday the X and the Y cruise ships will arrive'."""
    text = re.sub(r"\s+", " ", text or "")
    marks = [(m.start(), m.group(1)) for m in SHIP_DAY_RE.finditer(text)]
    out, seen = [], set()
    for i, (pos, day) in enumerate(marks):
        chunk = text[pos:marks[i + 1][0] if i + 1 < len(marks) else len(text)]
        cut = re.search(r"The weekly shipping schedule|Read More|Category:", chunk)
        if cut:
            chunk = chunk[:cut.start()]
        for m in SHIP_NAME_RE.finditer(chunk):
            name = m.group(1).strip(" .,")
            if name.split()[0] == "Department" or name in SHIP_DAYS:
                continue
            t = SHIP_KIND_RE.search(chunk, m.end())
            if t and re.search(r"\b(expected|arrive|scheduled)\b", chunk[m.end():t.start()]):
                t = None  # the kind found belongs to a later sentence
            kind = re.sub(r"^(is|are|and|the|will|a) ", "", re.sub(r"s$", "", t.group(1).strip())) if t else "ship"
            if (day, name.lower()) not in seen:
                seen.add((day, name.lower()))
                out.append((day, name, "cruise ship" if kind.startswith("cruise") else kind))
    return out


def ships_collect(force: bool = False) -> None:
    """Save the ships due in port this week.

    Depends on: the internet (bernews.com, which posts the Department of Marine and Ports weekly shipping schedule
    every Saturday under a web address that names the week). Writes: events/data/ships.json.
    Runs once a day at most unless forced (--ships). Any failure keeps the copy already saved."""
    import html as htmllib
    import urllib.request
    today = dt.date.today()
    old = {}
    if os.path.exists(SHIPS_JSON):
        try:
            with open(SHIPS_JSON, encoding="utf-8") as f:
                old = json.load(f)
        except ValueError:
            old = {}
    if not force and old.get("read") == today.isoformat() and old.get("v") == SHIPS_V:
        return
    sat = today - dt.timedelta(days=(today.weekday() - 5) % 7)  # the Saturday this schedule week began

    def get(url: str) -> str:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) BermudaHub/1.40 (+https://github.com/mkatzsch/bermuda-hub)"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read().decode("utf-8", "replace")

    def story(page: str) -> str:
        body = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", page)
        body = htmllib.unescape(re.sub(r"<[^>]+>", " ", body))
        m = SHIP_DAY_RE.search(body)
        return body[m.start():m.start() + 4000] if m else ""

    month, tried, found = sat.strftime("%B").lower(), [], None
    base = "https://bernews.com/%d/%02d/shipping-schedule-week-starting-" % (sat.year, sat.month)
    for slug in ("%s-%d" % (month, sat.day), "%s-%d-2" % (month, sat.day), "%s-%d" % (month[:3], sat.day), "%s-%d-2" % (month[:3], sat.day), "%s-%d-3" % (month, sat.day)):
        url = base + slug + "/"
        try:
            rows = ships_parse(story(get(url)))
            tried.append(slug + ": %d ships" % len(rows))
            if rows:
                found = (url, rows)
                break
        except Exception as e:
            tried.append(slug + ": " + str(e)[:40])
    if not found:  # the address did not follow the usual pattern: look for this week's story in the site's own search
        try:
            page = get("https://bernews.com/?s=shipping+schedule+week+starting")
            for link in re.findall(r'href="(https://bernews\.com/%d/\d\d/shipping-schedule-week-starting-[a-z0-9\-]+/?)"' % sat.year, page):
                if re.search(r"-%d(-\d)?/?$" % sat.day, link) and (month in link or month[:3] in link):
                    rows = ships_parse(story(get(link)))
                    if rows:
                        found = (link, rows)
                        break
        except Exception as e:
            tried.append("search: " + str(e)[:40])
    if not found:
        log("ships: this week's schedule was not found (%s), the saved copy stays as it is" % "; ".join(tried)[:200])
        return
    url, rows = found
    ships = [{"date": (sat + dt.timedelta(days=SHIP_DAYS.index(day))).isoformat(), "day": day, **ships_tidy(name, kind)} for day, name, kind in rows]
    tmp = SHIPS_JSON + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"v": SHIPS_V, "week": sat.isoformat(), "read": today.isoformat(), "source": url, "ships": ships}, f, ensure_ascii=False, indent=1)
    os.replace(tmp, SHIPS_JSON)
    log("ships: %d due in the week of %s (%d cruise)" % (len(ships), sat.isoformat(), sum(1 for x in ships if x["kind"] == "cruise ship")))


def transit_parse(blob: bytes) -> dict:
    """Turn a GTFS zip (the standard public transport timetable format) into the small document the Hub keeps.

    Reads routes.txt, trips.txt, stop_times.txt, stops.txt, calendar.txt, calendar_dates.txt and feed_info.txt.
    Every trip is kept as its first and last stop with their times. Ferry trips also keep every stop they call at."""
    import csv
    import io
    import zipfile
    z = zipfile.ZipFile(io.BytesIO(blob))
    names = {n.lower().split("/")[-1]: n for n in z.namelist()}

    def table(name: str) -> list:
        if name not in names:
            return []
        with z.open(names[name]) as f:
            rows = csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig", newline=""))
            return [{(k or "").strip(): (v or "").strip() for k, v in r.items()} for r in rows]

    def day(v: str) -> str:
        return "%s-%s-%s" % (v[:4], v[4:6], v[6:8]) if len(v) == 8 and v.isdigit() else ""

    def clock(v: str) -> str:
        m = re.match(r"^(\d{1,2}):(\d\d)", v or "")
        return "%02d:%s" % (int(m.group(1)), m.group(2)) if m else ""  # hours past 24 mean after midnight, kept as given

    stops = {r.get("stop_id"): r for r in table("stops.txt")}
    services = {}
    for r in table("calendar.txt"):
        services[r.get("service_id")] = {"days": "".join("1" if r.get(d) == "1" else "0" for d in ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")),
                                         "start": day(r.get("start_date", "")), "end": day(r.get("end_date", "")), "add": [], "remove": []}
    for r in table("calendar_dates.txt"):
        sv = services.setdefault(r.get("service_id"), {"days": "0000000", "start": "", "end": "", "add": [], "remove": []})
        if day(r.get("date", "")):
            sv["add" if r.get("exception_type") == "1" else "remove"].append(day(r.get("date", "")))
    calls = {}
    n_times = n_blank = 0
    for r in table("stop_times.txt"):
        n_times += 1
        t = clock(r.get("departure_time") or r.get("arrival_time")), clock(r.get("arrival_time") or r.get("departure_time"))
        if not t[0]:
            n_blank += 1
        try:
            seq = int(float(r.get("stop_sequence") or 0))
        except ValueError:
            seq = 0
        calls.setdefault(r.get("trip_id"), []).append((seq, r.get("stop_id"), t[0], t[1]))
    def minute(v: str) -> int:
        return int(v[:2]) * 60 + int(v[3:5])

    stop_ix, stop_list, pat_ix, patterns, tim_ix, timings = {}, [], {}, [], {}, []

    def intern(key, index: dict, store: list, value) -> int:
        if key not in index:
            index[key] = len(store)
            store.append(value)
        return index[key]

    routes, order = {}, []
    for r in table("routes.txt"):
        kind = r.get("route_type", "")
        routes[r.get("route_id")] = {"id": r.get("route_id"), "short": r.get("route_short_name", ""), "long": r.get("route_long_name", ""),
                                     "mode": "ferry" if kind in ("4", "1200") else "bus" if kind in ("3", "700") or kind.startswith("7") else "other",
                                     "color": r.get("route_color", ""), "groups": {}}
        order.append(r.get("route_id"))
    n_trips = 0
    for r in table("trips.txt"):
        rt, seq = routes.get(r.get("route_id")), sorted(calls.get(r.get("trip_id"), []))
        timed = [c for c in seq if c[2]]
        if not rt or len(seq) < 2 or len(timed) < 2:
            continue
        name = lambda c: (stops.get(c[1]) or {}).get("stop_name", c[1])
        first, last = timed[0], timed[-1]
        g = rt["groups"].setdefault((name(first), name(last), r.get("trip_headsign", "")), {"from": name(first), "to": name(last), "headsign": r.get("trip_headsign", ""), "dir": r.get("direction_id", ""), "stops": len(seq), "trips": []})
        row = [r.get("service_id"), first[2], last[3] or last[2]]
        if rt["mode"] == "ferry":
            row.append([[name(c), c[2]] for c in timed])
        else:  # every stop on the run and the minutes from the first stop to each one
            ids = []
            for c in timed:
                st = stops.get(c[1]) or {}
                try:
                    where = [st.get("stop_name", c[1]), round(float(st.get("stop_lat")), 5), round(float(st.get("stop_lon")), 5)]
                except (TypeError, ValueError):
                    where = [st.get("stop_name", c[1]), None, None]
                ids.append(intern(c[1], stop_ix, stop_list, where))
            offs = [minute(c[2]) - minute(first[2]) for c in timed]
            row += [intern(tuple(ids), pat_ix, patterns, ids), intern(tuple(offs), tim_ix, timings, offs)]
        g["trips"].append(row)
        g["stops"] = max(g["stops"], len(seq))
        n_trips += 1
    out = []
    for rid in order:
        rt = routes[rid]
        rt["groups"] = sorted(rt["groups"].values(), key=lambda g: (-len(g["trips"]), g["from"], g["to"]))
        for g in rt["groups"]:
            g["trips"].sort(key=lambda t: (t[1], t[0]))
        if rt["groups"]:
            out.append(rt)
    info = (table("feed_info.txt") or [{}])[0]
    used = {t[0] for rt in out for g in rt["groups"] for t in g["trips"]}
    ferry_stops = sorted({c[0] for rt in out if rt["mode"] == "ferry" for g in rt["groups"] for t in g["trips"] for c in t[3]})
    by_name = {v.get("stop_name"): v for v in stops.values()}
    return {"feed": {"start": day(info.get("feed_start_date", "")), "end": day(info.get("feed_end_date", "")) or max([v["end"] for v in services.values() if v["end"]] or [""]),
                     "version": info.get("feed_version", ""), "publisher": info.get("feed_publisher_name", "")},
            "stats": {"routes": len(out), "trips": n_trips, "stops": len(stops), "stop_times": n_times, "stop_times_without_a_time": n_blank, "files": sorted(names),
                      "bus_stops": len(stop_list), "patterns": len(patterns), "timings": len(timings)},
            "stops": stop_list, "patterns": patterns, "timings": timings,
            "services": {k: v for k, v in services.items() if k in used},
            "docks": [{"name": n, "lat": float(by_name[n]["stop_lat"]), "lon": float(by_name[n]["stop_lon"])} for n in ferry_stops if n in by_name and by_name[n].get("stop_lat") and by_name[n].get("stop_lon")],
            "routes": out}


def transit_collect(force: bool = False) -> None:
    """Save the bus and ferry timetables.

    Depends on: the internet (TRANSIT_FEED, the official GTFS feed for Bermuda's buses and ferries). The zip is read
    in memory and never saved or run. Writes: events/data/transit.json.
    Runs when there is no saved copy, the saved copy is a week old, its feed has run out, or when forced (--transit).
    Any failure keeps the copy already saved."""
    import urllib.request
    today = dt.date.today()
    old = {}
    if os.path.exists(TRANSIT_JSON):
        try:
            with open(TRANSIT_JSON, encoding="utf-8") as f:
                old = json.load(f)
        except ValueError:
            old = {}
    if not force and old.get("v") == TRANSIT_V and old.get("read") and (today - dt.date.fromisoformat(old["read"])).days < 7 and (old.get("feed", {}).get("end") or "9999") >= today.isoformat():
        return
    req = urllib.request.Request(TRANSIT_FEED, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) BermudaHub/1.42 (+https://github.com/mkatzsch/bermuda-hub)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        blob = r.read(40 * 1024 * 1024)
    doc = transit_parse(blob)
    if not doc["routes"]:
        log("transit: the feed was read (%d KB) but held no trips, the saved copy stays as it is" % (len(blob) // 1024))
        return
    doc = dict({"v": TRANSIT_V, "read": today.isoformat(), "source": TRANSIT_FEED}, **doc)
    tmp = TRANSIT_JSON + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, TRANSIT_JSON)
    st = doc["stats"]
    log("transit: %d routes (%d ferry), %d trips, %d bus stops, %d stop patterns, %d timings, feed %s to %s, %d KB saved" % (
        st["routes"], sum(1 for x in doc["routes"] if x["mode"] == "ferry"), st["trips"], st["bus_stops"], st["patterns"], st["timings"], doc["feed"]["start"], doc["feed"]["end"], os.path.getsize(TRANSIT_JSON) // 1024))


def transit_doc(days: int = 7) -> dict:
    """The bus timetable for the page: which services run on each of the next few days, and every bus departure
    on those services. Ferries are left out while the feed only holds the summer ferry timetable."""
    if not os.path.exists(TRANSIT_JSON):
        return {}
    try:
        with open(TRANSIT_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        return {}
    svc = doc.get("services", {})
    buses = [r for r in doc.get("routes", []) if r.get("mode") == "bus"]
    regular = {t[0] for r in buses if r.get("short") for g in r["groups"] for t in g["trips"]}  # services the numbered routes use
    every = {t[0] for r in buses for g in r["groups"] for t in g["trips"]}

    def runs(sid: str, date: dt.date, ignore_end: bool = False) -> bool:
        sv, iso = svc.get(sid), date.isoformat()
        if not sv:
            return False
        if iso in sv["add"]:
            return True
        if iso in sv["remove"] or sv["days"][date.weekday()] != "1":
            return False
        return (ignore_end and sv["end"] < iso) or (sv["start"] <= iso <= sv["end"])

    today, out_days, keep = dt.date.today(), [], set()
    for i in range(days):
        date = today + dt.timedelta(days=i)
        on, old = sorted(x for x in every if runs(x, date)), ""
        if not any(x in regular for x in on):  # nothing published for this day: fall back to the last timetable that covered this weekday
            past = [x for x in regular if runs(x, date, ignore_end=True)]
            if past:
                old = max(svc[x]["end"] for x in past)
                on += sorted(x for x in past if svc[x]["end"] == old)
        keep.update(on)
        out_days.append({"date": date.isoformat(), "on": on, "old": old})
    sids = sorted(keep)
    routes = []
    for r in buses:
        groups = []
        for g in r["groups"]:
            trips = [[sids.index(t[0]), t[1], t[2]] + t[3:5] for t in g["trips"] if t[0] in keep]
            if trips:
                groups.append({"from": g["from"], "to": g["to"], "head": g.get("headsign", ""), "trips": trips})
        if groups:
            routes.append({"short": r.get("short", ""), "long": r.get("long", ""), "color": r.get("color", ""), "groups": groups})
    routes.sort(key=lambda r: (not r["short"], int(r["short"]) if r["short"].isdigit() else 999, r["long"]))
    for d in out_days:
        d["on"] = [sids.index(x) for x in d["on"]]
    return {"read": doc.get("read", ""), "feed_end": doc.get("feed", {}).get("end", ""), "days": out_days, "routes": routes,
            "stops": doc.get("stops", []), "patterns": doc.get("patterns", []), "timings": doc.get("timings", []),
            "docks": doc.get("docks", []),
            "ferry_feed_ended": max([v["end"] for k, v in svc.items() if "ferry" in k.lower()] or [""])}


def ferry_doc() -> dict:
    """The ferry schedule for the page.

    Depends on: events/data/ferries.json (typed in from the Marine and Ports brochure, see its "how" note) and, for
    public holidays, events/data/transit.json (a day the bus feed takes its weekday service off is a holiday)."""
    if not os.path.exists(FERRY_JSON):
        return {}
    try:
        with open(FERRY_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        return {}
    today = dt.date.today().isoformat()
    if today < doc.get("effective", ""):
        return {}
    doc.pop("how", None)
    doc["stale"] = bool(doc.get("review_after")) and today > doc["review_after"]
    if doc["stale"]:
        log("ferries: events/data/ferries.json passed its review date (%s). Check for a new schedule and update the file." % doc["review_after"])
    holidays = []
    try:
        with open(TRANSIT_JSON, encoding="utf-8") as f:
            svc = json.load(f).get("services", {})
        holidays = sorted({d for k, v in svc.items() if v.get("days") == "1111100" for d in v.get("remove", []) if d >= today})
    except (OSError, ValueError):
        pass
    doc["holidays"] = holidays
    return doc


def onthisday_doc() -> dict:
    """Dated events in Bermuda's history for the Today tab's "On this day" card.

    Depends on: events/data/onthisday.json (kept by hand, see its "how" note). Empty when the file is missing.
    Each event may carry "r" (rating 1 to 5, 5 the best) and "h" (a short headline): the card leads with the best."""
    if not os.path.exists(ONTHISDAY_JSON):
        return {}
    try:
        with open(ONTHISDAY_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        log("on this day: events/data/onthisday.json could not be read, the card is left out")
        return {}
    doc.pop("how", None)
    return doc


def quiz_doc() -> dict:
    """The questions for the Today tab's "Daily quiz" card.

    Depends on: events/data/quiz.json (kept by hand, see its "how" note). A question that is not well formed
    (no text, fewer than two answers, or a right answer that is not in the list) is left out. Empty when the
    file is missing."""
    if not os.path.exists(QUIZ_JSON):
        return {}
    try:
        with open(QUIZ_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        log("quiz: events/data/quiz.json could not be read, the card is left out")
        return {}
    good = []
    for q in doc.get("questions") or []:
        a = q.get("a") if isinstance(q, dict) else None
        if q and q.get("q") and isinstance(a, list) and 2 <= len(a) <= 4 and isinstance(q.get("c"), int) and 0 <= q["c"] < len(a):
            good.append({k: q[k] for k in ("q", "a", "c", "why", "id") if k in q})
    kids = []
    for q in doc.get("kids") or []:
        a = q.get("a") if isinstance(q, dict) else None
        if q and q.get("q") and isinstance(a, list) and 2 <= len(a) <= 4 and isinstance(q.get("c"), int) and 0 <= q["c"] < len(a):
            kids.append({k: q[k] for k in ("q", "a", "c", "why", "id") if k in q})
    return {"questions": good, "kids": kids}


def streets_collect(force: bool = False) -> None:
    """Read the street game's map from OpenStreetMap when there is none yet, when it is 90 days old, or when forced
    (--streets).

    Depends on: streets.py beside this script and the internet. Writes: events/data/streets.json. Any failure
    keeps the copy already saved."""
    if not os.path.isfile(os.path.join(ROOT, "streets.py")):
        return
    if not force and os.path.exists(STREETS_JSON):
        try:
            with open(STREETS_JSON, encoding="utf-8") as f:
                read = dt.date.fromisoformat(str(json.load(f).get("read")))
            if (dt.date.today() - read).days < STREETS_DAYS:
                return
        except (ValueError, TypeError, AttributeError):
            pass  # an unreadable file is read again
    run(["streets.py"], ROOT, "streets")


def usage_collect(force: bool = False) -> None:
    """Write the plain words usage report, once a day at most unless forced (--usage).

    Depends on: usage.py beside this script, the internet, the site code in events/data/analytics.json and a
    GOATCOUNTER_TOKEN line in .env. Writes: usage_report.txt and usage_history.json beside this script and a copy
    in OneDrive (all three stay off GitHub). Any failure keeps the last report."""
    if not os.path.isfile(os.path.join(ROOT, "usage.py")):
        return
    rep = os.path.join(ROOT, "usage_report.txt")
    if not force and os.path.exists(rep) and dt.date.fromtimestamp(os.path.getmtime(rep)) == dt.date.today():
        return
    run(["usage.py"], ROOT, "usage")


def streets_doc() -> dict:
    """The street game's short list for the page (the order of the parishes, their names and whether the map has
    been checked), and one file per parish in site/streets for the game to load when it is opened.

    Depends on: events/data/streets.json (written by streets.py). Empty when the file is missing or unreadable,
    and the card is then left out."""
    if not os.path.exists(STREETS_JSON):
        return {}
    try:
        with open(STREETS_JSON, encoding="utf-8") as f:
            doc = json.load(f)
        order = [k for k in doc.get("order") or [] if k in (doc.get("parishes") or {})]
        if not order:
            return {}
        out = os.path.join(SITE, "streets")
        os.makedirs(out, exist_ok=True)
        for k in order:
            tmp = os.path.join(out, k + ".json.tmp")
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(doc["parishes"][k], f, ensure_ascii=False, separators=(",", ":"))
            os.replace(tmp, os.path.join(out, k + ".json"))
        return {"order": order, "names": {k: doc["parishes"][k].get("n") or k for k in order}, "checked": bool(doc.get("checked"))}
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        log("streets: events/data/streets.json could not be used (%s), the card is left out" % str(e)[:80])
        return {}


def seasons_doc() -> dict:
    """The occasions that dress the Hub header and fill the occasion card on Today.

    Depends on: events/data/seasons.json (kept by hand, see its "how" note) and the built planner page
    (site/planner.html), whose event lists are searched for each occasion's words. An occasion that is not well
    formed (no id, title, from or to) is left out. Empty when the file is missing."""
    if not os.path.exists(SEASONS_JSON):
        return {}
    try:
        with open(SEASONS_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        log("seasons: events/data/seasons.json could not be read, occasions are left out")
        return {}
    rows = []
    fp = os.path.join(SITE, "planner.html")
    if os.path.exists(fp):
        with open(fp, encoding="utf-8") as f:
            html_in = f.read()
        for key, view in (("K", "Kids"), ("A", "Adults"), ("M", "Music"), ("S", "Sports")):
            m = re.search(r"const EVENTS_%s = (\[.*?\]);\n" % key, html_in, flags=re.S)
            try:
                rows += [dict(e, view=view) for e in (json.loads(m.group(1)) if m else []) if isinstance(e, dict) and not e.get("remove")]
            except ValueError:
                continue
    day = re.compile(r"^(\d\d)-(\d\d)$")
    out = []
    for o in doc.get("occasions") or []:
        if not (isinstance(o, dict) and o.get("id") and o.get("title") and day.match(str(o.get("from"))) and day.match(str(o.get("to")))):
            continue
        a, b = o["from"], o["to"]
        inside = lambda md: (a <= md <= b) if a <= b else (md >= a or md <= b)
        words = [str(w).lower() for w in o.get("words") or [] if w]
        drop = [str(i.get("match")).lower() for i in o.get("items") or [] if isinstance(i, dict) and i.get("match")]
        seen, found = set(), []
        for e in rows:
            try:
                md = "%02d-%02d" % (int(e.get("m")), int(e.get("d")))
            except (TypeError, ValueError):
                continue
            name = (e.get("name") or "").strip()
            low = name.lower()
            if not inside(md) or not any(w in low for w in words) or any(x in low for x in drop) or (md, low) in seen:
                continue
            seen.add((md, low))
            found.append({"d": md, "name": name, "t": e.get("t", ""), "venue": e.get("venue", ""), "view": e["view"]})
        # date order from the occasion's first day (January follows December when it runs over New Year),
        # without the days already gone, so the cut to 80 below keeps the next events and not a random 80
        place = lambda md: (0 if (a <= b or md >= a) else 1, md)
        now = dt.date.today().strftime("%m-%d")
        found.sort(key=lambda x: place(x["d"]))
        if inside(now):
            found = [x for x in found if place(x["d"]) >= place(now)]
        # one event listed twice under two names: same day and time, names that share two words (or one name's
        # words all inside the other's) and venues that share a word, or the venue of one named in the title of
        # the other ("Onboard The UberVida" against "UberVida Ugly Sweater Christmas Party"). The copy with the
        # fuller venue is kept.
        plain = {"the", "a", "an", "at", "of", "and", "in", "on", "to", "for", "with", "from", "st", "bermuda", "annual", "event"}
        bits = lambda t: {w for w in re.findall(r"[a-z]+", (t or "").lower().replace("\u00fc", "u")) if w not in plain and len(w) > 1}
        once = []
        for x in found:
            nx, vx = bits(x["name"]) - set(words), bits(x["venue"])
            twin = None
            for i, k in enumerate(once):
                nk, vk = bits(k["name"]) - set(words), bits(k["venue"])
                if (k["d"] == x["d"] and (k["t"] or "").strip().lower() == (x["t"] or "").strip().lower()
                        and (vx & vk or vx & nk or vk & nx)
                        and nx and nk and (len(nx - vk & nk - vx) >= 2 or nx - vk <= nk - vx or nk - vx <= nx - vk)):
                    twin = i
                    break
            if twin is None:
                once.append(x)
            elif len(x["venue"] or "") > len(once[twin]["venue"] or ""):
                once[twin] = x
        found = once
        # the same thing on several days (same name once brackets and anything after a comma are dropped, same
        # time) becomes one line that carries its days, so a weekly tea or a camp does not fill the list
        base = lambda t: re.sub(r"\([^)]*\)", " ", t or "").split(",")[0].split("|")[0].strip()
        runs, order = {}, []
        for n, x in enumerate(found):
            key = (frozenset(bits(base(x["name"]))) or n, (x["t"] or "").strip().lower())
            if key not in runs:
                runs[key] = {"first": x, "days": []}
                order.append(key)
            if x["d"] not in runs[key]["days"]:
                runs[key]["days"].append(x["d"])
        found = [runs[k]["first"] if len(runs[k]["days"]) < 2
                 else dict(runs[k]["first"], name=base(runs[k]["first"]["name"]), days=runs[k]["days"]) for k in order]
        items = [{k: i[k] for k in ("d", "name", "when", "where", "note", "place", "link") if k in i}
                 for i in o.get("items") or [] if isinstance(i, dict) and i.get("name")]
        out.append({"id": o["id"], "look": o.get("look", ""), "mark": o.get("mark", ""), "from": a, "to": b, "title": o["title"],
                    "intro": o.get("intro", ""), "items": items, "events": found[:80]})
    return {"occasions": out}


def feedback_doc() -> dict:
    """Where the Report button sends its reports, and the short "Fixed lately" list for the Today tab.

    Depends on: events/data/feedback.json (kept by hand): "url" is the web app address of the Google Apps
    Script in feedback_script.gs, "fixed" is a list of short lines. Empty when the file is missing, and the
    button is left out when the address is not a Google Apps Script web app."""
    if not os.path.exists(FEEDBACK_JSON):
        return {}
    try:
        with open(FEEDBACK_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        log("feedback: events/data/feedback.json could not be read, the Report button is left out")
        return {}
    out = {}
    url = str(doc.get("url") or "").strip()
    if re.fullmatch(r"https://script\.google\.com/macros/s/[\w-]+/exec", url):
        out["url"] = url
    elif url:
        log("feedback: the url in events/data/feedback.json is not a Google Apps Script web app address, the Report button is left out")
    fixed = [x.strip()[:140] for x in (doc.get("fixed") or []) if isinstance(x, str) and x.strip()][:3]
    if fixed:
        out["fixed"] = fixed
    return out


def analytics_doc() -> dict:
    """The GoatCounter site code for the website's usage counts.

    Depends on: events/data/analytics.json (kept by hand): "goatcounter" is the site code, the first part of
    the address GoatCounter gives the account (for the address bermudahub.goatcounter.com the code is
    bermudahub). Empty when the file is missing or the code is blank, and then nothing is counted."""
    if not os.path.exists(ANALYTICS_JSON):
        return {}
    try:
        with open(ANALYTICS_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        log("analytics: events/data/analytics.json could not be read, usage is not counted")
        return {}
    code = str((doc or {}).get("goatcounter") or "").strip().lower()
    if not code:
        log("analytics: no site code in events/data/analytics.json yet, usage is not counted")
        return {}
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", code):
        log("analytics: the goatcounter code in events/data/analytics.json is not a site code (letters, numbers and hyphens only), usage is not counted")
        return {}
    return {"goatcounter": code}


def island_doc() -> dict:
    """Daily life for the Today tab: trash days by zone, recycling weeks and the public holidays.

    Depends on: events/data/island.json (kept by hand from the Government's waste calendar and the Official Gazette
    holiday notice, see its "how" note). Past its review_after date the build log warns and the cards say so."""
    if not os.path.exists(ISLAND_JSON):
        return {}
    try:
        with open(ISLAND_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        log("island: events/data/island.json could not be read, the cards are left out")
        return {}
    doc.pop("how", None)
    doc["stale"] = bool(doc.get("review_after")) and dt.date.today().isoformat() > doc["review_after"]
    if doc["stale"]:
        log("island: events/data/island.json passed its review date (%s). Check the new waste calendar and update the file." % doc["review_after"])
    return doc


def storms_doc() -> dict:
    """The storms Bermuda remembers, for the Weather tab: a short list by century, with the source.

    Depends on: events/data/hurricanes.json (kept by hand, see its "how" note). Left out quietly if missing."""
    if not os.path.exists(STORMS_JSON):
        return {}
    try:
        with open(STORMS_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        log("storms: events/data/hurricanes.json could not be read, the card is left out")
        return {}
    doc.pop("how", None)
    return doc


def clubsports_doc() -> dict:
    """Running, cycling, triathlon, sailing and power boats for the Sports tab: who runs each sport, the regular
    sessions and the races of the year.

    Depends on: events/data/clubsports.json (kept by hand, see its "how" note). Past its review_after date the
    build log warns and the page says the details may be out of date."""
    if not os.path.exists(CLUBSPORTS_JSON):
        return {}
    try:
        with open(CLUBSPORTS_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        log("club sports: events/data/clubsports.json could not be read, the sections are left out")
        return {}
    doc.pop("how", None)
    doc["stale"] = bool(doc.get("review_after")) and dt.date.today().isoformat() > doc["review_after"]
    if doc["stale"]:
        log("club sports: events/data/clubsports.json passed its review date (%s). Check the race calendars and update the file." % doc["review_after"])
    return doc


def pickleball_doc() -> dict:
    """Pickleball venues, weekly sessions and events for the Sports tab.

    Depends on: events/data/pickleball.json (kept by hand, see its "how" note). Past its review_after date the
    build log warns and the page says the details may be out of date."""
    if not os.path.exists(PICKLEBALL_JSON):
        return {}
    try:
        with open(PICKLEBALL_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        log("pickleball: events/data/pickleball.json could not be read, the section is left out")
        return {}
    doc.pop("how", None)
    doc["stale"] = bool(doc.get("review_after")) and dt.date.today().isoformat() > doc["review_after"]
    if doc["stale"]:
        log("pickleball: events/data/pickleball.json passed its review date (%s). Check the association website and update the file." % doc["review_after"])
    return doc


# Studios that book through TeamUp: the id used in events/data/yoga.json, then the provider number in the studio's
# TeamUp address (goteamup.com/p/<number>-<name>/).
YOGA_TEAMUP = {"shamana": "7167098", "salt": "7577870"}
YOGA_LIVE_V = 1  # format number of events/data/yoga_live.json
YOGA_DAYS = 8  # how many days ahead to keep, today included


def yoga_teamup(provider: str, first: dt.date, last: dt.date, get=None) -> list:
    """The classes one TeamUp studio lists from first to last, as [{date, start, end, name, with, venue}].

    Depends on: the internet (goteamup.com/api/v2/events, the public data service behind every TeamUp booking page).
    The service lists a studio's classes oldest first, a page at a time. It is first asked for the date range
    directly, under the few names that filter could have; an answer only counts if its classes really fall in the
    range. If none works, the last pages of the full list are read instead, newest last, until they reach back
    past the first date. get is only passed in by tests."""
    import urllib.parse
    import urllib.request

    def fetch(params: dict) -> dict:
        url = "https://goteamup.com/api/v2/events?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) BermudaHub/1.52 (+https://github.com/mkatzsch/bermuda-hub)",
                                                   "Accept": "application/json", "TeamUp-Provider-ID": provider, "TeamUp-Request-Mode": "customer"})
        with urllib.request.urlopen(req, timeout=40) as r:
            return json.loads(r.read().decode("utf-8", "replace"))

    get = get or fetch
    a, b = first.isoformat(), last.isoformat()
    base = {"page_size": 200, "expand": "instructors,venue"}
    inside = lambda rows: [e for e in rows if a <= (e.get("starts_at") or "")[:10] <= b]
    rows = None
    for lo, hi in (("starts_at_gte", "starts_at_lte"), ("starts_at__gte", "starts_at__lte"), ("start_date", "end_date"), ("startdate", "enddate"), ("starts_at_min", "starts_at_max")):
        try:
            doc = get(dict(base, **{lo: a + "T00:00:00", hi: b + "T23:59:59"}))
        except Exception:
            continue
        got = doc.get("results") or []
        if got and len(inside(got)) == len(got) and not doc.get("next"):
            rows = got
            break
    if rows is None:  # no filter was understood: walk back from the end of the whole list
        doc = get(dict(base, page=1))
        pages = max(1, -(-int(doc.get("count") or 0) // 200))
        rows = []
        for page in range(pages, max(0, pages - 8), -1):
            got = (get(dict(base, page=page)) if page > 1 else doc).get("results") or []
            rows = got + rows
            if not got or min((e.get("starts_at") or "9")[:10] for e in got) < a:
                break
    out = []
    for e in inside(rows):
        venue = e.get("venue") if isinstance(e.get("venue"), dict) else {}
        if e.get("status") != "active" or e.get("is_appointment") or venue.get("is_online"):
            continue
        who = [str(i.get("name") or "").strip().split(" ")[0].title() for i in (e.get("instructors") if isinstance(e.get("instructors"), list) else [])]
        out.append({"date": e["starts_at"][:10], "start": e["starts_at"][11:16], "end": (e.get("ends_at") or e["starts_at"])[11:16],
                    "name": re.sub(r"\s+", " ", str(e.get("name") or "")).strip(), "with": " and ".join(w for w in who if w),
                    "venue": re.sub(r"\s+", " ", str(venue.get("name") or "")).strip()})
    return sorted(out, key=lambda x: (x["date"], x["start"], x["name"]))


def yoga_collect(force: bool = False) -> None:
    """Save the coming week of classes at the studios in YOGA_TEAMUP.

    Depends on: yoga_teamup above and the internet. Writes: events/data/yoga_live.json.
    Runs once a day at most unless forced (--yoga). A studio that cannot be read keeps the classes saved before."""
    today = dt.date.today()
    old = {}
    if os.path.exists(YOGA_LIVE_JSON):
        try:
            with open(YOGA_LIVE_JSON, encoding="utf-8") as f:
                old = json.load(f)
        except ValueError:
            old = {}
    if not force and old.get("read") == today.isoformat() and old.get("v") == YOGA_LIVE_V:
        return
    studios, notes = {}, []
    for sid, provider in YOGA_TEAMUP.items():
        try:
            studios[sid] = yoga_teamup(provider, today, today + dt.timedelta(days=YOGA_DAYS - 1))
            notes.append("%s %d" % (sid, len(studios[sid])))
        except Exception as e:
            kept = [c for c in (old.get("studios") or {}).get(sid, []) if c.get("date", "") >= today.isoformat()]
            studios[sid] = kept
            notes.append("%s not read (%s), %d kept" % (sid, str(e)[:60], len(kept)))
    tmp = YOGA_LIVE_JSON + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"v": YOGA_LIVE_V, "read": today.isoformat(), "days": YOGA_DAYS, "studios": studios}, f, ensure_ascii=False, indent=1)
    os.replace(tmp, YOGA_LIVE_JSON)
    log("yoga: classes for the next %d days: %s" % (YOGA_DAYS, ", ".join(notes)))


def dive_doc() -> dict:
    """Snorkel spots and scuba operators for the Sports tab.

    Depends on: events/data/dive.json (kept by hand, see its "how" note). The snorkel beaches and the wrecks are
    named by their ids in events/data/explore.json, so the page takes their positions from there."""
    if not os.path.exists(DIVE_JSON):
        return {}
    try:
        with open(DIVE_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        log("dive: events/data/dive.json could not be read, the snorkel and scuba sections are left out")
        return {}
    doc.pop("how", None)
    doc["stale"] = bool(doc.get("review_after")) and dt.date.today().isoformat() > doc["review_after"]
    if doc["stale"]:
        log("dive: events/data/dive.json passed its review date (%s). Check the operators and update the file." % doc["review_after"])
    return doc


def yoga_doc() -> dict:
    """Yoga studios, hotel classes, weekly timetables and special sessions for the Sports tab.

    Depends on: events/data/yoga.json (kept by hand, see its "how" note). Past its review_after date the build log
    warns and the page says the details may be out of date."""
    if not os.path.exists(YOGA_JSON):
        return {}
    try:
        with open(YOGA_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        log("yoga: events/data/yoga.json could not be read, the section is left out")
        return {}
    doc.pop("how", None)
    doc["stale"] = bool(doc.get("review_after")) and dt.date.today().isoformat() > doc["review_after"]
    if doc["stale"]:
        log("yoga: events/data/yoga.json passed its review date (%s). Check the studio websites and update the file." % doc["review_after"])
    # classes read from the booking service: only today onward, and a studio with classes counts as fully listed
    doc["live"], doc["live_read"] = [], ""
    try:
        with open(YOGA_LIVE_JSON, encoding="utf-8") as f:
            live = json.load(f)
        today = dt.date.today().isoformat()
        doc["live_read"] = live.get("read", "")
        for sid, rows in (live.get("studios") or {}).items():
            rows = [dict(c, p=sid) for c in rows if c.get("date", "") >= today]
            doc["live"].extend(rows)
            for place in doc.get("places", []):
                if place.get("id") == sid and rows:
                    place["full"] = True
    except (OSError, ValueError):
        pass
    return doc


NOTICES_V = 4  # format number of events/data/notices.json
ROAD_WORDS = ("lane closure", "road closure", "road closed", "road closures", "lane closures", "roadworks", "road works",
              "traffic notice", "traffic advisory", "paving", "detour", "road to close", "road will be closed", "closed to traffic")
ROAD_SEARCHES = ("lane+closure", "road+closure", "road+works")
RG_ROAD_WORDS = ("road", "lane", "traffic", "closure", "closed", "paving", "detour", "bridge", "trench", "roundabout", "causeway")
RG_ROADS = "https://www.royalgazette.com/topic/roadworks/"  # second source for the Roads card
BELCO_MAP = "https://portal.belco.bm/app/outage/outageMap.jsp"
BELCO_PLANNED = "https://portal.belco.bm/outage-centre/scheduled-interruptions.html"
BELCO_PARISHES = ("DEVONSHIRE", "HAMILTON PARISH", "PAGET", "PEMBROKE", "SANDYS", "SMITH'S", "SOUTHAMPTON", "ST. GEORGE'S", "WARWICK")


def rg_roads(page: str, today: dt.date) -> list:
    """Road notices from The Royal Gazette roadworks topic page, as [{title, date, link, src}].

    Depends on: nothing but the page text passed in. Every story address on the site carries its date
    (/section/part/article/YYYYMMDD/name/), so the date is read from the address and the title from the link
    text. A link whose text is missing or runs on into the summary gets its title from the address instead.
    Only the last ten days are kept. Titles, dates and links only, never the story."""
    import html as htmllib
    found = {}
    pat = r'<a\b[^>]*href="((?:https://(?:www\.)?royalgazette\.com)?/[a-z0-9-]+/[a-z0-9-]+/article/(20\d{6})/([a-z0-9-]+)/?)"[^>]*>(.*?)</a>'
    for m in re.finditer(pat, page, flags=re.S | re.I):
        href, ymd, slug, inner = m.groups()
        text = re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", inner))).strip()
        link = href if href.startswith("http") else "https://www.royalgazette.com" + href
        if not 12 <= len(text) <= 120:
            text = ""
        if link not in found or (text and not found[link][0]):
            found[link] = (text, ymd, slug)
    out = []
    for link, (text, ymd, slug) in found.items():
        try:
            day = dt.date(int(ymd[:4]), int(ymd[4:6]), int(ymd[6:]))
        except ValueError:
            continue
        if not 0 <= (today - day).days <= 10:
            continue
        title = text or slug.replace("-", " ").capitalize()
        if "/opinion/" in link or "letter" in link:  # readers' letters about roads are not notices
            continue
        if not any(w in title.lower() for w in RG_ROAD_WORDS):  # the page also links to unrelated stories
            continue
        out.append({"title": title, "date": day.isoformat(), "link": link, "src": "The Royal Gazette"})
    return out


def notices_collect(force: bool = False) -> None:
    """Save the road closure notices and a snapshot of the BELCO outage pages.

    Depends on: the internet. Roads: bernews.com and The Royal Gazette roadworks page, which both publish the
    Ministry of Public Works traffic notices (the Government's own alerts page cannot be read without a
    browser). Power: portal.belco.bm.
    Writes: events/data/notices.json. Only titles, dates and links are kept for the road notices.
    Runs at most every 30 minutes unless forced (--notices). Each half keeps its saved copy if its read fails."""
    import email.utils
    import html as htmllib
    import urllib.request
    import xml.etree.ElementTree as ET
    now = dt.datetime.now()
    old = {}
    if os.path.exists(NOTICES_JSON):
        try:
            with open(NOTICES_JSON, encoding="utf-8") as f:
                old = json.load(f)
        except ValueError:
            old = {}
    try:
        fresh = (now - dt.datetime.fromisoformat(old.get("read", "2000-01-01T00:00:00"))).total_seconds() < 1800
    except ValueError:
        fresh = False
    if not force and fresh and old.get("v") == NOTICES_V:
        return

    def get(url: str) -> bytes:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) BermudaHub/1.79 (+https://github.com/mkatzsch/bermuda-hub)"})
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.read()

    def plain(blob: bytes) -> str:
        text = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", blob.decode("utf-8", "replace"))
        return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", text))).strip()

    roads, said = {}, []
    for q in ROAD_SEARCHES:  # the site's own search, as a feed: newest matching stories with their dates
        try:
            feed = get("https://bernews.com/?s=%s&feed=rss2" % q)
            a, b = feed.find(b"<rss"), feed.rfind(b"</rss>")
            n = 0
            for it in ET.fromstring(feed[a:b + 6] if a >= 0 and b > a else feed).iter("item"):
                title = re.sub(r"\s+", " ", htmllib.unescape(it.findtext("title") or "")).strip()
                link = (it.findtext("link") or "").strip()
                try:
                    day = email.utils.parsedate_to_datetime(it.findtext("pubDate") or "").date()
                except (TypeError, ValueError):
                    continue
                if not link.startswith("https://bernews.com/") or (now.date() - day).days > 10:
                    continue
                if any(w in title.lower() for w in ROAD_WORDS):
                    roads[link] = {"title": title, "date": day.isoformat(), "link": link, "src": "Bernews"}
                    n += 1
            said.append("%s %d" % (q, n))
        except Exception as e:
            said.append("%s failed (%s)" % (q, str(e)[:50]))
    try:
        got = rg_roads(get(RG_ROADS).decode("utf-8", "replace"), now.date())
        for r in got:
            roads[r["link"]] = r
        said.append("royal gazette %d" % len(got))
    except Exception as e:
        said.append("royal gazette failed (%s)" % str(e)[:50])
    road_ok = any("failed" not in x for x in said)
    belco_ctx = None
    try:  # BELCO's server leaves out part of its certificate chain. Windows can complete it; Python alone cannot.
        import ssl
        try:
            import truststore
        except ImportError:
            from pip._vendor import truststore
        belco_ctx = truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    except Exception as e:
        said.append("no Windows certificate checking (%s)" % str(e)[:40])

    frame = {"ok": None}  # may the outage map be shown inside another page? Read from the reply's own headers

    def belco(url: str) -> bytes:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) BermudaHub/1.82 (+https://github.com/mkatzsch/bermuda-hub)"})
        with urllib.request.urlopen(req, timeout=40, context=belco_ctx) as r:
            if url == BELCO_MAP:
                csp = (r.headers.get("Content-Security-Policy") or "").lower()
                frame["ok"] = not r.headers.get("X-Frame-Options") and "frame-ancestors" not in csp
            return r.read()

    power = None
    try:
        text = plain(belco(BELCO_MAP))
        counts = {}
        for name in BELCO_PARISHES:
            m = re.search(r"(\d[\d,]*)\s+" + re.escape(name) + r"\b", text, flags=re.I)
            if m:
                counts[name.title().replace("'S", "'s")] = int(m.group(1).replace(",", ""))
        total = re.search(r"(\d[\d,]*)\s+Total Customers Out", text, flags=re.I)
        stamp = re.search(r"Map Updated:?\s*([A-Z][a-z]{2} \d{1,2}, 20\d\d\s*-\s*\d{1,2}:\d\d\s*[AP]M)", text)
        if len(counts) == len(BELCO_PARISHES) and total:
            power = {"total": int(total.group(1).replace(",", "")), "parishes": {k: v for k, v in counts.items() if v}, "map_updated": stamp.group(1) if stamp else ""}
        else:
            said.append("belco map: layout not recognised (%d parishes read)" % len(counts))
    except Exception as e:
        said.append("belco map failed (%s)" % str(e)[:50])
    planned = old.get("planned")
    try:
        low = plain(belco(BELCO_PLANNED)).lower()
        planned = False if "no scheduled interruptions" in low else None  # None: something may be listed, the Hub cannot tell what
    except Exception as e:
        said.append("belco planned failed (%s)" % str(e)[:50])
    doc = {"v": NOTICES_V, "read": now.isoformat(timespec="seconds"),
           "roads": sorted(roads.values(), key=lambda x: x["date"], reverse=True)[:8] if road_ok else old.get("roads", []),
           "roads_read": now.isoformat(timespec="seconds") if road_ok else old.get("roads_read", ""),
           "power": power, "planned": planned, "belco_map": BELCO_MAP, "belco_planned": BELCO_PLANNED, "belco_frame": frame["ok"]}
    tmp = NOTICES_JSON + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    os.replace(tmp, NOTICES_JSON)
    log("notices: %d road notices (%s); power %s" % (len(doc["roads"]), ", ".join(said), ("%d customers out" % power["total"]) if power else "not read"))


def notices_doc() -> dict:
    """The saved road notices and power snapshot for the page. Empty when nothing is saved."""
    if not os.path.exists(NOTICES_JSON):
        return {}
    try:
        with open(NOTICES_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        return {}
    doc.pop("v", None)
    return doc


BIOS_V = 2  # format number of events/data/bios_news.json
BIOS_FEED = "https://bios.asu.edu/taxonomy/term/26/feed"
BIOS_EVENTS = "https://bios.asu.edu/about/events"


def bios_collect(force: bool = False) -> None:
    """Save the latest headlines from BIOS, and whether BIOS lists any public events.

    Depends on: the internet (bios.asu.edu: the feed of its newsletter, Currents, and its events page).
    Writes: events/data/bios_news.json. Only the title, date and link of each story are kept.
    Runs once a day at most unless forced (--bios). Any failure keeps the copy already saved."""
    import email.utils
    import html as htmllib
    import urllib.request
    import xml.etree.ElementTree as ET
    today = dt.date.today()
    old = {}
    if os.path.exists(BIOS_JSON):
        try:
            with open(BIOS_JSON, encoding="utf-8") as f:
                old = json.load(f)
        except ValueError:
            old = {}
    if not force and old.get("read") == today.isoformat() and old.get("v") == BIOS_V:
        return

    def get(url: str) -> bytes:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) BermudaHub/1.75 (+https://github.com/mkatzsch/bermuda-hub)"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read()

    items = []
    feed = get(BIOS_FEED)
    a, b = feed.find(b"<rss"), feed.rfind(b"</rss>")  # the feed has other text before its opening line, which a strict reader refuses
    if a >= 0 and b > a:
        feed = feed[a:b + 6]
    for it in ET.fromstring(feed).iter("item"):
        title = re.sub(r"\s+", " ", htmllib.unescape(it.findtext("title") or "")).strip()
        link = (it.findtext("link") or "").strip()
        try:
            day = email.utils.parsedate_to_datetime(it.findtext("pubDate") or "").date().isoformat()
        except (TypeError, ValueError):
            day = ""
        if title and link.startswith("https://") and day:
            items.append({"title": title, "date": day, "link": link})
    if not items:
        log("bios: no stories found in the feed, the saved copy stays as it is")
        return
    items.sort(key=lambda x: x["date"], reverse=True)
    events = old.get("events")
    try:  # the events page says so in plain words when nothing is listed
        page = re.sub(r"<[^>]+>", " ", get(BIOS_EVENTS).decode("utf-8", "replace"))
        low = re.sub(r"\s+", " ", page.lower())
        events = False if ("no events available" in low or "check back for upcoming events" in low) else None  # None: cannot tell
    except Exception as e:
        log("bios: the events page could not be read (%s)" % str(e)[:80])
    tmp = BIOS_JSON + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"v": BIOS_V, "read": today.isoformat(), "feed": BIOS_FEED, "events_page": BIOS_EVENTS, "events": events, "items": items[:12]}, f, ensure_ascii=False, indent=1)
    os.replace(tmp, BIOS_JSON)
    log("bios: %d headlines, newest %s%s" % (len(items[:12]), items[0]["date"], "" if events is False else ", and the events page may list something"))


def bios_doc() -> dict:
    """The saved BIOS headlines for the page. Empty when nothing is saved."""
    if not os.path.exists(BIOS_JSON):
        return {}
    try:
        with open(BIOS_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        return {}
    return {"read": doc.get("read", ""), "events": doc.get("events"), "events_page": doc.get("events_page"), "items": (doc.get("items") or [])[:8]}


AE_V = 1  # format number of events/data/atlantic_explorer.json. Raise it whenever the reader or these tables change.
AE_PAGE = "https://bios.asu.edu/ship-ops/cruise-schedule"
AE_MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
AE_YARD = ("SHIPYARD", "SHPYRD", "SHIPYRD")
AE_PORT = ("MAINT", "FUEL", "INSP", "TOUR", "PORT", "PARTY", "CONTINGENCY", "NY DAY", "CHRISTMAS", "BOXING", "HOLIDAY", "CANCX",
           "GOOD FRIDAY", "LABOUR", "EMANCIP", "SOMERS", "HEROES", "REMEMBRANCE", "BERMUDA DAY")
AE_CRUISES = {"BATS": "BATS", "HYDRO": "Hydrostation S", "B-VAL": "BATS validation", "BATS/B-VAL": "BATS and BATS validation",
              "PEDROSA": "Oceanic Flux Program", "NOPP2-GIW": "Global Internal Waves study", "NOPP2": "Global Internal Waves study"}


def ae_kind(raw: str) -> tuple:
    """Sorts one schedule cell: away (at sea), yard (away at a shipyard), move (shifting, loading or unloading in
    Bermuda) or port. Returns the kind and a plain label. Anything not recognised keeps the schedule's own words."""
    t = re.sub(r"^\s*\d{4}[A-Z]?\s*(/\s*)?", "", raw).strip()  # a leading cruise number is not the activity
    u = t.upper()
    if not u:
        return "port", "nothing listed"
    if any(k in u for k in AE_YARD):
        return "yard", "on the way to the shipyard" if "TRST" in u or "TRANSIT" in u else "at the shipyard"
    if any(k in u for k in AE_PORT):
        if "CANCX" in u:
            return "port", "cruise cancelled"
        if u == "MAINT":
            return "port", "maintenance"
        if u == "FUEL":
            return "port", "fuelling"
        if "INSP" in u:
            return "port", "inspection"
        return "port", '"%s"' % t
    if re.search(r"MOBE|\bMOB\b|SHIFT", u):
        if "STGRG" in u.replace(" ", "").replace(".", ""):
            return "move", "shifting to St George's"
        if "SHIFT BIOS" in u:
            return "move", "shifting back to the BIOS dock"
        load = "unloading" if "DEMOB" in u else "loading for the next cruise"
        return "move", ("shifting and " + load) if "SHIFT" in u else load
    if "TRANSIT" in u or "TRST" in u:
        return "away", "on passage"
    return "away", AE_CRUISES.get(u, '"%s"' % t)


def ae_grid(chars: list, year: int) -> dict:
    """chars: (x0, top, x1, bottom, text) for every character on the first page, as pdfplumber gives them.
    The page is a calendar grid: month names across the top, day numbers down the left. Each character is
    placed in the column and row its centre falls in. Returns {iso date: cell text}."""
    lines = {}
    for c in chars:
        lines.setdefault(round((c[1] + c[3]) / 2), []).append(c)
    heads, days, first = [], {}, 0.0
    for y in sorted(lines):
        row = sorted(lines[y])
        low = "".join(c[4] for c in row).lower().replace(" ", "")
        if not heads and all(m in low for m in AE_MONTHS):
            solid, pos = [c for c in row if c[4] != " "], 0
            for m in AE_MONTHS:  # the centre of each month name
                i = low.index(m, pos)
                heads.append((solid[i][0] + solid[i + len(m) - 1][2]) / 2)
                pos = i + len(m)
            first = heads[0] - (heads[11] - heads[0]) / 22
            continue
        if heads:
            lead = "".join(c[4] for c in row if c[2] < first).strip()
            if re.fullmatch(r"\d{1,2}", lead) and int(lead) == len(days) + 1:
                days[int(lead)] = sum((c[1] + c[3]) / 2 for c in row) / len(row)
    if len(heads) != 12 or len(days) < 28:
        raise ValueError("grid not recognised: %d months, %d days" % (len(heads), len(days)))
    half = (heads[11] - heads[0]) / 22
    edges = [heads[0] - half] + [(heads[i] + heads[i + 1]) / 2 for i in range(11)] + [heads[11] + half]
    last = max(days)
    pitch = (days[last] - days[1]) / (last - 1)
    cells = {}
    for c in chars:
        cx, cy = (c[0] + c[2]) / 2, (c[1] + c[3]) / 2
        if not (edges[0] < cx < edges[12]) or cy < days[1] - pitch / 2 or cy > days[last] + pitch / 2:
            continue
        m = max(i for i in range(12) if edges[i] <= cx)
        d = min(days, key=lambda k: abs(days[k] - cy))
        cells.setdefault((m + 1, d), []).append((c[0], c[4]))
    out = {}
    for (m, d), cs in cells.items():
        try:
            day = dt.date(year, m, d)
        except ValueError:
            continue
        text = re.sub(r"\s+", " ", "".join(t for _, t in sorted(cs))).strip()
        if text:
            out[day.isoformat()] = text
    return out


def ae_collect(force: bool = False) -> None:
    """Save the R/V Atlantic Explorer cruise schedule.

    Depends on: the internet (bios.asu.edu, which posts one schedule PDF per year and replaces it when plans
    change) and the pdfplumber package. Writes: events/data/atlantic_explorer.json.
    Runs once a day at most unless forced (--ae). Any failure keeps the copy already saved."""
    import io
    import urllib.parse
    import urllib.request
    today = dt.date.today()
    old = {}
    if os.path.exists(AE_JSON):
        try:
            with open(AE_JSON, encoding="utf-8") as f:
                old = json.load(f)
        except ValueError:
            old = {}
    if not force and old.get("read") == today.isoformat() and old.get("v") == AE_V:
        return
    try:
        import pdfplumber
    except ImportError:
        log("atlantic explorer: pdfplumber is not installed, the saved copy stays as it is")
        return

    def get(url: str) -> bytes:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) BermudaHub/1.74 (+https://github.com/mkatzsch/bermuda-hub)"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read()

    page = get(AE_PAGE).decode("utf-8", "replace")
    links = {}
    for m in re.finditer(r'<a[^>]+href="([^"]+\.pdf)"[^>]*>(.*?)</a>', page, flags=re.I | re.S):
        label = re.sub(r"<[^>]+>|&nbsp;", " ", m.group(2))
        y = re.search(r"\b(20\d\d)\s+Cruise\s+Schedule", label, flags=re.I)
        if y and int(y.group(1)) not in links:
            links[int(y.group(1))] = urllib.parse.urljoin(AE_PAGE, m.group(1))
    days, sources, updated = {}, {}, ""
    for year in (today.year, today.year + 1):
        if year not in links:
            continue
        with pdfplumber.open(io.BytesIO(get(links[year]))) as pdf:
            first = pdf.pages[0]
            title = re.search(r"SCHEDULE\s+([A-Z][a-z]+ \d{1,2}, 20\d\d)", first.extract_text() or "")
            grid = ae_grid([(c["x0"], c["top"], c["x1"], c["bottom"], c["text"]) for c in first.chars], year)
        days.update(grid)
        sources[str(year)] = links[year]
        if year == today.year and title:
            updated = title.group(1)
    if len(days) < 100:
        log("atlantic explorer: only %d days read from the schedule, the saved copy stays as it is" % len(days))
        return
    tmp = AE_JSON + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"v": AE_V, "read": today.isoformat(), "page": AE_PAGE, "sources": sources, "updated": updated, "days": dict(sorted(days.items()))}, f, ensure_ascii=False, indent=1)
    os.replace(tmp, AE_JSON)
    log("atlantic explorer: %d days read from the %s schedule%s" % (len(days), " and ".join(sorted(sources)), (", dated " + updated) if updated else ""))


def ae_doc(ahead: int = 60) -> dict:
    """The ship's schedule for the page: from yesterday on, joined into spans. Days at sea in a row are one
    trip, named by the cruises it covers in order. Empty when nothing is saved or the saved year is over."""
    if not os.path.exists(AE_JSON):
        return {}
    try:
        with open(AE_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        return {}
    days = doc.get("days") or {}
    if not days:
        return {}
    today = dt.date.today()
    upto = dt.date.fromisoformat(max(days))
    spans, d = [], today - dt.timedelta(days=1)
    start = dt.date.fromisoformat(min(days))
    while d > start and ae_kind(days.get(d.isoformat(), ""))[0] == ae_kind(days.get((d - dt.timedelta(days=1)).isoformat(), ""))[0] == "away":
        d -= dt.timedelta(days=1)  # a trip already under way is shown from the day it began
    end = min(upto, today + dt.timedelta(days=ahead))
    while d <= end:
        raw = days.get(d.isoformat(), "")
        kind, label = ae_kind(raw)
        last = spans[-1] if spans else None
        if last and last["k"] == kind and (kind in ("away", "yard") or last["t"][-1] == label):
            last["b"] = d.isoformat()
            if label not in last["t"]:
                last["t"].append(label)
        else:
            spans.append({"a": d.isoformat(), "b": d.isoformat(), "k": kind, "t": [label]})
        d += dt.timedelta(days=1)
    src = (doc.get("sources") or {}).get(str(today.year)) or doc.get("page")
    return {"updated": doc.get("updated", ""), "read": doc.get("read", ""), "source": src, "page": doc.get("page"), "upto": upto.isoformat(), "spans": spans}



def ships_doc() -> dict:
    """The saved week of ship arrivals for the page, dropped once the week it covers is over."""
    if not os.path.exists(SHIPS_JSON):
        return {}
    try:
        with open(SHIPS_JSON, encoding="utf-8") as f:
            doc = json.load(f)
        if (dt.date.today() - dt.date.fromisoformat(doc.get("week", "2000-01-01"))).days > 6:
            return {}
        return doc
    except ValueError:
        return {}


def explore_doc() -> dict:
    fp = os.path.join(EVENTS, "data", "explore.json")
    if not os.path.exists(fp):
        return {}
    try:
        with open(fp, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        return {}
    try:  # web photos found by photos_collect, each with its credit and licence
        with open(os.path.join(EVENTS, "data", "explore_photos.json"), encoding="utf-8") as f:
            photos = json.load(f)
        for s in doc.get("sites", []):
            if s.get("id") in photos:
                s["photo"] = photos[s["id"]]
    except (OSError, ValueError):
        pass
    try:  # our own photos (own_photos.json). A photo is shown only when its file is in site/places
        with open(OWN_PHOTOS_JSON, encoding="utf-8") as f:
            own = (json.load(f) or {}).get("sites") or {}
        for s in doc.get("sites", []):
            e = own.get(s.get("id")) or {}
            pics = [{"u": "places/" + x["f"], "cap": x.get("cap", ""), "w": x.get("w"), "h": x.get("h")}
                    for x in e.get("photos") or [] if x.get("f") and os.path.isfile(os.path.join(PLACE_PHOTOS, x["f"]))]
            if pics:
                s["own"] = pics
                if e.get("web_first"):
                    s["webfirst"] = 1
    except (OSError, ValueError):
        pass
    ae = ae_doc()
    trips = [x for x in ae.get("spans", []) if x["k"] == "away" and x["b"] >= dt.date.today().isoformat()][:6]
    if trips:  # the research ship's own card lists her coming sailings, from the saved BIOS schedule
        def nice(iso: str) -> str:
            d = dt.date.fromisoformat(iso)
            return "%s %d %s" % (d.strftime("%a"), d.day, d.strftime("%b"))
        lines = [("%s: %s" % (nice(x["a"]), ", ".join(x["t"]))) if x["a"] == x["b"] else ("%s to %s: %s" % (nice(x["a"]), nice(x["b"]), ", ".join(x["t"]))) for x in trips]
        lines.append("Scheduled days at sea from the BIOS cruise schedule%s. Plans change with weather and tide." % ((" dated " + ae["updated"]) if ae.get("updated") else ""))
        for s in doc.get("sites", []):
            if s.get("id") == "sci-atlantic-explorer":
                s["sections"] = [["Coming sailings", lines]] + [x for x in (s.get("sections") or []) if x[0] != "Coming sailings"]
    news = bios_doc().get("items", [])[:5]
    if news:  # the BIOS card lists the newest headlines from its own newsletter
        def day(iso: str) -> str:
            d = dt.date.fromisoformat(iso)
            return "%d %s %d" % (d.day, d.strftime("%B"), d.year)
        for s in doc.get("sites", []):
            if s.get("id") == "sci-bios":
                s["sections"] = [x for x in (s.get("sections") or []) if x[0] != "Latest from BIOS"] + [["Latest from BIOS", ["%s (%s)" % (n["title"], day(n["date"])) for n in news] + ["Headlines from Currents, the BIOS newsletter. The Ocean tab links to each story."]]]
    return doc


PHOTOS_JSON = os.path.join(EVENTS, "data", "explore_photos.json")  # one web photo per Explore place, with its credit
PHOTOS_REPORT = os.path.join(EVENTS, "data", "photos_report.json")  # what the photo collector found and did not find
PHOTO_LICENCES = ("cc0", "cc-by", "cc-by-sa", "cc-by-nc", "cc-by-nc-sa")  # iNaturalist codes that allow reuse and resizing
PHOTO_GENERIC = {"fort", "beach", "park", "house", "church", "bermuda", "island", "islands", "point", "battery", "nature",
                 "reserve", "museum", "historic", "cemetery", "national", "trust", "saint", "royal", "naval", "with",
                 "from", "that", "this", "near", "town", "road", "hill", "site", "wreck", "ruins", "ruin", "trail",
                 "walk", "gardens", "garden", "burial", "ground", "memorial", "tower", "station", "bridge", "cove"}


def photos_collect(force: bool = False) -> None:
    """Find a reusable photo for Field guide species and Explore places that have none.

    Depends on: the internet (api.inaturalist.org, en.wikipedia.org, commons.wikimedia.org), events/data/fieldguide.json
    and events/data/explore.json. Only photos whose licence allows reuse are taken (Creative Commons without the
    no changes clause, or public domain), and the credit and licence are saved with each one. Nothing is taken from
    news or tourism sites.
    Writes: events/data/fieldguide.json (an "alt" photo on a species iNaturalist has no shared photo for) and
    site/guide/<species number>.jpg, events/data/explore_photos.json, and events/data/photos_report.json.
    Runs when forced (--photos), or once every 30 days on a collecting run. Any failure keeps what is saved."""
    import html as htmllib
    import io
    import time
    import urllib.parse
    import urllib.request
    today = dt.date.today()
    report = {}
    if os.path.exists(PHOTOS_REPORT):
        try:
            with open(PHOTOS_REPORT, encoding="utf-8") as f:
                report = json.load(f)
        except ValueError:
            report = {}
    if not force and report.get("run") and (today - dt.date.fromisoformat(report["run"])).days < 30:
        return

    def get(url: str, binary: bool = False, pause: float = 0.5):
        last = None
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": GUIDE_AGENT})
                with urllib.request.urlopen(req, timeout=30) as r:
                    data = r.read()
                time.sleep(pause)
                return data if binary else json.loads(data.decode("utf-8"))
            except Exception as e:  # network trouble of any kind: wait and try again
                last = e
                time.sleep(3 * (attempt + 1))
        raise last

    def plain(v: str, n: int = 80) -> str:
        t = re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", v or ""))).strip()
        return t if len(t) <= n else t[:n - 1].rstrip() + "…"

    def commons(params: str) -> list:
        """Files from Wikimedia Commons with a licence that allows reuse: [{title, thumb, page, by, lic, text}]."""
        j = get("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo"
                "&iiprop=url|extmetadata|mime&iiurlwidth=640&" + params)
        pages = sorted((j.get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
        out = []
        for p in pages:
            ii = (p.get("imageinfo") or [{}])[0]
            md = ii.get("extmetadata") or {}
            lic = plain((md.get("LicenseShortName") or {}).get("value", ""), 40)
            low = lic.lower()
            ok = (low.startswith("cc") and "nd" not in low) or low.startswith("public domain") or low in ("pd", "cc0")
            if not ok or ii.get("mime") != "image/jpeg" or not ii.get("thumburl"):
                continue
            if re.search(r"\b(map|stamp|chart|plan|logo|flag)\b", re.sub(r"[^a-z]", " ", p.get("title", "").lower())):
                continue  # drawings and maps are not photos of the place
            out.append({"title": p.get("title", ""), "thumb": ii["thumburl"], "page": ii.get("descriptionurl", ""),
                        "by": plain((md.get("Artist") or {}).get("value", "")) or "Unknown author", "lic": lic,
                        "text": (p.get("title", "") + " " + plain((md.get("ImageDescription") or {}).get("value", ""), 400) + " "
                                 + plain((md.get("Categories") or {}).get("value", ""), 400)).lower()})
        return out

    def wiki_image(title: str):
        """The lead picture of a Wikipedia article, if it lives on Commons under a reusable licence."""
        j = get("https://en.wikipedia.org/w/api.php?action=query&format=json&redirects=1&prop=pageimages&piprop=name&titles="
                + urllib.parse.quote(title))
        for p in (j.get("query") or {}).get("pages", {}).values():
            if p.get("pageimage"):
                hits = commons("titles=" + urllib.parse.quote("File:" + p["pageimage"]))
                return hits[0] if hits else None
        return None

    def words(name: str) -> set:
        return {w for w in re.sub(r"[^a-z0-9 ]", " ", name.lower().replace("'", "")).split() if len(w) >= 4 and w not in PHOTO_GENERIC}

    # ---- Field guide species with no photo
    sp_found = sp_missing = 0
    missing_species = []
    try:
        with open(GUIDE_JSON, encoding="utf-8") as f:
            guide = json.load(f)
    except (OSError, ValueError):
        guide = {}
    species = guide.get("sp") or {}
    need = [sid for sid, sp in species.items() if not sp.get("pu") and (force or sp.get("altdt", "") < (today - dt.timedelta(days=30)).isoformat())]
    try:
        from PIL import Image
    except ImportError:
        Image = None
    os.makedirs(GUIDE_PHOTOS, exist_ok=True)
    try:
        for i in range(0, len(need), 30):
            batch = need[i:i + 30]
            alt = {}
            j = get(GUIDE_API + "taxa/" + ",".join(batch), pause=1.1)
            for x in j.get("results", []):
                for tp in x.get("taxon_photos") or []:
                    ph = tp.get("photo") or {}
                    if ph.get("license_code") in PHOTO_LICENCES and ph.get("medium_url"):
                        alt[str(x.get("id"))] = {"u": ph["medium_url"], "at": ph.get("attribution", ""), "id": ph.get("id")}
                        break
            for sid in batch:
                sp = species[sid]
                sp["altdt"] = today.isoformat()
                if sid not in alt and sp.get("w"):
                    hit = wiki_image(sp["w"])
                    if hit:
                        alt[sid] = {"u": hit["thumb"], "at": "(c) %s, %s, via Wikimedia Commons" % (hit["by"], hit["lic"]), "id": "w" + sid}
                if sid not in alt:
                    sp_missing += 1
                    missing_species.append(sp.get("n") or sp.get("s") or sid)
                    continue
                try:
                    raw = get(alt[sid]["u"], binary=True, pause=0.2)
                    fp = os.path.join(GUIDE_PHOTOS, sid + ".jpg")
                    if Image:
                        im = Image.open(io.BytesIO(raw)).convert("RGB")
                        im.thumbnail((360, 360))
                        im.save(fp, "JPEG", quality=68, optimize=True)
                    else:
                        with open(fp, "wb") as f:
                            f.write(raw)
                    sp["alt"] = alt[sid]
                    sp["pu"], sp["at"], sp["pid"], sp["pf"] = alt[sid]["u"], alt[sid]["at"], alt[sid]["id"], alt[sid]["id"]
                    sp_found += 1
                except Exception:
                    sp_missing += 1
                    missing_species.append(sp.get("n") or sp.get("s") or sid)
            log("photos: field guide %d of %d looked up" % (min(i + 30, len(need)), len(need)))
    except Exception as e:
        log("photos: field guide stopped early (%s), the rest come next run" % str(e)[:120])
    if need and guide:
        tmp = GUIDE_JSON + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(guide, f, ensure_ascii=False)
        os.replace(tmp, GUIDE_JSON)

    # ---- Explore places
    saved = {}
    if os.path.exists(PHOTOS_JSON):
        try:
            with open(PHOTOS_JSON, encoding="utf-8") as f:
                saved = json.load(f)
        except ValueError:
            saved = {}
    sites = explore_doc().get("sites", [])
    pl_found, missing_places = 0, []
    try:
        for s in sites:
            if s.get("kind") in ("art", "turtle", "triangle", "tattoo", "lionfish") or s["id"] in saved:
                continue
            want, hit = words(s["name"]), None
            if not want:
                missing_places.append([s["name"], "name too general to match safely"])
                continue
            for title in (s.get("wiki") or [])[:2]:  # an article counts only when it is about this very place
                tw = words(title)
                if tw and (tw <= want or want <= tw):
                    hit = wiki_image(title)
                    if hit:
                        break
            if not hit:
                for c in commons("generator=search&gsrnamespace=6&gsrlimit=6&gsrsearch=" + urllib.parse.quote(s["name"] + " Bermuda")):
                    name_on_file = re.sub(r"[^a-z0-9]", "", c["title"].lower())  # the file's own name must name the place
                    if "bermuda" in c["text"] and all(w in name_on_file for w in want):
                        hit = c
                        break
            if hit:
                saved[s["id"]] = {"u": hit["thumb"], "page": hit["page"], "by": hit["by"], "lic": hit["lic"]}
                pl_found += 1
            else:
                missing_places.append([s["name"], "nothing reusable found"])
    except Exception as e:
        log("photos: places stopped early (%s), the rest come next run" % str(e)[:120])
    tmp = PHOTOS_JSON + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(saved, f, ensure_ascii=False, indent=1)
    os.replace(tmp, PHOTOS_JSON)
    with open(PHOTOS_REPORT, "w", encoding="utf-8") as f:
        json.dump({"run": today.isoformat(), "species_found": sp_found, "species_missing": missing_species,
                   "places_with_photo": len(saved), "places_found_this_run": pl_found, "places_missing": missing_places},
                  f, ensure_ascii=False, indent=1)
    log("photos: %d species photos found, %d species still without; %d places have a photo (%d new), %d places without" % (
        sp_found, sp_missing, len(saved), pl_found, len(missing_places)))


def fieldguide_collect(force: bool = False) -> None:
    """Save the Field guide so the page never has to ask iNaturalist itself.

    Depends on: the internet (api.inaturalist.org and its photo store). Pillow is used to shrink photos when it
    is installed; without it the small size is downloaded as it is.
    Writes: events/data/fieldguide.json and site/guide/<species number>.jpg.
    Runs once a day at most unless forced (--guide). Any failure keeps the copy already saved."""
    import html as htmllib
    import io
    import time
    import urllib.parse
    import urllib.request
    today = dt.date.today()
    old = {}
    if os.path.exists(GUIDE_JSON):
        try:
            with open(GUIDE_JSON, encoding="utf-8") as f:
                old = json.load(f)
        except ValueError:
            old = {}
    if not force and old.get("updated") == today.isoformat():
        log("field guide: already saved today")
        return
    species = old.get("sp") if isinstance(old.get("sp"), dict) else {}

    def get(url: str, binary: bool = False):
        last = None
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": GUIDE_AGENT})
                with urllib.request.urlopen(req, timeout=30) as r:
                    data = r.read()
                if binary:
                    return data
                time.sleep(1.1)  # iNaturalist asks for about one request a second
                return json.loads(data.decode("utf-8"))
            except Exception as e:  # network trouble of any kind: wait and try again
                last = e
                time.sleep(4 * (attempt + 1))
        raise last

    base = GUIDE_API + "observations/species_counts?place_id=%d&preferred_place_id=%d&locale=en&quality_grade=research" % (
        GUIDE_PLACE, GUIDE_PLACE)
    wanted = (("year", "", 40), ("month", "&month=%d" % today.month, 40), ("endemic", "&endemic=true", 20),
              ("native", "&native=true", 20), ("introduced", "&introduced=true", 20))
    groups, listed, counts = {}, [], {}
    try:
        for grp in GUIDE_GROUPS:
            entry = {}
            for key, extra, n in wanted:
                j = get(base + "&per_page=%d&iconic_taxa=%s%s" % (n, grp, extra))
                rows = []
                for r in j.get("results", []):
                    t = r.get("taxon") or {}
                    if not t.get("id"):
                        continue
                    sid = str(t["id"])
                    sp = species.setdefault(sid, {})
                    sp["n"] = t.get("preferred_common_name") or t.get("name", "")
                    sp["s"] = t.get("name", "")
                    sp["em"] = t.get("preferred_establishment_means") or ""
                    ph = t.get("default_photo") or {}
                    if ph.get("license_code") and ph.get("medium_url"):  # only photos shared under Creative Commons
                        sp["pu"], sp["at"], sp["pid"] = ph["medium_url"], ph.get("attribution", ""), ph.get("id")
                    elif sp.get("alt"):  # no shared default photo: the one photos_collect found stays
                        sp["pu"], sp["at"], sp["pid"] = sp["alt"]["u"], sp["alt"]["at"], sp["alt"]["id"]
                    else:
                        for k in ("pu", "at", "pid"):
                            sp.pop(k, None)
                    w = t.get("wikipedia_url") or ""
                    sp["w"] = urllib.parse.unquote(w.rsplit("/", 1)[-1]).replace("_", " ") if w else ""
                    flags = set(sp.get("o", []))
                    if key in ("endemic", "native", "introduced"):
                        flags.add(key)
                    if sp["em"] in ("endemic", "native", "introduced"):
                        flags.add(sp["em"])
                    sp["o"] = sorted(flags)
                    if key != "month":
                        counts[sid] = max(counts.get(sid, 0), r.get("count", 0))
                    else:
                        counts.setdefault(sid, r.get("count", 0))
                    if sid not in listed:
                        listed.append(sid)
                    rows.append([t["id"], r.get("count", 0)])
                entry[key] = rows
                if key in ("year", "month"):
                    entry[key + "_total"] = j.get("total_results", len(rows))
            groups[grp] = entry
    except Exception as e:
        log("field guide: could not reach iNaturalist (%s), the saved copy stays as it is" % str(e)[:120])
        return
    log("field guide: %d species listed across %d groups" % (len(listed), len(groups)))

    # each species' description and conservation status, thirty at a time, refreshed monthly
    stale = (today - dt.timedelta(days=30)).isoformat()
    need = [sid for sid in listed if "sum" not in species[sid] or species[sid].get("dt", "") < stale]
    try:
        for i in range(0, len(need), 30):
            batch = need[i:i + 30]
            j = get(GUIDE_API + "taxa/" + ",".join(batch) + "?locale=en&preferred_place_id=%d" % GUIDE_PLACE)
            for x in j.get("results", []):
                sp = species.get(str(x.get("id")))
                if sp is None:
                    continue
                txt = re.sub(r"<[^>]+>", "", x.get("wikipedia_summary") or "")
                sp["sum"] = re.sub(r"\s+", " ", htmllib.unescape(txt)).strip()
                cs = x.get("conservation_status") or {}
                sp["cs"] = cs.get("status_name") or GUIDE_STATUS.get((cs.get("status") or "").upper(), "")
            for sid in batch:
                species[sid].setdefault("sum", "")
                species[sid]["dt"] = today.isoformat()
    except Exception as e:
        log("field guide: descriptions stopped early (%s), the rest come next run" % str(e)[:120])

    # the latest sightings, asked again only when a species' count has moved
    need = [sid for sid in listed if "last" not in species[sid] or species[sid].get("lc") != counts.get(sid)]
    done = 0
    try:
        for sid in need[:450]:
            j = get(GUIDE_API + "observations?place_id=%d&taxon_id=%s&quality_grade=research&order=desc&order_by=observed_on&per_page=5"
                    % (GUIDE_PLACE, sid))
            species[sid]["last"] = [[o["observed_on"], o.get("place_guess") or ""] for o in j.get("results", []) if o.get("observed_on")]
            species[sid]["lc"] = counts.get(sid)
            done += 1
            if done % 50 == 0:
                log("field guide: latest sightings %d of %d" % (done, len(need)))
    except Exception as e:
        log("field guide: latest sightings stopped early (%s), the rest come next run" % str(e)[:120])

    # one small photo per species, fetched once and again only if iNaturalist picks a different photo
    os.makedirs(GUIDE_PHOTOS, exist_ok=True)
    try:
        from PIL import Image
    except ImportError:
        Image = None
    got = failed = 0
    for sid in listed:
        sp = species[sid]
        fp = os.path.join(GUIDE_PHOTOS, sid + ".jpg")
        if not sp.get("pu") or (os.path.exists(fp) and sp.get("pf") == sp.get("pid")):
            continue
        try:
            if Image:
                im = Image.open(io.BytesIO(get(sp["pu"], binary=True))).convert("RGB")
                im.thumbnail((360, 360))
                im.save(fp, "JPEG", quality=68, optimize=True)
            else:
                with open(fp, "wb") as f:
                    f.write(get(sp["pu"].replace("/medium.", "/small."), binary=True))
            sp["pf"] = sp.get("pid")
            got += 1
        except Exception:
            failed += 1
        time.sleep(0.15)
    doc = {"updated": today.isoformat(), "month": today.month, "groups": groups, "sp": {sid: species[sid] for sid in listed}}
    tmp = GUIDE_JSON + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False)
    os.replace(tmp, GUIDE_JSON)
    log("field guide: saved %d species, %d new photos%s" % (len(listed), got, ", %d photos failed" % failed if failed else ""))


def guide_doc() -> dict:
    """The saved Field guide for the page, minus the bookkeeping. Depends on: events/data/fieldguide.json, site/guide,
    and (optional) events/data/own_guide.json with its files in site/guide_own."""
    if not os.path.exists(GUIDE_JSON):
        return {}
    try:
        with open(GUIDE_JSON, encoding="utf-8") as f:
            doc = json.load(f)
    except ValueError:
        return {}
    try:  # our own clips and photos (own_guide.json). One is shown only when its file is in site/guide_own
        with open(OWN_GUIDE_JSON, encoding="utf-8") as f:
            own = (json.load(f) or {}).get("species") or {}
    except (OSError, ValueError):
        own = {}
    have = lambda name: bool(name) and os.path.isfile(os.path.join(GUIDE_OWN, name))
    for sid, sp in (doc.get("sp") or {}).items():
        mine = []
        for x in (own.get(sid) or {}).get("media") or []:
            if not have(x.get("f")):
                continue
            m = {"u": "guide_own/" + x["f"], "cap": x.get("cap", ""), "w": x.get("w"), "h": x.get("h")}
            if x["f"].lower().endswith(".mp4"):
                m["v"] = 1
                if have(x.get("poster")):
                    m["p"] = "guide_own/" + x["poster"]
            mine.append(m)
        if mine:
            sp["own"] = mine
        if sp.get("pu") and os.path.exists(os.path.join(GUIDE_PHOTOS, sid + ".jpg")):
            sp["ph"] = 1
        else:
            sp.pop("at", None)
        for k in ("pu", "pid", "pf", "lc", "dt", "alt", "altdt"):
            sp.pop(k, None)
    return doc


def weather_doc() -> dict:
    fp = os.path.join(EVENTS, "data", "weather.json")
    if not os.path.exists(fp):
        return {}
    try:
        with open(fp, encoding="utf-8") as f:
            w = json.load(f)
    except ValueError:
        return {}
    w.pop("raw_pages", None)
    if "now" in w and isinstance(w["now"], dict):
        w["now"].pop("rows", None)
    return w


STORES = {"mp": "MarketPlace", "ld": "Lindo's", "sm": "Supermart", "ml": "Miles", "pr": "Pronto", "prc": "Price Rite", "ar": "Arnold's"}


def best_buys(deals_html: str, n: int = 16) -> dict:
    """This week's best buys from the deals page's own data block, for the List tab."""
    out = {"asof": "", "items": []}
    if not os.path.exists(deals_html):
        return out
    with open(deals_html, encoding="utf-8") as f:
        h = f.read()
    m = re.search(r'<script id="data" type="application/json">(.*?)</script>', h, re.S)
    if not m:
        return out
    try:
        d = json.loads(m.group(1).replace("<\\/", "</"))
    except ValueError:
        return out
    out["asof"] = d.get("asof") or ""
    seen = set()
    for b in d.get("best") or []:
        name = (b.get("n") or "").strip()
        key = name.lower()
        if not name or key in seen:
            continue
        seen.add(key)
        out["items"].append({"store": STORES.get(b.get("s"), b.get("s") or ""), "code": b.get("s") or "", "price": b.get("p") or "",
                             "unit": b.get("u") or "", "name": name, "why": (b.get("w") or "")[:220]})
        if len(out["items"]) >= n:
            break
    return out


FRONT = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>De Rock: the Bermuda everything app</title>
<meta name="description" content="The Bermuda everything app: what is on, grocery deals, weather, ocean, wind sports and places to explore."><meta name="theme-color" content="#170f3a"><meta name="apple-mobile-web-app-title" content="De Rock"><meta name="apple-mobile-web-app-capable" content="yes"><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="apple-touch-icon.png"><meta property="og:title" content="De Rock"><meta property="og:description" content="The Bermuda everything app: what is on, grocery deals, weather, ocean, wind sports and places to explore."><meta property="og:image" content="https://mkatzsch.github.io/bermuda-hub/icon-512.png"><meta property="og:url" content="https://mkatzsch.github.io/bermuda-hub/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800&family=Yellowtail&display=swap">
<style>
:root{color-scheme:dark;--bg:#170f3a;--ink:#fdf3ff;--line:#4b2d8a;--accent:#2af0d9;--accent-ink:#170f3a}
html,body{margin:0;background:var(--bg);color:var(--ink);font:15px Outfit,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
#app{display:flex;flex-direction:column;height:100vh;height:100dvh;overflow:hidden}
header{flex:none;display:flex;align-items:center;gap:14px;padding:22px 16px 10px;border-bottom:1px solid var(--line);position:relative}
/* occasion trim: the same dusk look, with a small dressing on the header. The look is set by the occasions script at the foot of the page. */
#hseason{border:0;background:transparent;font-size:19px;line-height:1;padding:2px 4px;margin-left:-8px;cursor:pointer}
#td-season{margin-bottom:14px;border-color:#ff4fa3}
#td-season ul,#ssdlg ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}
#td-season li b,#ssdlg li b{display:block}
#td-season li span,#ssdlg li span{color:#cdbbea;font-size:13px;display:block}
#ssdlg{border:1.5px solid #4b2d8a;border-radius:20px;background:#1d1146;color:#fdf3ff;padding:16px;width:min(560px,94vw);max-height:88vh;overflow:auto;box-sizing:border-box}
#ssdlg::backdrop{background:rgba(10,6,30,.72)}
#ssdlg h2{margin:0 0 4px;font-size:20px}
#ssdlg h3{margin:16px 0 8px;font-size:14px;color:#2af0d9}
#ssdlg .ssgrp{border-top:1px solid #4b2d8a;padding:12px 0 4px;clear:both}
#ssdlg .ssgrp>summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:8px;font-weight:800;font-size:16px;color:#2af0d9}
#ssdlg summary::-webkit-details-marker{display:none}
#ssdlg .ssgrp>summary i{font-style:normal;font-size:12px;color:#170f3a;background:#2af0d9;border-radius:999px;padding:2px 8px}
#ssdlg .ssgrp>summary::after{content:"Show";margin-left:auto;font-size:12px;font-weight:700;color:#cdbbea;border:1.5px solid #4b2d8a;border-radius:999px;padding:4px 10px}
#ssdlg .ssgrp[open]>summary::after{content:"Hide"}
#ssdlg .ssgrp>ul{margin:12px 0 8px}
#ssdlg .ssmain{border-left:3px solid #ff4fa3;padding-left:10px}
#ssdlg .ssmain summary{cursor:pointer;list-style:none}
#ssdlg .ssmain summary::after{content:"Tap for details";display:block;font-size:12px;color:#2af0d9;margin-top:2px}
#ssdlg .ssmain details[open] summary::after{content:""}
#ssdlg p{margin:0 0 10px;color:#cdbbea;font-size:13px}
#ssdlg li p{margin:4px 0 0;color:#fdf3ff;font-size:14px}
#ssdlg a{color:#2af0d9}
#ssdlg button{border:1.5px solid #4b2d8a;background:transparent;color:#fdf3ff;border-radius:999px;padding:6px 12px;font-family:inherit;font-weight:700;font-size:13px;cursor:pointer;margin-top:6px}
:root[data-season=lights] header{background:linear-gradient(#170f3a,#2b0f45);border-bottom-color:#2b0f45}
:root[data-season=lights] header::after{content:"";position:absolute;left:0;right:0;bottom:-5px;height:10px;pointer-events:none;z-index:3;
  background:radial-gradient(circle,#ff4fa3 3px,transparent 3.6px) 0 0/56px 10px,radial-gradient(circle,#2af0d9 3px,transparent 3.6px) 14px 0/56px 10px,radial-gradient(circle,#fff27a 3px,transparent 3.6px) 28px 0/56px 10px,radial-gradient(circle,#5bdf97 3px,transparent 3.6px) 42px 0/56px 10px;
  filter:drop-shadow(0 0 4px rgba(255,242,122,.55));animation:hubtw 2.4s ease-in-out infinite alternate}
@keyframes hubtw{from{opacity:.55}to{opacity:1}}
@media (prefers-reduced-motion:reduce){:root[data-season=lights] header::after{animation:none}}
:root[data-season=line] header{background:linear-gradient(#111a47,#170f3a);border-bottom-color:transparent}
:root[data-season=line] header::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:3px;pointer-events:none;z-index:3;background:linear-gradient(90deg,#2af0d9,#9fd8ff 35%,#fdf3ff 50%,#9fd8ff 65%,#2af0d9)}
:root[data-season=line] .seg button[aria-pressed=true]{background:#9fe6ff}
h1{font-size:17px;margin:0;font-weight:800;letter-spacing:.01em}
.seg{display:inline-flex;border:1.5px solid var(--line);border-radius:999px;padding:3px;gap:3px;margin-left:auto;max-width:100%;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.seg::-webkit-scrollbar{display:none}
.seg button{border:0;background:transparent;color:var(--ink);font:700 14px inherit;padding:7px 14px;border-radius:999px;cursor:pointer;white-space:nowrap;flex:none}
@media (max-width:640px){header{flex-wrap:wrap;gap:8px 14px}.seg{margin-left:0;width:100%;justify-content:flex-start}}
.seg button[aria-pressed=true]{background:var(--accent);color:var(--accent-ink)}
.seg[hidden],.seg button[hidden]{display:none}
.tabbar{order:99;flex:none;display:flex;background:#170f3a;border-top:1.5px solid var(--line);padding-bottom:env(safe-area-inset-bottom,0px)}
.tabbar button{flex:1 1 0;min-width:0;border:0;border-top:3px solid transparent;background:transparent;color:var(--ink);opacity:.72;font:700 12.5px inherit;padding:11px 2px 12px;min-height:50px;cursor:pointer;white-space:nowrap}
.tabbar button[aria-pressed=true]{opacity:1;color:var(--accent);border-top-color:var(--accent)}
small{opacity:.65}
#hshare{border:1.5px solid var(--line);background:transparent;color:var(--ink);border-radius:999px;padding:5px 14px;font:700 13px inherit;cursor:pointer}
#hshare:hover,#hfind:hover,#hbug:hover{border-color:var(--accent)}
#hbug{border:1.5px solid var(--line);background:transparent;color:var(--ink);border-radius:999px;padding:5px 14px;font:700 13px inherit;cursor:pointer}
#bugw{position:fixed;inset:0;z-index:9999;background:rgba(10,6,30,.72);display:flex;align-items:flex-end;justify-content:center}
#bugw[hidden],#hbug[hidden]{display:none}
#bugf{position:relative;overflow:hidden;background:#211450;border:1.5px solid var(--line);border-radius:18px 18px 0 0;padding:16px 16px calc(16px + env(safe-area-inset-bottom,0px));width:100%;max-width:520px;box-sizing:border-box;color:var(--ink)}
#bugf h2{margin:0 0 4px;font-size:18px}
#bugf p{margin:0 0 10px;font-size:13.5px;color:#cdbbea}
#bugf textarea,#bugf input{display:block;width:100%;box-sizing:border-box;margin:0 0 10px;padding:10px 12px;border-radius:10px;border:1.5px solid var(--line);background:#170f3a;color:var(--ink);font-family:inherit;font-size:16px}
#bugf #bugh{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
.bugb{display:flex;gap:10px;margin-bottom:10px}
.bugb button{flex:1;border-radius:999px;padding:10px;font-family:inherit;font-weight:700;font-size:15px;cursor:pointer;border:1.5px solid var(--line);background:transparent;color:var(--ink)}
.bugb #bugs{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
#bugf #bugn{min-height:18px;color:#ffd166}
.tfixed{color:#cdbbea;font-size:13px;margin:14px 2px}
#hfind{border:1.5px solid var(--line);background:transparent;color:var(--ink);border-radius:999px;padding:5px 14px;font:700 13px inherit;cursor:pointer}
#hs{position:fixed;inset:0;z-index:60;background:#170f3a;color:#fdf3ff;display:flex;flex-direction:column}
#hs .hsbar{flex:none;display:flex;gap:8px;padding:12px 14px;border-bottom:1px solid #4b2d8a}
#hs input{flex:1;min-width:0;font:600 17px inherit;padding:11px 14px;border-radius:14px;border:1.5px solid #4b2d8a;background:#241456;color:#fff}
#hs #hsx{position:static;float:none;margin:0;align-self:center;box-shadow:none}
#hs #hsr{flex:1;overflow-y:auto;padding:6px 14px 40px;max-width:760px;width:100%;margin:0 auto;box-sizing:border-box}
#hs h3{font:800 13px/1.2 Outfit,"Segoe UI",sans-serif;text-transform:uppercase;letter-spacing:.08em;color:#2af0d9;margin:18px 0 6px}
#hs h3 span{color:#cdbbea;font-weight:600}
#hs #hsr button{display:flex;flex-direction:column;gap:2px;width:100%;text-align:left;background:#241456;border:1px solid #3a2378;color:#fff;border-radius:14px;padding:10px 12px;margin:0 0 6px;font:inherit;cursor:pointer}
#hs #hsr button b{font-size:15px}
#hs #hsr button span{font-size:13px;color:#cdbbea}
#hs .hsnote,#hs .hsmore{color:#cdbbea;font-size:14px;margin:14px 2px}
#hs .hsmore{margin:2px 2px 8px;font-size:13px}
.ttip{background:#4d1c63;border:1px solid #ff4fa3;border-radius:18px;padding:12px 44px 12px 16px;position:relative;font-size:14px;line-height:1.45}
.ttip b{display:block;font:700 15px/1.2 Outfit,"Segoe UI",sans-serif;margin-bottom:2px}
.ttip button{position:absolute;top:6px;right:8px;border:0;background:transparent;color:#fdf3ff;font-size:22px;cursor:pointer;padding:4px 8px}
iframe{display:block;width:100%;flex:1 1 auto;min-height:0;border:0}
[hidden]{display:none!important}
#list{flex:1 1 auto;min-height:0;overflow:auto;-webkit-overflow-scrolling:touch;background:linear-gradient(#170f3a,#2a1058 55%,#3d1260)}
#list h2{font:800 20px/1.2 Outfit,"Segoe UI",sans-serif}
#ladd input,#ladd select{background:#241552!important}
#ladd input::placeholder{color:#cdbbea}
#litems:not(:empty),#lbest:not(:empty){background:#241552;border:1px solid #4b2d8a;border-radius:18px;padding:4px 14px}
#list .litem:last-child,#list .bcard:last-child{border-bottom:0}
.litem input{accent-color:#ff4fa3}
.lgroup h3{color:#2af0d9;opacity:1!important}
.lwrap{max-width:720px;margin:0 auto;padding:14px 16px 60px;display:flex;flex-direction:column;gap:12px}
.lnote{color:var(--ink);opacity:.7;font-size:13px;margin:0}
#ladd{display:flex;gap:6px;flex-wrap:wrap}
#ladd input{flex:1 1 180px;font:inherit;padding:10px 12px;border:1.5px solid var(--line);border-radius:10px;background:transparent;color:var(--ink)}
#ladd select{font:inherit;padding:10px;border:1.5px solid var(--line);border-radius:10px;background:transparent;color:var(--ink)}
#ladd button,.lbtns button{font:700 14px inherit;padding:10px 16px;border:0;border-radius:999px;background:var(--accent);color:var(--accent-ink);cursor:pointer}
.lbtns{display:flex;gap:8px}
.lbtns .ghost{background:transparent;color:var(--ink);border:1.5px solid var(--line)}
.lgroup{margin-top:6px}
.lgroup h3{font-size:12px;letter-spacing:.08em;text-transform:uppercase;opacity:.65;margin:10px 0 4px}
.litem{display:flex;align-items:center;gap:10px;padding:10px 4px;border-bottom:1px solid var(--line)}
.litem input{width:22px;height:22px;flex:none}
.litem .n{flex:1;font-size:16px}
.litem.done .n{text-decoration:line-through;opacity:.5}
.litem .p{font-size:13px;opacity:.7;white-space:nowrap}
.litem .x{border:0;background:transparent;color:var(--ink);opacity:.5;font-size:18px;cursor:pointer;padding:4px 8px}
h2{font-size:18px;margin:18px 0 0}
.bcard{display:flex;gap:10px;align-items:flex-start;padding:10px 0;border-bottom:1px solid var(--line)}
.bcard .b{flex:1}
.bcard .b .t{font-weight:700}
.bcard .b .s{font-size:13px;opacity:.75}
.bcard .b .w{font-size:13px;opacity:.65;margin-top:3px}
.bcard button{flex:none;font:700 20px inherit;width:40px;height:40px;border-radius:50%;border:1.5px solid var(--accent);background:transparent;color:var(--accent);cursor:pointer}
.bcard button[disabled]{opacity:.4}
#weather,#explore,#sports,#ocean,#transit{flex:1 1 auto;min-height:0;overflow:auto;-webkit-overflow-scrolling:touch;--w-bg:#170f3a;--w-ink:#fdf3ff;--w-soft:#cdbbea;--w-card:#241552;--w-line:#4b2d8a;--w-sea:#2af0d9;--w-deep:#2af0d9;--w-pink:#ff4fa3;--w-sand:#4d1c63;--w-night-ink:#fdf3ff;--w-water:#16356b;background:linear-gradient(#170f3a,#2a1058 55%,#3d1260);color:var(--w-ink)}
.wwrap{max-width:760px;margin:0 auto;padding:14px 16px 60px;display:flex;flex-direction:column;gap:16px}
.wwarn{background:#ffd166;color:#1b1b1f;border-radius:14px;padding:10px 14px;font-weight:700}
.wwarn small{display:block;font-weight:400;opacity:.8}
.whero{position:relative;border-radius:22px;overflow:hidden;min-height:300px;box-sizing:border-box;color:#fff;padding:18px 20px 150px;background:linear-gradient(#3a1a7a 0%,#b02a9a 38%,#ff5f8f 64%,#ffb25e 100%);box-shadow:0 0 0 1.5px #ff4fa3,0 10px 40px rgba(255,79,163,.28)}
.whero.cloud{background:linear-gradient(#34205f,#7a4a8f 55%,#e08aa6)}
.whero.rain{background:linear-gradient(#1d1640,#4a2f73 58%,#9a5f9c)}
.whero.night{background:linear-gradient(#0a0624,#2a1160 68%,#6a2385)}
.wscene{position:absolute;inset:0;width:100%;height:100%;display:block}
.wnow{position:relative;display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;text-shadow:0 0 18px rgba(255,79,163,.75),0 1px 3px rgba(20,5,45,.6)}
.wnow .big{font:800 68px/0.9 Outfit,"Segoe UI",sans-serif;letter-spacing:-.03em}
.wnow .sky{font:700 24px/1.1 Outfit,"Segoe UI",sans-serif}
.wnow .meta{font-size:14px;width:100%;margin-top:6px;font-weight:600}
.whead{font:400 36px/1.15 Yellowtail,"Segoe Script",cursive;margin-top:4px;color:#fff;text-shadow:0 0 10px rgba(255,79,163,.45)}
.wsyn{color:var(--w-soft);font-size:15px;line-height:1.5;margin:0;max-width:68ch}
.wcards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}
.wcard{background:var(--w-card);border:1px solid var(--w-line);border-radius:18px;padding:14px 16px}
.wcard h3{margin:0 0 4px;font:700 19px/1.2 Outfit,"Segoe UI",sans-serif}
.wcard .hl{font-weight:700;margin-bottom:6px;color:var(--w-deep)}
.wcard p{margin:0;font-size:14px;line-height:1.45}
.wcard.day{background:linear-gradient(135deg,#ffb25e,#ff5f8f);border-color:transparent;color:#2a0b3d}
.wcard.day .hl{color:#2a0b3d}
.wcard.eve{background:linear-gradient(135deg,#2b1570,#0f6f8f);border-color:transparent;color:var(--w-night-ink)}
.wcard.eve .hl{color:#8ff7ea}
.wcard.sea{background:linear-gradient(160deg,#16356b,#0e5f7a);border-color:transparent}
.wstrip{display:flex;gap:8px;overflow-x:auto;padding:4px 0 8px;-webkit-overflow-scrolling:touch}
.whr{flex:none;width:60px;text-align:center;background:var(--w-card);border:1px solid var(--w-line);border-radius:16px;padding:8px 2px;font-size:12px}
.whr .t{font:700 18px/1.3 Outfit,"Segoe UI",sans-serif}
.whr .r{color:var(--w-sea);font-weight:700}
.whr .w{color:var(--w-soft)}
.whr.now{background:var(--w-sand);border-color:var(--w-pink)}
.wweek{display:flex;flex-direction:column;background:var(--w-card);border:1px solid var(--w-line);border-radius:18px;padding:4px 16px}
.wday{display:grid;grid-template-columns:96px 1fr 70px;gap:10px;align-items:baseline;padding:11px 0;border-bottom:1px solid var(--w-line);font-size:14px}
.wday:last-child{border-bottom:0}
.wday .d{font:700 16px/1.2 Outfit,"Segoe UI",sans-serif}
.wday .hl{text-align:right;white-space:nowrap;font-weight:700;color:var(--w-deep)}
.wday .tx{color:var(--w-soft)}
.wnext{margin:-6px 0 0;font-size:16px;font-weight:600;color:#8ff7ea}
.wacts{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.wact{background:var(--w-card);border:1.5px solid var(--w-line);border-radius:16px;padding:10px 8px;text-align:center;display:flex;flex-direction:column;gap:2px}
.wact b{font-size:14px}
.wact .v{font:800 17px/1.2 Outfit,"Segoe UI",sans-serif}
.wact .y{font-size:11px;color:var(--w-soft);line-height:1.25}
.wact.go{border-color:#2af0d9}.wact.go .v{color:#2af0d9}
.wact.maybe{border-color:#fff27a}.wact.maybe .v{color:#fff27a}
.wact.skip{border-color:#ff4fa3}.wact.skip .v{color:#ff7ab8}
.wdials{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.wdial{background:var(--w-card);border:1px solid var(--w-line);border-radius:18px;padding:12px 10px;text-align:center}
.wdial h3{margin:0 0 4px;font:700 14px/1.2 Outfit,"Segoe UI",sans-serif;color:var(--w-soft)}
.wdial svg{display:block;width:100%;max-width:130px;height:auto;margin:0 auto;font-family:Outfit,"Segoe UI",sans-serif}
.wdial p{margin:6px 0 0;font-size:12.5px;line-height:1.3}
.wseac{grid-column:1/-1}
.wsea{display:grid;grid-template-columns:120px 1fr 78px;gap:10px;align-items:center;font-size:14px;margin:6px 0}
.wsea .trk{height:12px;border-radius:999px;background:rgba(255,255,255,.14);overflow:hidden}
.wsea .trk i{display:block;height:100%;border-radius:999px;background:linear-gradient(90deg,#2af0d9,#ff4fa3)}
.wsea b{text-align:right}
.wtank .big{font:800 40px/1 Outfit,"Segoe UI",sans-serif;color:#2af0d9;margin-bottom:6px}
.wtank p{margin:0 0 10px}
.wtank .trk{height:12px;border-radius:999px;background:rgba(255,255,255,.14);overflow:hidden;margin:0 0 14px}
.wtank .trk i{display:block;height:100%;border-radius:999px;background:linear-gradient(90deg,#2af0d9,#ff4fa3)}
.wroof{display:block;font-weight:700;margin:0 0 8px}
.wroof input{width:92px;font:inherit;font-weight:800;padding:6px 8px;margin:0 4px;border-radius:10px;border:1.5px solid #2af0d9;background:transparent;color:inherit;text-align:right}
.wtrop{display:block;border-radius:18px;overflow:hidden;border:1.5px solid var(--w-line);background:#fff}
.wtrop img{display:block;width:100%;height:auto}
@media (max-width:620px){.wacts{grid-template-columns:repeat(3,1fr)}.wdials{grid-template-columns:repeat(2,1fr)}.wsea{grid-template-columns:104px 1fr 70px}}
.wtg{background:var(--w-card);border:1.5px solid #2af0d9;border-radius:18px;padding:10px 12px;box-shadow:0 8px 34px rgba(42,240,217,.14)}
.wtgs{overflow-x:auto;-webkit-overflow-scrolling:touch}
.wtgs svg{display:block;width:100%;min-width:640px;height:auto;font-family:Outfit,"Segoe UI",sans-serif}
.wtides{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.wtide{background:var(--w-water);border-radius:16px;padding:10px 12px;font-size:13px;line-height:1.6}
.wtide b{display:block;margin-bottom:2px;font:700 16px/1.2 Outfit,"Segoe UI",sans-serif}
.wtide .hi{font-weight:700}
.wlinks a{display:inline-block;margin:0 12px 6px 0;color:var(--w-deep);font-weight:700;text-decoration:none}
h2.w{font:700 21px/1.2 Outfit,"Segoe UI",sans-serif;margin:12px 0 0;color:#fff}
.wsrc{font-size:12px;color:var(--w-soft);margin:0}
.wmap{background:var(--w-card);border:1.5px solid #2af0d9;box-shadow:0 8px 34px rgba(42,240,217,.18);border-radius:22px;padding:12px;display:flex;flex-direction:column;gap:10px}
.wmtog{display:inline-flex;align-self:flex-start;background:var(--w-water);border-radius:999px;padding:4px;gap:4px}
.wmtog button,.wrseg button{font-family:inherit;font-weight:700;font-size:14px;padding:7px 18px;border-radius:999px;border:0;background:none;color:var(--w-ink);cursor:pointer}
.wmtog button[aria-pressed="true"],.wrseg button[aria-pressed="true"]{background:var(--w-deep);color:var(--w-bg)}
.wrseg{display:flex;flex-wrap:wrap;gap:4px}
.wrseg button{font-size:13px;padding:5px 12px;background:var(--w-water)}
.wradar{position:relative;border-radius:16px;overflow:hidden;background:#0b1820;min-height:120px}
.wradar img{display:block;width:100%;height:auto}
.wrview{position:absolute;left:10px;top:10px;background:rgba(8,30,45,.78);color:#fff;font-weight:700;font-size:13px;padding:5px 12px;border-radius:999px}
.wrzoom{position:absolute;right:10px;top:10px;display:flex;flex-direction:column;border-radius:12px;overflow:hidden;box-shadow:0 2px 10px rgba(0,0,0,.35)}
.wrzoom button{width:42px;height:42px;border:0;background:#fff;color:#12344a;font-family:inherit;font-weight:700;font-size:26px;line-height:1;cursor:pointer}
.wrzoom button+button{border-top:1px solid #d5dde2}
.wrzoom button[disabled]{color:#a9b7c0;cursor:default}
.wrbar{display:flex;align-items:center;gap:10px;font-size:13px}
.wrbar button{font-family:inherit;font-weight:700;font-size:13px;padding:5px 14px;border-radius:999px;border:1px solid var(--w-line);background:none;color:inherit;cursor:pointer}
.wrbar .t{font-weight:700}
.wrbar .n{color:var(--w-soft)}
.wwf{display:block;width:100%;height:460px;border:0;border-radius:16px}
#weather button:focus-visible,#weather a:focus-visible{outline:3px solid var(--w-pink);outline-offset:2px}
@media (max-width:520px){.wnow .big{font-size:56px}.whead{font-size:29px}.wwf{height:380px}}
#today{flex:1 1 auto;min-height:0;overflow:auto;-webkit-overflow-scrolling:touch;background:linear-gradient(#170f3a,#2a1058 55%,#3d1260);color:#fdf3ff}
.twrap{max-width:860px;margin:0 auto;padding:14px 16px 60px;display:flex;flex-direction:column;gap:14px}
.thq{display:block;width:100%;text-align:left;background:#241552;border:1.5px solid #4b2d8a;border-radius:999px;padding:13px 18px;color:#cdbbea;font:400 15px/1.2 inherit;font-family:inherit;cursor:pointer}
.tbrief{font-size:17px;line-height:1.6;margin:0}
.tbw{white-space:nowrap}
.tbrief button{background:transparent;border:0;border-bottom:2px solid #2af0d9;color:#fdf3ff;font:inherit;font-weight:700;padding:0;margin:0;cursor:pointer;border-radius:0;white-space:normal;text-align:left}
.ttiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.ttiles button{background:#241552;border:1px solid #4b2d8a;border-radius:16px;padding:14px 4px 12px;color:#fdf3ff;font-family:inherit;font-weight:700;font-size:13px;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:6px;min-height:76px}
.ttiles button span{font-size:24px;line-height:1}
.tnear{background:#241552;border:1px solid #4b2d8a;border-radius:20px;padding:14px 16px;display:flex;flex-direction:column;gap:8px}
.tnear h3{margin:0;font:700 14px/1.2 Outfit,"Segoe UI",sans-serif;color:#2af0d9}
.tnear>button{align-self:flex-start;background:#2af0d9;color:#170f3a;border:0;border-radius:999px;padding:10px 18px;font-family:inherit;font-weight:700;font-size:14px;cursor:pointer}
.tnear li button{display:block;width:100%;text-align:left;background:transparent;border:0;border-bottom:1px solid #3a2470;color:#fdf3ff;font-family:inherit;font-size:15px;padding:10px 0;cursor:pointer}
.tnear li button small{display:block;color:#cdbbea;font-size:13px}
.tnear ul{list-style:none;margin:0;padding:0}
.tnrow{display:flex;gap:8px;flex-wrap:wrap}
.tnrow button{background:#2af0d9;color:#170f3a;border:0;border-radius:999px;padding:10px 18px;font-family:inherit;font-weight:700;font-size:14px;cursor:pointer}
#xnearbox{margin:0 0 14px}
#thome{display:flex;flex-direction:column;gap:14px}
.tmore>summary{cursor:pointer;font-weight:700;color:#2af0d9;padding:10px 2px;font-size:15px}
.tgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px}
.tcard{background:#241552;border:1px solid #4b2d8a;border-radius:20px;padding:16px 18px;display:flex;flex-direction:column;gap:8px}
#tlive{border-radius:24px;overflow:hidden;background:#241552;border:1px solid #4b2d8a}
button{-webkit-tap-highlight-color:transparent}
.ttiles button,.xkinds button,.xcard,.tsb,.tqo,.lvrow button,.tcard button{transition:transform .12s ease-out}
.ttiles button:active,.xkinds button:active,.xcard:active,.tsb:active,.tqo:active,.tcard button:active{transform:scale(.97)}
#xdlg[open]{animation:hubsheet .26s cubic-bezier(.165,.84,.44,1)}
#xdlg[open]::backdrop{animation:hubfade .26s ease-out}
section:not([hidden])>.twrap,section:not([hidden])>#xp{animation:hubfade .16s ease-out}
@keyframes hubsheet{from{transform:translateY(26px) scale(.98);opacity:0}}
@keyframes hubfade{from{opacity:0}}
.ttiles button svg{width:26px;height:26px;fill:none;stroke:#2af0d9;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.tph{margin:0 0 4px}.tph img{display:block;width:100%;height:170px;object-fit:cover;border-radius:14px}
.tph figcaption{font-size:11.5px;color:#cdbbea;margin-top:4px}
.xkinds button.xisle{grid-column:1/-1;padding:10px 10px 12px;align-items:stretch;background:#170f3a;min-height:0}
.xisle svg{display:block;width:100%;height:auto}
.xisle span{text-align:center}
.xisle circle.tw{animation:xtwinkle 3.2s ease-in-out infinite}
.xisle circle.tw:nth-of-type(3n){animation-delay:1.1s}.xisle circle.tw:nth-of-type(5n){animation-delay:2.2s}
@keyframes xtwinkle{50%{opacity:.25}}
@media (prefers-reduced-motion:reduce){.ttiles button,.xkinds button,.xcard,.tsb,.tqo,.lvrow button,.tcard button{transition:none}#xdlg[open],#xdlg[open]::backdrop,section:not([hidden])>.twrap,section:not([hidden])>#xp,.xisle circle.tw{animation:none}}
.lvscene{position:relative;height:340px;overflow:hidden;background:#bfe6f7;transition:background-color 1.2s ease}
.lvscene.dusk{background:#ffc9a3}.lvscene.night{background:#1b1450}.lvscene.grey{background:#c5d3dc}
.lvscene svg{display:block;width:100%;height:100%}
.lvhead{position:absolute;left:18px;right:18px;top:16px;text-align:right;color:#170f3a}
.lvscene.night .lvhead{color:#fff}
.lvhead b{display:block;font:800 30px/1.06 Outfit,"Segoe UI",sans-serif;letter-spacing:-.02em}
.lvhead span{display:block;margin-top:6px;font-size:15px;font-weight:600}
.lvsea{transition:transform 1.5s cubic-bezier(.645,.045,.355,1)}
.lvw1{animation:lvroll 5s linear infinite}.lvw2{animation:lvroll 8s linear infinite reverse}
.lvferry{animation:lvcross 50s linear infinite}.lvferry g{animation:lvbob 3s ease-in-out infinite}
.lvhalo{transform-origin:center;transform-box:fill-box;animation:lvglow 4s ease-in-out infinite}
@keyframes lvroll{to{transform:translateX(-60px)}}
@keyframes lvcross{from{transform:translateX(-90px)}to{transform:translateX(430px)}}
@keyframes lvbob{50%{transform:translateY(2.5px)}}
@keyframes lvglow{50%{transform:scale(1.5);opacity:.12}}
.lvrow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:#4b2d8a}
.lvrow button{background:#241552;border:0;color:#fdf3ff;font-family:inherit;padding:12px 8px;min-height:60px;cursor:pointer;display:flex;flex-direction:column;gap:2px;align-items:center;text-align:center}
.lvrow button:active{background:#2e1c66}
.lvrow button b{font-size:15px;line-height:1.2}.lvrow button span{font-size:12.5px;color:#cdbbea;line-height:1.25}
@media (prefers-reduced-motion:reduce){.lvw1,.lvw2,.lvferry,.lvferry g,.lvhalo{animation:none}.lvsea,.lvscene{transition:none}.lvferry{transform:translateX(150px)}}
.tcard h3{margin:0;font:700 14px/1.2 Outfit,"Segoe UI",sans-serif;color:#2af0d9}
.tcard p{margin:0;font-size:15px;line-height:1.45}
.tcard .tmuted{color:#cdbbea;font-size:13px}
.tcard .tbig{font:800 44px/1 Outfit,"Segoe UI",sans-serif}
.tcard .tbig span{font:600 16px/1.2 Outfit,"Segoe UI",sans-serif;color:#cdbbea}
.tcard button{align-self:flex-start;margin-top:4px;border:0;border-radius:999px;padding:8px 16px;font-family:inherit;font-weight:700;font-size:13px;cursor:pointer;background:#2af0d9;color:#170f3a}
.tcard button+button{background:transparent;border:1.5px solid #4b2d8a;color:#fdf3ff}
.tcard .tqz{display:flex;flex-direction:column;gap:6px}
.tcard button.tqo{align-self:stretch;text-align:left;margin:0;background:transparent;border:1.5px solid #4b2d8a;color:#fdf3ff;border-radius:12px;padding:10px 12px;font-size:14px;font-weight:600}
.tcard button.tqo.ok{background:#1f6f5c;border-color:#2af0d9}
.tcard button.tqo.no{border-color:#ff7a59;opacity:.75}
.tcard button.tqo:disabled{cursor:default}
.tcard button.tqm{background:transparent;border:0;color:#cdbbea;text-decoration:underline;padding:0;font-weight:600;font-size:13px}
#stdlg{border:0;padding:0;margin:0;width:100vw;max-width:100vw;height:100vh;height:100dvh;max-height:none;background:#170f3a;color:#fdf3ff;font-family:inherit}
#stdlg::backdrop{background:#170f3a}
.stwrap{display:flex;flex-direction:column;height:100%;box-sizing:border-box;padding:12px 12px 10px;gap:8px;position:relative;max-width:900px;margin:0 auto}
#stdlg .hubx{position:absolute;top:12px;right:12px;float:none;margin:0}
.sthead{font-size:13px;color:#cdbbea;padding-right:92px;min-height:38px;display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.sthead b{color:#fdf3ff}
.stask{font-size:15px;line-height:1.25;color:#cdbbea}
.stask b{display:block;color:#2af0d9;font-size:24px;font-weight:800}
.stmap{flex:1 1 auto;min-height:220px;position:relative;border:1px solid #4b2d8a;border-radius:16px;overflow:hidden;background:#150d38}
.stmap canvas{position:absolute;left:0;top:0;touch-action:manipulation;cursor:crosshair}
.stfoot{min-height:96px;display:flex;flex-direction:column;gap:8px}
.stfoot p{margin:0}
.stsay{font-size:15px;line-height:1.4}
.stsrc{font-size:11px;color:#a596c9}
.strow{display:flex;gap:8px;flex-wrap:wrap}
.stgo{border:0;border-radius:999px;padding:12px 20px;font-family:inherit;font-weight:700;font-size:15px;cursor:pointer;background:#2af0d9;color:#170f3a}
.stgo.alt{background:transparent;border:1.5px solid #2af0d9;color:#2af0d9}
.stlist{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.stlist button{text-align:left;border:1.5px solid #4b2d8a;background:transparent;color:#fdf3ff;border-radius:12px;padding:8px 10px;font-family:inherit;font-weight:600;font-size:13px;cursor:pointer;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.stlist button i{font-style:normal;color:#cdbbea;float:right;margin-left:6px}
@media(max-width:420px){.stlist{grid-template-columns:1fr}}
#tldlg{border:1.5px solid #4b2d8a;border-radius:20px;background:#1d1146;color:#fdf3ff;padding:16px;width:min(560px,94vw);max-height:88vh;overflow:auto;box-sizing:border-box}
#tldlg::backdrop{background:rgba(10,6,30,.72)}
#tldlg h2{margin:0 0 4px;font-size:20px}
#tldlg .tmuted{color:#cdbbea;font-size:13px;margin:0 0 10px}
#tldlg button{border:1.5px solid #4b2d8a;background:transparent;color:#fdf3ff;border-radius:999px;padding:6px 12px;font-family:inherit;font-weight:700;font-size:13px;cursor:pointer}
#tldlg button[aria-pressed=true]{background:#2af0d9;color:#170f3a;border-color:#2af0d9}

#tldlg .tlc{display:flex;flex-wrap:wrap;gap:6px}
.tll{list-style:none;margin:12px 0 0;padding:0}
.tll li{border-top:1px solid #3a2470;padding:10px 0}
.tll b{color:#2af0d9;margin-right:8px}
.tll span{color:#cdbbea;font-size:13px}
.tll p{margin:4px 0 6px;font-size:14.5px;line-height:1.4}
.tlist{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.tlist li{display:flex;flex-direction:column;font-size:15px}
.tlist li span{font-size:13px;color:#cdbbea}
.tsb{background:#2af0d9;color:#12062b;border:0;border-radius:999px;padding:10px 16px;font:700 15px inherit;font-family:inherit;margin:6px 8px 0 0;cursor:pointer}
.tsb.alt{background:transparent;color:#2af0d9;border:1px solid #2af0d9}
.tcard .toh{font-weight:800;font-size:19px;line-height:1.25;color:#fff}
#totmore{display:flex;flex-direction:column;gap:8px;padding-top:10px;border-top:1px solid rgba(255,255,255,.18)}
#totmore[hidden]{display:none}
.tacts{display:flex;flex-wrap:wrap;gap:6px}
.tacts span{font-size:12px;font-weight:700;padding:4px 10px;border-radius:999px;border:1.5px solid #4b2d8a}
.tacts .go{border-color:#2af0d9;color:#2af0d9}.tacts .maybe{border-color:#fff27a;color:#fff27a}.tacts .skip{border-color:#ff4fa3;color:#ff7ab8}
.wboat{padding:8px 0;border-top:1px solid rgba(255,255,255,.14)}
.wboat:first-of-type{border-top:0}
.wboat .hd{display:flex;align-items:baseline;gap:10px}
.wboat .v{font:800 15px/1 Outfit,"Segoe UI",sans-serif}
.wboat.go .v{color:#2af0d9}.wboat.maybe .v{color:#fff27a}.wboat.skip .v{color:#ff7ab8}
.wboat p{margin:3px 0 0;font-size:14px}
.wboat .lee{font-weight:800;color:#2af0d9}
.xbadges{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;-webkit-overflow-scrolling:touch}
.xbadge{position:relative;flex:none;min-width:118px;border:1.5px solid var(--w-line);border-radius:14px;padding:8px 12px 12px;background:var(--w-card);overflow:hidden;display:flex;flex-direction:column;gap:2px;opacity:.75}
.xbadge b{font-size:13px}.xbadge span{font-size:12px;color:var(--w-soft)}
.xbadge i{position:absolute;left:0;bottom:0;height:4px;background:linear-gradient(90deg,#2af0d9,#ff4fa3)}
.xbadge.on{opacity:1;border-color:#fff27a;box-shadow:0 0 14px rgba(255,242,122,.35)}.xbadge.on span{color:#fff27a;font-weight:800}
.xwrap{max-width:860px;margin:0 auto;padding:14px 16px 60px;display:flex;flex-direction:column;gap:14px}
.xtitle{font:800 28px/1.15 Outfit,"Segoe UI",sans-serif;margin:2px 0 0;color:#fff}
.xlead{margin:-6px 0 0;color:var(--w-soft);font-size:15px}
.xchips{display:flex;gap:8px;flex-wrap:wrap}
#wxch{margin:0 0 4px}
.wxg{display:flex;flex-direction:column;gap:inherit}
.wxg[hidden]{display:none}
#occh{margin:4px 0 14px}
.ctt{width:100%;border-collapse:collapse;margin-top:6px}
.ctt td{padding:11px 0;border-bottom:1px solid var(--w-line);vertical-align:top;font-size:15px}
.ctt td:first-child{width:92px;font-weight:800;white-space:nowrap;color:#2af0d9}
.ctt td span{display:block;font-size:13px;opacity:.75}
.ctt tr.past{opacity:.4}
.xchips button{display:inline-flex;align-items:center;gap:7px;border:1.5px solid var(--w-line);background:var(--w-card);color:var(--w-ink);border-radius:999px;padding:8px 14px;font-family:inherit;font-weight:700;font-size:13px;cursor:pointer}
.xchips button i{width:11px;height:11px;border-radius:50%;display:inline-block}
.xchips button[aria-pressed=true]{background:#fff;color:#170f3a;border-color:#fff}
.xpane{display:flex;flex-direction:column;gap:14px}
#xmode{display:none}
.gturtle .acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.gturtle .acts a,.gturtle .acts button{border:0;font-family:inherit;cursor:pointer;border-radius:999px;padding:8px 14px;font-weight:700;font-size:13px;background:#2af0d9;color:#170f3a;text-decoration:none}
.gcards{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px}
.gcard{border:1px solid var(--w-line);border-radius:18px;padding:0 0 12px;overflow:hidden;text-align:left;background:var(--w-card);color:var(--w-ink);cursor:pointer;font:inherit;display:flex;flex-direction:column;gap:4px}
.gcard:hover{border-color:#2af0d9}
.gcard img,.gcard .noimg{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;background:#16356b}
.gcard .noimg{display:flex;align-items:center;justify-content:center;font-size:12px;color:var(--w-soft)}
.gcard span{padding:0 12px}
.gcard .n{font:800 15px/1.2 Outfit,"Segoe UI",sans-serif;margin-top:6px}
.gcard .sci{font-size:12px;font-style:italic;color:var(--w-soft)}
.gcard .em{align-self:flex-start;margin-left:12px;padding:2px 9px;border-radius:999px;font-size:11px;font-weight:800;background:#2af0d9;color:#170f3a}
.gcard .em.endemic{background:#ff4fa3;color:#fff}
.gcard .em.introduced{background:transparent;border:1px solid var(--w-line);color:var(--w-soft)}
.gcard .c{font-size:12px;color:var(--w-soft)}
.xprog{display:flex;align-items:center;gap:10px;flex-wrap:wrap;font-size:13px;font-weight:600;color:var(--w-soft)}
.xprog .bar{flex:0 0 120px;height:10px;border-radius:999px;background:rgba(255,255,255,.14);overflow:hidden}
.xprog .bar i{display:block;height:100%;border-radius:999px;background:linear-gradient(90deg,#2af0d9,#ff4fa3)}
.xprog button{border:0;border-radius:999px;padding:8px 14px;font-family:inherit;font-weight:700;font-size:13px;cursor:pointer;background:#ff4fa3;color:#fff}
.xsheet .acts #xseen{background:#ff4fa3;color:#fff;border:0}
.xsheet .acts #xseen.on{background:#fff;color:#170f3a}
.xphoto img{display:block;width:100%;max-height:420px;object-fit:cover;border-radius:16px;border:1.5px solid #ff4fa3}
.xphoto video{display:block;width:auto;max-width:100%;max-height:70vh;margin:0 auto;border-radius:16px;border:1.5px solid #ff4fa3;background:#0b1820}
.xname{font-weight:700;font-size:14px}
.xname input{font:inherit;padding:8px 10px;margin-left:6px;border-radius:10px;border:1.5px solid #2af0d9;background:transparent;color:inherit;width:60%}
.xkinds{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.xkinds button{background:#241552;border:1px solid #4b2d8a;border-radius:16px;padding:14px;color:#fdf3ff;font-family:inherit;text-align:left;cursor:pointer;display:flex;flex-direction:column;gap:4px;min-height:84px}
.xkinds button i{width:12px;height:12px;border-radius:50%;display:block}
.xkinds button b{font-size:15px;line-height:1.2}
.xkinds button span{font-size:13px;color:#cdbbea}
.xkinds button.xgrp{grid-column:1/-1;min-height:72px}
.xkinds button.xgrp b{font-size:17px}
.xkinds button.xback{grid-column:1/-1;min-height:0;flex-direction:row;align-items:center;justify-content:space-between;background:transparent;border-style:dashed}
.xmapbox{position:relative;border-radius:22px;overflow:hidden;border:1.5px solid #2af0d9;box-shadow:0 8px 34px rgba(42,240,217,.18);background:#0b1820}
#xmap{height:min(62vh,520px);min-height:340px;width:100%}
.xmaphint{position:absolute;left:12px;bottom:12px;z-index:500;background:rgba(8,30,45,.82);color:#fff;font-size:12px;font-weight:700;padding:6px 12px;border-radius:999px;pointer-events:none}
.leaflet-container{font-family:inherit;background:#0b1820}
#xmap.xdark .leaflet-tile-pane{filter:invert(1) hue-rotate(180deg) brightness(.9) contrast(.9) saturate(.7)}
.xbase{position:absolute;right:12px;top:12px;z-index:500;display:inline-flex;background:rgba(8,30,45,.85);border-radius:999px;padding:4px;gap:4px}
.xbase button{border:0;background:none;color:#fff;font-family:inherit;font-weight:700;font-size:13px;padding:6px 13px;border-radius:999px;cursor:pointer}
.xbase button[aria-pressed=true]{background:#2af0d9;color:#170f3a}
.xtip{background:#170f3a;color:#fff;border:1.5px solid #ff4fa3;border-radius:10px;font-weight:700;font-size:12px;padding:4px 9px;box-shadow:none}
.xtip:before{display:none}
#xfind,#bq,#bto{font:inherit;padding:11px 14px;border:1.5px solid var(--w-line);border-radius:14px;background:var(--w-card);color:var(--w-ink);width:100%;box-sizing:border-box}
#xfind::placeholder{color:var(--w-soft)}
.xcards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}
.xcard{border:1px solid var(--w-line);border-radius:18px;padding:13px 14px;text-align:left;background:var(--w-card);color:var(--w-ink);cursor:pointer;font:inherit;display:flex;flex-direction:column;gap:5px}
.xcard:hover{border-color:#2af0d9}
.xcard .k{display:flex;align-items:center;gap:7px;font-size:12px;font-weight:700;color:var(--w-soft)}
.xcard .k i{width:10px;height:10px;border-radius:50%;flex:none}
.xcard .n{font:800 17px/1.2 Outfit,"Segoe UI",sans-serif}
.xcard .a{font-size:13px;color:var(--w-soft);line-height:1.4}
.xcard .go{font-size:12px;font-weight:700}
.xcard.ok .go{color:#2af0d9}.xcard.look .go{color:#fff27a}.xcard.no .go{color:#ff7ab8}
#xdlg{border:0;border-radius:22px;padding:0;max-width:min(600px,calc(100vw - 24px));width:100%;max-height:calc(100dvh - 40px);background:#1d1248;color:#fdf3ff;box-shadow:0 0 0 1.5px #ff4fa3,0 20px 60px rgba(0,0,0,.6)}
#xdlg::backdrop{background:rgba(10,5,35,.7)}
/* the one Close button for every card that opens over the page */
.hubx,#xdlg .hubx,#tldlg .hubx,#ssdlg .hubx,#bugf .hubx,#hs .hubx{position:sticky;top:10px;float:right;z-index:5;margin:0 0 8px 12px;background:#170f3a;color:#fff;border:1.5px solid #fff;border-radius:999px;padding:9px 16px;font:700 14px/1 Outfit,"Segoe UI",sans-serif;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.5)}
#xdlg .hubx{margin:10px 10px -52px 0}
#tldlg .hubx,#ssdlg .hubx{top:-6px;margin:-6px -6px 8px 12px}
#bugf .hubx{position:absolute;top:12px;right:12px;float:none;margin:0}
#bugf h2,#bugf h2+p{padding-right:96px}
.xdeep .xdtop{position:sticky;top:10px;z-index:4;align-self:flex-start;background:#2af0d9;color:#170f3a;border:0;border-radius:999px;padding:9px 16px;font:700 14px/1 Outfit,"Segoe UI",sans-serif;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.5)}
#xdlg{--w-bg:#170f3a;--w-ink:#fdf3ff;--w-soft:#cdbbea;--w-card:#241552;--w-line:#4b2d8a}
.xweb{margin:0}
.xweb img{display:block;width:100%;max-height:300px;object-fit:cover;border-radius:14px;background:#0b1820}
.xweb figcaption{font-size:11.5px;color:#cdbbea;margin-top:4px}
.xweb figcaption a{color:#cdbbea}
.xpics{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;padding-bottom:4px}
.xpics .xweb{flex:0 0 auto;width:min-content;scroll-snap-align:start}
.xpics .xweb img{width:auto;height:280px;max-height:none;min-width:150px;max-width:82vw}
.xpicn{font-size:11.5px;color:#cdbbea;margin:2px 0 0}
.smap{height:min(44vh,360px);min-height:260px;width:100%}
.smap.xdark .leaflet-tile-pane{filter:invert(1) hue-rotate(180deg) brightness(.9) contrast(.9) saturate(.7)}
.skeyrow{display:flex;flex-wrap:wrap;gap:12px;font-size:12.5px;color:var(--w-soft);margin-top:8px}
.skeyrow i{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:5px;border:1.5px solid #170f3a;vertical-align:-1px}
.xsheet{display:flex;flex-direction:column}
.xsheet .top{padding:20px 22px 16px;background:linear-gradient(135deg,#3a1a7a,#b02a9a 70%,#ff5f8f)}
.xsheet .top .k{font-size:12px;font-weight:700;opacity:.9}
.xsheet h2{font:800 26px/1.15 Outfit,"Segoe UI",sans-serif;margin:4px 0 4px}
.xsheet .top .era{font-size:14px;font-weight:600}
.xsheet .body{padding:16px 22px 20px;display:flex;flex-direction:column;gap:14px}
.xsheet p{margin:0;font-size:15px;line-height:1.5}
.xsheet h3{margin:0 0 3px;font:700 13px/1.2 Outfit,"Segoe UI",sans-serif;color:#2af0d9}
.xsheet ul{margin:0;padding-left:18px;font-size:15px;line-height:1.5}
.xsheet .facts{display:grid;gap:12px}
.xsheet #xdive{background:linear-gradient(135deg,#ffb25e,#ff4fa3);color:#2a0b3d;border:0}
.xdeep{border-top:1.5px solid #4b2d8a;padding-top:14px;display:flex;flex-direction:column;gap:18px}
.xdeep section{display:flex;flex-direction:column;gap:10px}
.xdeep h3{font:800 21px/1.2 Outfit,"Segoe UI",sans-serif;color:#fff;margin:0}
.xdeep h4{font:700 17px/1.25 Outfit,"Segoe UI",sans-serif;color:#2af0d9;margin:8px 0 0}
.xdeep h5{font:700 15px/1.25 Outfit,"Segoe UI",sans-serif;color:#ffb25e;margin:4px 0 0}
.xdeep p{font-size:15px;line-height:1.6}
.xsheet .acts{display:flex;gap:10px;flex-wrap:wrap}
.xfindrow{display:flex;gap:8px;align-items:stretch}
#xroutes h3{margin:0 0 8px;font:700 17px/1.2 Outfit,"Segoe UI",sans-serif;color:#fff}
.xrrow{display:flex;gap:10px;overflow-x:auto;padding-bottom:6px;scrollbar-width:none}
.xrrow::-webkit-scrollbar{display:none}
.xroute{flex:0 0 220px;text-align:left;border:1px solid var(--w-line);border-radius:18px;padding:12px 14px;background:linear-gradient(135deg,#2b1570,#0f6f8f);color:#fdf3ff;cursor:pointer;font:inherit;display:flex;flex-direction:column;gap:4px}
.xroute b{font:800 16px/1.2 Outfit,"Segoe UI",sans-serif}
.xroute span{font-size:12px;color:#d9f7f3}
.xroute .p{font-weight:700;color:#fff}
.xstops{list-style:none;margin:0;padding:0;counter-reset:st}
.xstops li{counter-increment:st;display:flex;gap:12px;align-items:flex-start;padding:10px 0;border-bottom:1px solid #4b2d8a;cursor:pointer}
.xstops li:last-child{border-bottom:0}
.xstops li::before{content:counter(st);flex:none;width:28px;height:28px;border-radius:50%;background:#2af0d9;color:#170f3a;font-weight:800;display:grid;place-items:center;font-size:14px}
.xstops li.done::before{content:"✓";background:#ff4fa3;color:#fff}
.xstops li b{display:block;font-size:15px}
.xstops li span{display:block;font-size:12px;color:#cdbbea}
.broute{background:var(--w-card);border:1px solid var(--w-line);border-radius:18px;padding:14px 16px}
.broute h3{margin:0 0 2px;font:700 18px/1.25 Outfit,"Segoe UI",sans-serif;display:flex;gap:10px;align-items:center}
.bnum{flex:0 0 auto;min-width:34px;height:34px;border-radius:10px;display:inline-flex;align-items:center;justify-content:center;font-weight:800;font-size:17px;color:#0b1b3a;padding:0 6px}
.bdir{padding:10px 0 4px;border-top:1px solid var(--w-line);margin-top:10px}
.bdir p{margin:0;font-size:14px}
.bdir p.bfrom{color:var(--w-soft);font-size:12.5px}
.bnext{font-size:15px;margin-top:4px !important}
.bnext b{color:#2af0d9}
.btimes{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 4px}
.btimes span{font-size:13px;font-variant-numeric:tabular-nums;border:1px solid var(--w-line);border-radius:8px;padding:3px 7px}
.btimes span.gone{opacity:.4}
#transit details summary{cursor:pointer;font-weight:700;color:#2af0d9;padding:8px 0;min-height:40px}
.bstop{padding:10px 0 6px;border-top:1px solid var(--w-line);margin-top:10px}
.bstop p{margin:0 0 4px;font-size:15px}
.bstop p span{color:var(--w-soft);font-size:12.5px;font-weight:400}
.bcall{display:flex;align-items:center;gap:8px;padding:3px 0;font-size:14px}
.bcall i{font-style:normal;font-variant-numeric:tabular-nums;font-weight:700;min-width:62px}
.bnum.sm{min-width:26px;height:22px;border-radius:6px;font-size:12px}
#bq,#bto{flex:1 1 auto;min-width:0}
.jplan{display:flex;flex-direction:column;gap:8px}
.jfield{display:flex;gap:8px;align-items:center}
.jfield label{flex:0 0 42px;font-weight:700;font-size:13px;color:var(--w-soft)}
.jfield button{flex:0 0 auto;border:1.5px solid var(--w-line);background:transparent;color:var(--w-ink);border-radius:999px;font:inherit;font-weight:700;font-size:13px;padding:9px 12px;min-height:42px;cursor:pointer}
.jfield button[aria-pressed=true]{background:#2af0d9;color:#170f3a;border-color:#2af0d9}
.jsug{display:flex;flex-direction:column;margin-left:50px}
.jsug:empty{display:none}
.jsug button{display:flex;flex-direction:column;align-items:flex-start;gap:1px;text-align:left;background:transparent;border:0;border-bottom:1px solid var(--w-line);color:var(--w-ink);font:inherit;padding:9px 4px;min-height:44px;cursor:pointer}
.jsug button span{font-size:12px;color:var(--w-soft)}
.jnote{margin:4px 0 0;font-size:13px;color:var(--w-soft)}
.jsum{margin:6px 0 2px;font-size:14.5px}
.jrow{border:1.5px solid var(--w-line);border-radius:14px;padding:10px 12px;margin-top:8px;cursor:pointer}
.jrow.on{border-color:#2af0d9;box-shadow:0 0 0 1px #2af0d9 inset}
.jtop{display:flex;flex-wrap:wrap;align-items:center;gap:8px;font-variant-numeric:tabular-nums}
.jtop b{font:800 20px/1.1 Outfit,"Segoe UI",sans-serif}
.jtop span{font-size:14px}
.jtop i{font-style:normal;font-size:13px;color:var(--w-soft)}
.jtop em{font-style:normal;margin-left:auto;font-weight:800;font-size:13px;color:#170f3a;background:#2af0d9;border-radius:999px;padding:2px 9px}
.jleg{display:flex;gap:8px;align-items:flex-start;margin-top:8px;font-size:13.5px;line-height:1.4}
.jleg b{font-variant-numeric:tabular-nums}
.jmore{margin-top:10px}
.jmore .jrow{padding:8px 12px;margin-top:6px}
.jmore .jtop b{font-size:16px}
#bmap{height:min(48vh,400px);min-height:280px;width:100%}
#bmap.xdark .leaflet-tile-pane{filter:invert(1) hue-rotate(180deg) brightness(.9) contrast(.9) saturate(.7)}
.jpop{display:flex;gap:8px;margin-top:8px}
.jpop button{border:0;border-radius:999px;background:#170f3a;color:#fff;font:inherit;font-weight:700;font-size:13px;padding:8px 12px;min-height:38px;cursor:pointer}
.ball>summary{cursor:pointer;font-weight:700;font-size:16px;padding:14px 16px;border:1.5px solid var(--w-line);border-radius:14px;min-height:44px;box-sizing:border-box}
.ball[open]>summary{margin-bottom:6px}
#bnear{border:1.5px solid var(--w-line);background:var(--w-card);color:var(--w-ink);border-radius:999px;padding:8px 14px;font-family:inherit;font-weight:700;font-size:13px;cursor:pointer;white-space:nowrap}
#bnear[aria-pressed=true]{background:#fff;color:#170f3a;border-color:#fff}
.ftab{overflow-x:auto;margin:8px 0 2px}
.ftab table{width:100%;border-collapse:collapse;font-size:13px;font-variant-numeric:tabular-nums}
.ftab th{font-size:11px;font-weight:600;color:var(--w-soft);text-align:left;padding:4px 6px 6px 0;vertical-align:bottom;line-height:1.2}
.ftab td{padding:6px 6px 6px 0;border-top:1px solid var(--w-line);white-space:nowrap}
.ftab tr.gone td{opacity:.4}
.bold{background:#4d1c63;border:1px solid #ff4fa3;border-radius:14px;padding:10px 14px;font-size:14px}
.bbeach{display:flex;flex-wrap:wrap;align-items:center;gap:2px 10px;width:100%;min-height:48px;text-align:left;background:none;border:0;border-bottom:1px solid var(--w-line);color:inherit;font:inherit;padding:9px 0;cursor:pointer}
.bbeach b{flex:1 1 60%;font-size:15px}
.bbeach span{order:3;flex:0 0 100%;font-size:12.5px;color:var(--w-soft)}
.bbeach i{font-style:normal;font-size:12px;font-weight:700;border-radius:999px;padding:3px 10px;white-space:nowrap}
.bbeach i.c{background:#2af0d9;color:#0b1b3a}
.bbeach i.m{background:#ffd166;color:#3a2a00}
.bbeach i.r{background:#ff4fa3;color:#fff}
.bbeach:focus-visible{outline:2px solid #2af0d9;outline-offset:2px}
.bmore{margin-top:8px}
.bmore summary{cursor:pointer;font-weight:700;padding:10px 0;min-height:44px}
.sdue{display:flex;flex-wrap:wrap;gap:6px 8px;align-items:center;padding:9px 0;border-bottom:1px solid var(--w-line);font-size:14px}
.sdue:last-of-type{border-bottom:0}
.sdue b{flex:0 0 100%;font-size:13px;color:var(--w-soft)}
.sdue.now b{color:#ff4fa3}
.sdue.past{opacity:.55}
.sdue span{background:#16356b;border-radius:999px;padding:4px 12px;font-weight:700}
.sdue span.cr{background:#ff4fa3;color:#fff}
.sdue span i,.sdue button i{font-style:normal;font-weight:400;opacity:.8;font-size:12px}
.sdue button.sbtn{background:#16356b;color:inherit;border:0;border-radius:999px;padding:6px 12px;font:inherit;font-weight:700;cursor:pointer}
.sdue button.sbtn.cr{background:#ff4fa3;color:#fff}
.sdue button.sbtn[aria-expanded=true]{outline:2px solid #fff}
.sdue .sinfo{flex:0 0 100%;background:rgba(0,0,0,.22);border-radius:14px;padding:10px 12px;font-size:14px;line-height:1.45}
.sdue .sinfo p{margin:0 0 4px}
.sdue .sinfo .wlinks{margin-top:6px}
.sdue .sinfo .wlinks a{color:#2af0d9}
.shours{display:flex;gap:4px;overflow-x:auto;padding:4px 0 6px;scrollbar-width:none}
.shours::-webkit-scrollbar{display:none}
.shr{flex:1 0 44px;text-align:center;border-radius:12px;padding:7px 2px;font-size:11px;font-weight:700;background:#2e1a66;color:#cdbbea;display:flex;flex-direction:column;gap:3px;align-items:center}
.shr b{font:800 17px/1 Outfit,"Segoe UI",sans-serif;color:inherit}
.shr i{font-style:normal;font-size:15px;line-height:1;display:inline-block}
.shr.ok{background:#16356b;color:#fdf3ff}
.shr.prime{background:#2af0d9;color:#170f3a}
.shr.strong{background:#ff4fa3;color:#fff}
.shr.over{background:#7a1030;color:#fff}
.skey{display:flex;gap:10px;flex-wrap:wrap;font-size:12px;color:var(--w-soft)}
.skey span{display:inline-flex;align-items:center;gap:5px}
.skey i{width:11px;height:11px;border-radius:3px;display:inline-block}
.wcard p.sbig{font:800 22px/1.2 Outfit,"Segoe UI",sans-serif;margin:0 0 4px}
.wcard p.sbig.go{color:#2af0d9}.wcard p.sbig.maybe{color:#ffc83d}.wcard p.sbig.skip{color:#ff8fc0}
.pbtag{display:inline-block;font:800 11px/1.5 "Segoe UI",sans-serif;border-radius:999px;padding:1px 8px;margin-left:6px;vertical-align:middle;background:#2e1a66;color:#cdbbea;white-space:nowrap}
.pbtag.pub{background:#2af0d9;color:#170f3a}
.pbtag.in{background:#ffc83d;color:#170f3a}
.pbv{padding:12px 0;border-bottom:1px solid var(--w-line);display:flex;flex-direction:column;gap:4px}
.pbv:last-child{border-bottom:0;padding-bottom:0}
.pbv h4{margin:0;font:700 16px/1.3 Outfit,"Segoe UI",sans-serif}
.pbv .wlinks{margin-top:4px}
.gfacts{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px;margin-top:6px}
.gfact{background:var(--w-bg);border:1px solid var(--w-line);border-radius:12px;padding:8px 10px;display:flex;flex-direction:column;gap:2px}
.gfact span{font-size:12px;color:var(--w-soft);font-weight:700}
.gfact b{font:700 15px/1.25 Outfit,"Segoe UI",sans-serif}
.gscroll{overflow-x:auto;margin:8px 0}
.gcard{border-collapse:collapse;font-size:14px;min-width:100%}
.gcard th,.gcard td{border:1px solid var(--w-line);padding:6px 8px;text-align:center;white-space:nowrap}
.gcard th{background:var(--w-bg);color:#2af0d9;font-weight:700}
.gcard td:first-child,.gcard th:first-child{text-align:left;font-weight:700;position:sticky;left:0;background:var(--w-card)}
.gmap{height:340px;border-radius:14px;overflow:hidden;border:1px solid var(--w-line)}
.pbd{padding:10px 0;border-bottom:1px solid var(--w-line)}
.pbd>b{display:block;margin-bottom:6px;color:#2af0d9}
.wcard p.pbnote{margin-top:10px}
.wcard ul.tlist{padding:0;margin:0}
#pb .skey{margin:2px 0 8px}
#pb .wsrc{margin-top:10px}
.sspot{display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid var(--w-line)}
.sspot:last-of-type{border-bottom:0}
.sspot svg{flex:none}
.sspot h4{margin:0;font:700 16px/1.2 Outfit,"Segoe UI",sans-serif}
.sspot p{margin:3px 0 0;font-size:13px;line-height:1.4;color:var(--w-soft)}
.sspot p b{color:var(--w-ink);font-weight:700}
.swarn{background:#4d1c63;border:1px solid #ff4fa3;border-radius:18px;padding:12px 16px;font-weight:700}
#sports details summary{cursor:pointer;font-weight:700;color:#2af0d9;margin-top:8px}
#sports .wcard ul{margin:6px 0 0;padding-left:18px;font-size:14px;line-height:1.5}
.xfindrow #xfind{flex:1 1 auto;min-width:0}
#xnear{flex:none;border:1.5px solid #4b2d8a;border-radius:999px;padding:0 16px;font-family:inherit;font-weight:700;font-size:14px;cursor:pointer;background:transparent;color:#fdf3ff;white-space:nowrap}
#xnear[aria-pressed=true]{background:#2af0d9;color:#170f3a;border-color:#2af0d9}
.xsheet .acts #xsay.on{background:#2af0d9;color:#170f3a;border-color:#2af0d9}
.xsheet .acts a,.xsheet .acts button{border:0;border-radius:999px;padding:10px 18px;font-family:inherit;font-weight:700;font-size:14px;cursor:pointer;background:#2af0d9;color:#170f3a;text-decoration:none}
.xsheet .acts button{background:transparent;border:1.5px solid #4b2d8a;color:#fdf3ff}
.xsheet .src{font-size:12px;color:#cdbbea}
.xsheet .src a{color:#cdbbea}
#explore button:focus-visible,#explore a:focus-visible,#explore input:focus-visible{outline:3px solid #ff4fa3;outline-offset:2px}
</style></head><body><div id="app">
<header><h1>De Rock</h1><small>updated {{STAMP}}</small><button type="button" id="hshare">Share</button><button type="button" id="hfind">Search</button><button type="button" id="hbug" hidden>Report</button>
<div class="seg" role="group" aria-label="Pages in this tab"><button data-p="today" aria-pressed="false">Today</button><button data-p="planner" aria-pressed="true">Events</button><button data-p="sports" aria-pressed="false">Sports</button><button data-p="deals" aria-pressed="false">Deals</button><button data-p="list" aria-pressed="false">List</button><button data-p="weather" aria-pressed="false">Weather</button><button data-p="explore" aria-pressed="false">Places</button><button data-p="guide" aria-pressed="false">Field guide</button><button data-p="ocean" aria-pressed="false">Ocean</button><button data-p="transit" aria-pressed="false">Bus &amp; ferry</button></div></header>
<nav class="tabbar" aria-label="Main tabs"><button type="button" data-g="today" aria-pressed="false">Today</button><button type="button" data-g="whatson" aria-pressed="false">What&#39;s on</button><button type="button" data-g="shop" aria-pressed="false">Shop &amp; eat</button><button type="button" data-g="weather" aria-pressed="false">Weather</button><button type="button" data-g="explore" aria-pressed="false">Explore</button></nav>
<iframe id="f" src="planner.html" title="page"></iframe>
<section id="ocean" hidden><div class="wwrap" id="oc"><p class="lnote">No marine forecast in this build yet.</p></div></section>
<section id="sports" hidden><div class="wwrap" style="padding-bottom:0"><div class="xchips" id="spsw" role="group" aria-label="Which sport" hidden><button type="button" data-s="wind" aria-pressed="true">Wind sports</button><button type="button" data-s="pb" aria-pressed="false" hidden>Pickleball</button><button type="button" data-s="yoga" aria-pressed="false" hidden>Yoga</button><button type="button" data-s="snorkel" aria-pressed="false" hidden>Snorkel</button><button type="button" data-s="scuba" aria-pressed="false" hidden>Scuba</button></div></div><div class="wwrap" id="pb" hidden></div><div class="wwrap" id="yg" hidden></div><div class="wwrap" id="snk" hidden></div><div class="wwrap" id="scu" hidden></div><div class="wwrap" id="sp"><p class="lnote">No wind forecast in this build yet.</p></div></section>
<section id="transit" hidden><div class="wwrap" id="bs"><p class="lnote">No bus timetable in this build yet.</p></div></section>
<section id="explore" hidden><div class="xwrap" id="xp"><p class="lnote">Nothing to explore in this build yet.</p></div>
<dialog id="xdlg"><button type="button" id="xx" class="hubx" aria-label="Close">Close</button><div class="xsheet" id="xsheet"></div></dialog></section>
<section id="today" hidden><div class="twrap"><h2 class="xtitle" id="tdate">Today in Bermuda</h2><div id="ttip" hidden></div><div id="tlive" hidden></div><div id="thome"></div><div class="tgrid"><div class="tcard" id="td-story" hidden></div><div class="tcard" id="td-otd" hidden></div><div class="tcard" id="td-quiz" hidden></div><div class="tcard" id="td-street" hidden></div><div class="tcard" id="td-wx"><h3>Weather</h3><p class="tmuted">No weather in this build yet.</p></div><div class="tcard" id="td-boat" hidden></div><div class="tcard" id="td-wind" hidden></div><div class="tcard" id="td-pb" hidden></div><div class="tcard" id="td-yg" hidden></div><div class="tcard" id="td-bus" hidden></div><div class="tcard" id="td-trash" hidden></div><div class="tcard" id="td-hol" hidden></div><div class="tcard" id="td-school" hidden></div><div class="tcard" id="td-help" hidden></div><div class="tcard" id="td-roads" hidden></div><div class="tcard" id="td-power" hidden></div><div class="tcard" id="td-ae" hidden></div><div class="tcard" id="td-on"><h3>On today</h3><p class="tmuted">Nothing listed in this build.</p></div><div class="tcard" id="td-deal" hidden></div><div class="tcard" id="td-go" hidden></div></div></div></section>
<section id="weather" hidden><div class="wwrap" id="wx"><p class="lnote">No weather in this build yet.</p></div></section>
<section id="list" hidden>
  <div class="lwrap">
    <p class="lnote" id="lstatus">Loading the shared list...</p>
    <form id="ladd" autocomplete="off"><input id="lname" placeholder="Add something (e.g. bananas)" maxlength="80" required><select id="lstore"><option value="">Any store</option><option>MarketPlace</option><option>Lindo's</option><option>Supermart</option><option>Miles</option><option>Pronto</option><option>Price Rite</option><option>Arnold's</option></select><button type="submit">Add</button></form>
    <div id="litems"></div>
    <div class="lbtns"><button type="button" id="lclear">Clear ticked</button><button type="button" id="lclearall" class="ghost">Clear all</button></div>
    <h2>This week's best buys</h2>
    <p class="lnote" id="lbestnote"></p>
    <div id="lbest"></div>
  </div>
</section>
<dialog id="stdlg"><div class="stwrap"><button type="button" class="hubx" data-sx="1" aria-label="Close">Close</button><div class="sthead"></div><div class="stask"></div><div class="stmap"><canvas></canvas></div><div class="stfoot"></div></div></dialog>
<dialog id="tldlg"><button type="button" id="tlx" class="hubx" aria-label="Close">Close</button><div id="tlbody"></div></dialog>
<div id="bugw" hidden><form id="bugf" autocomplete="off"><button type="button" id="bugx" class="hubx" aria-label="Close">Close</button><h2>Something wrong?</h2><p>Tell us what broke or what is out of date. One line is plenty.</p><textarea id="bugt" maxlength="600" rows="4" placeholder="For example: the yoga times for Saturday are wrong"></textarea><input id="bugc" maxlength="80" placeholder="Your name or email, only if you want a reply"><input id="bugh" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><p id="bugn"></p><div class="bugb"><button type="submit" id="bugs">Send</button></div><p>Sent with your note: the page you were on, the build date and your phone type. Nothing else, and nothing you send is shown to other people.</p></form></div>
<script type="application/json" id="feedback-data">{{FEEDBACK}}</script>
<script>
// Report button and the Hub's own error reports. Both post to the Google Apps Script web app named in
// events/data/feedback.json, which writes one row per report to a private Google Sheet. This block sits ahead of
// the main script so that an error in the main script is caught too. Limits kept on this phone (key hub-bug):
// one note every two minutes, five a day, and three error reports a day.
(function(){
  let FB={}; try{FB=JSON.parse(document.getElementById('feedback-data').textContent)||{}}catch(e){}
  const U=FB.url, BUILD='{{BUILD}}', DAY=86400000;
  const get=()=>{try{return JSON.parse(localStorage.getItem('hub-bug')||'{}')||{}}catch(e){return {}}};
  const put=s=>{try{localStorage.setItem('hub-bug',JSON.stringify(s))}catch(e){}};
  let last='';
  document.addEventListener('click',e=>{const c=e.target.closest&&e.target.closest('.tcard[id],[data-id],[data-uid],[data-s]'); if(c)last=String(c.id||c.dataset.id||c.dataset.uid||c.dataset.s||'').slice(0,60)},true);
  const page=()=>{const b=document.querySelector('.seg button[aria-pressed=true]'); return (b&&b.dataset.p)||location.hash.slice(1,40)};
  const mode=()=>{try{return matchMedia('(display-mode: standalone)').matches?'installed':'browser'}catch(e){return 'browser'}};
  const send=(kind,msg,contact)=>fetch(U,{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({kind:kind,msg:String(msg).slice(0,600),contact:String(contact||'').slice(0,80),page:page(),card:last,build:BUILD,app:mode(),screen:innerWidth+'x'+innerHeight,ua:navigator.userAgent.slice(0,160)})});
  if(FB.fixed&&FB.fixed.length)window.addEventListener('load',()=>{const w=document.querySelector('#today .twrap'); if(!w)return; const p=document.createElement('p'); p.className='tfixed'; p.textContent='Fixed lately: '+FB.fixed.join('. ')+'.'; w.appendChild(p)});
  if(!U)return;
  if(location.hostname.endsWith('github.io')){
    const auto=m=>{m=String(m||'').slice(0,300); if(m.length<5||m.indexOf('Script error')===0||m.indexOf('ServiceWorker')>-1)return; const s=get(), d=new Date().toISOString().slice(0,10); if(s.ad!==d){s.ad=d;s.am=[]} if(s.am.length>=3||s.am.indexOf(m)>-1)return; s.am.push(m); put(s); try{send('auto',m,'').catch(()=>{})}catch(e){}};
    window.addEventListener('error',e=>{if(e&&e.message)auto(e.message+' @'+String(e.filename||'').split('/').pop().slice(0,40)+':'+(e.lineno||0))});
    window.addEventListener('unhandledrejection',e=>{const r=e&&e.reason; auto('promise: '+String((r&&r.message)||r||''))});
  }
  const w=document.getElementById('bugw'), hb=document.getElementById('hbug'), t=document.getElementById('bugt'), n=document.getElementById('bugn'), sb=document.getElementById('bugs');
  const shut=()=>{w.hidden=true};
  hb.hidden=false;
  hb.addEventListener('click',()=>{n.textContent='';w.hidden=false;t.focus()});
  t.addEventListener('input',()=>{n.textContent=''});
  document.getElementById('bugx').addEventListener('click',shut);
  w.addEventListener('click',e=>{if(e.target===w)shut()});
  document.getElementById('bugf').addEventListener('submit',e=>{e.preventDefault();
    const msg=t.value.trim(), now=Date.now(), s=get();
    if(msg.length<5){n.textContent='Add a few more words so we can find it.';return}
    if(document.getElementById('bugh').value){shut();return}
    s.u=(s.u||[]).filter(x=>now-x<DAY);
    if(s.u.length>=5){n.textContent='Thanks, that is five notes today, which is the limit. Send more tomorrow.';return}
    if(s.u.length&&now-s.u[s.u.length-1]<120000){n.textContent='Thanks, your last note went through. Wait two minutes before the next one.';return}
    if(navigator.onLine===false){n.textContent='No signal right now. Your note stays here: send it when you are back online.';return}
    sb.disabled=true; sb.textContent='Sending...';
    send('user',msg,document.getElementById('bugc').value.trim()).then(()=>{s.u.push(now);put(s);t.value='';n.textContent='Sent. Thank you.';setTimeout(shut,1500)},()=>{n.textContent='That did not send. Check your signal and try again.'}).then(()=>{sb.disabled=false;sb.textContent='Send'});
  });
})();
</script>
<script type="application/json" id="analytics-data">{{ANALYTICS}}</script>
<script>
// Usage counts for the website, through GoatCounter (no cookies, nothing that names a person). Off unless
// events/data/analytics.json holds the site code. Depends on: analytics-data above, the tab bar (.tabbar), the
// home tiles and brief (#thome, .ttiles), the Explore kind buttons (data-k inside #explore), the header buttons
// (hshare, hfind, hbug), the whole Hub search (#hs, #hsr) and window.hubUsed, which the main script calls for
// every page, sport and place opened. Only the github.io website counts. A phone opened once with ?notrack=1
// is left out from then on (key hub-notrack). This block never stops the page: every step is guarded.
(function(){
  let A={}; try{A=JSON.parse(document.getElementById('analytics-data').textContent)||{}}catch(e){}
  const code=A.goatcounter; if(!code)return;
  if(!location.hostname.endsWith('github.io'))return;
  let QS=null; try{QS=new URLSearchParams(location.search)}catch(e){}
  try{const q=QS&&QS.get('notrack'); if(q==='1')localStorage.setItem('hub-notrack','1'); if(q==='0')localStorage.removeItem('hub-notrack'); if(localStorage.getItem('hub-notrack')==='1')return}catch(e){}
  const END='https://'+code+'.goatcounter.com/count', MAX=150;
  window.goatcounter={no_onload:true,endpoint:END};
  const queue=[]; let ready=false, sent=0;
  const clean=t=>String(t==null?'':t).toLowerCase().replace(/[^a-z0-9:_ -]+/g,' ').replace(/ +/g,' ').trim().slice(0,60);
  const flush=()=>{while(queue.length){const x=queue.shift(); try{window.goatcounter.count(x)}catch(e){}}};
  const hit=(path,title,isEvent)=>{if(sent>=MAX)return; sent+=1; queue.push({path:path,title:String(title||path).slice(0,80),event:!!isEvent}); if(ready)flush()};
  const ev=(group,id,title)=>{id=clean(id); if(id)hit(group+'/'+id,title||(group+': '+id),true)};
  window.hubCount=ev;
  window.hubBuzz=ms=>{try{if(navigator.vibrate)navigator.vibrate(ms)}catch(e){}};
  const s=document.createElement('script'); s.async=true; s.src='https://gc.zgo.at/count.js'; s.setAttribute('data-goatcounter',END);
  s.onload=()=>{ready=true;flush()}; document.head.appendChild(s);
  // one visit, how the Hub was opened and where it landed
  let mode='browser'; try{if(matchMedia('(display-mode: standalone)').matches)mode='installed'}catch(e){}
  const land=QS&&QS.get('place')?'shared place':QS&&QS.get('event')?'shared event':(location.hash.slice(1,30)||'today');
  hit('/hub','De Rock',false); ev('open',mode); ev('land',land);
  // pages, sports and places: the main script already reports each one to window.hubUsed
  window.addEventListener('load',()=>{const orig=window.hubUsed; if(typeof orig!=='function')return;
    window.hubUsed=function(k,id,label){try{if(id&&id!=='today')ev(k,id,label?k+': '+label:'')}catch(e){} return orig.apply(this,arguments)}});
  document.addEventListener('click',e=>{try{const t=e.target; if(!t||!t.closest)return; let b;
    if((b=t.closest('.tabbar button[data-g]')))ev('tab',b.dataset.g);
    else if((b=t.closest('.ttiles button[data-to]')))ev('tile',String(b.dataset.to).split(':').pop(),'tile: '+b.textContent);
    else if((b=t.closest('#thome button[data-to]')))ev('brief',String(b.dataset.to).split(':').pop());
    else if((b=t.closest('#explore button[data-k]')))ev('kind',b.dataset.k);
    else if(t.closest('#hshare'))ev('header','share');
    else if(t.closest('#hfind'))ev('header','search');
    else if(t.closest('#hbug'))ev('header','report');
  }catch(x){}},true);
  // a whole Hub search that found nothing, counted once the typing has stopped for two seconds
  let wait=0;
  document.addEventListener('input',e=>{try{const i=e.target; if(!i||!i.closest||!i.closest('#hs'))return; clearTimeout(wait);
    wait=setTimeout(()=>{try{const q=clean(i.value), n=document.querySelector('#hsr .hsnote'); if(q.length>=3&&n&&n.textContent.indexOf('Nothing in De Rock')===0)ev('search none',q,'no result: '+q)}catch(x){}},2000)}catch(x){}},true);
})();
</script>
<script>
const f=document.getElementById('f');
const listSec=document.getElementById('list'), wxSec=document.getElementById('weather'), xpSec=document.getElementById('explore'), tdSec=document.getElementById('today'), spSec=document.getElementById('sports'), ocSec=document.getElementById('ocean'), bsSec=document.getElementById('transit');
// Leaflet (the map library) is fetched once, the first time any map is needed, and shared by every map on the page.
window.hubLeaflet=(function(){let st=0;const q=[];return function(ok,bad){if(st===2){ok();return}if(st===3){if(bad)bad();return}q.push([ok,bad]);if(st===1)return;st=1;
  const css=document.createElement('link');css.rel='stylesheet';css.href='https://unpkg.com/leaflet@1.9.4/dist/leaflet.css';document.head.appendChild(css);
  const js=document.createElement('script');js.src='https://unpkg.com/leaflet@1.9.4/dist/leaflet.js';
  js.onload=()=>{st=2;q.forEach(x=>x[0]())};js.onerror=()=>{st=3;q.forEach(x=>{if(x[1])x[1]()})};document.head.appendChild(js)}})();
// Five main tabs sit along the bottom of the screen. Each holds one or more pages, and the row of buttons in the
// header switches between the pages of the tab in view (it hides when the tab has only one page).
const GROUPS={today:['today'],whatson:['planner','sports'],shop:['deals','list'],weather:['weather'],explore:['explore','guide','ocean','transit']}, lastIn={};
const groupOf=p=>Object.keys(GROUPS).find(g=>GROUPS[g].indexOf(p)>-1)||'today';
function go(p){const isList=p==='list', isWx=p==='weather', isXp=p==='explore'||p==='guide', isTd=p==='today', isSp=p==='sports', isOc=p==='ocean'||p==='transit';ocSec.hidden=p!=='ocean';bsSec.hidden=p!=='transit';listSec.hidden=!isList;wxSec.hidden=!isWx;xpSec.hidden=!isXp;tdSec.hidden=!isTd;spSec.hidden=!isSp;f.hidden=isList||isWx||isXp||isTd||isSp||isOc;if(!isList&&!isWx&&!isXp&&!isTd&&!isSp&&!isOc)f.src=p+'.html';document.querySelectorAll('.seg button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.p===p?'true':'false'));const grp=groupOf(p);lastIn[grp]=p;document.querySelectorAll('.seg button').forEach(b=>{b.hidden=GROUPS[grp].indexOf(b.dataset.p)<0});document.querySelector('.seg').hidden=GROUPS[grp].length<2;document.querySelectorAll('.tabbar button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.g===grp?'true':'false'));const cur=document.querySelector('.seg button[aria-pressed=true]');if(cur&&cur.scrollIntoView)cur.scrollIntoView({block:'nearest',inline:'center'});if(isXp){window.hubXWant=p==='guide'?'guide':'places';if(window.hubXMode)window.hubXMode(window.hubXWant)}try{localStorage.setItem('hub-page',p)}catch(e){}location.hash=p==='sports'?((window.hubSportTags||{})[window.hubSport]||({pb:'pickleball',yoga:'yoga',snorkel:'snorkel',scuba:'scuba'})[window.hubSport]||'sports'):p}
window.hubGo=go;
document.querySelector('.seg').addEventListener('click',e=>{const b=e.target.closest('button');if(b)go(b.dataset.p)});
document.querySelector('.tabbar').addEventListener('click',e=>{const b=e.target.closest('button[data-g]');if(b)go(lastIn[b.dataset.g]||GROUPS[b.dataset.g][0])});
window.addEventListener('message',e=>{const u=e.data&&e.data.hubOpen;if(typeof u!=='string'||!/^https?:/i.test(u))return;const a=document.createElement('a');a.href=u;a.target='_blank';a.rel='noopener';document.body.appendChild(a);a.click();a.remove()});
let p='today';
if(['#today','#deals','#planner','#list','#weather','#ocean','#sports','#transit','#explore','#guide'].includes(location.hash))p=location.hash.slice(1);
if(location.hash==='#pickleball'){p='sports';window.hubSport='pb'}
if(location.hash==='#yoga'){p='sports';window.hubSport='yoga'}
if(location.hash==='#snorkel'||location.hash==='#scuba'){p='sports';window.hubSport=location.hash.slice(1)}
if(['#running','#cycling','#triathlon','#sailing','#powerboats','#golf'].includes(location.hash)){p='sports';window.hubSport=location.hash.slice(1)}
// A shared link: ?place=<Explore id> or ?event=<planner key> on the address opens that item (see share_pages in run.py).
const QS=new URLSearchParams(location.search), wantPlace=(QS.get('place')||'').replace(/[^a-z0-9-]/g,''), wantEvent=(QS.get('event')||'').replace(/[^a-z0-9-]/g,'');
if(wantPlace)p='explore'; if(wantEvent)p='planner';
// Share one thing: the phone's share sheet where there is one, otherwise the link is copied.
window.hubShare=function(btn,title,text,url){
  let d=document.getElementById('shdlg');
  if(!d){d=document.createElement('dialog'); d.id='shdlg';
    d.style.cssText='border:1px solid #4b2d8a;border-radius:20px;padding:18px 18px 16px;background:#241552;color:#fdf3ff;width:min(360px,calc(100vw - 40px));font-family:inherit';
    d.innerHTML='<button type="button" class="hubx" data-sh="x" aria-label="Close" style="position:static;float:right;margin:0 0 8px 12px">Close</button><h3 style="margin:2px 0 4px;font-size:17px">Share</h3><p id="shwhat" style="margin:0 0 14px;font-size:14px;opacity:.85;clear:both"></p>'
      +'<div style="display:grid;gap:10px">'+[['wa','WhatsApp','#25d366','#06281a'],['sms','Text message','#2af0d9','#170f3a'],['copy','Copy link','#fdf3ff','#170f3a'],['more','More...','transparent','#fdf3ff']].map(o=>'<button type="button" data-sh="'+o[0]+'" style="border:1.5px solid '+(o[2]==='transparent'?'#fdf3ff':o[2])+';background:'+o[2]+';color:'+o[3]+';border-radius:999px;padding:13px 16px;font-family:inherit;font-weight:700;font-size:15px;cursor:pointer">'+o[1]+'</button>').join('')+'</div>';
    document.body.appendChild(d);
    d.addEventListener('click',e=>{if(e.target===d){d.close();return} const b=e.target.closest('button[data-sh]'); if(!b)return; const k=b.dataset.sh, S=d._s||{}, msg=S.text+' '+S.url;
      if(k==='x'){d.close();return}
      if(k==='wa'){window.open('https://wa.me/?text='+encodeURIComponent(msg),'_blank','noopener');d.close();return}
      if(k==='sms'){location.href='sms:?&body='+encodeURIComponent(msg);d.close();return}
      if(k==='copy'){const done=t=>{b.textContent=t;setTimeout(()=>{b.textContent='Copy link'},2000)}; try{navigator.clipboard.writeText(msg).then(()=>done('Copied'),()=>done('Copy failed'))}catch(x){done('Copy failed')} return}
      if(k==='more'){d.close(); if(navigator.share){try{navigator.share({title:S.title,text:S.text,url:S.url}).catch(()=>{})}catch(x){}}}})}
  d._s={title:title,text:text,url:url}; d.querySelector('#shwhat').textContent=text; d.querySelector('[data-sh=more]').hidden=!navigator.share;
  try{d.showModal()}catch(x){d.setAttribute('open','')}};
tdSec.addEventListener('click',e=>{const b=e.target.closest('button[data-go]');if(b)go(b.dataset.go)});
// Share: always the public website address for the tab in view, so a link sent from the artifact still opens for anyone.
document.getElementById('hshare').addEventListener('click',e=>{window.hubShare(e.currentTarget,'De Rock','De Rock, the Bermuda everything app','https://mkatzsch.github.io/bermuda-hub/'+(location.hash||''))});
// Add to home screen: a one time tip on phones, on the website only, until it is installed or dismissed.
(function(){const tip=document.getElementById('ttip'), ua=navigator.userAgent||''; let off=false; try{off=localStorage.getItem('hub-tip-home')==='1'}catch(e){}
  const phone=/iPhone|iPad|iPod|Android/i.test(ua), installed=(window.matchMedia&&window.matchMedia('(display-mode: standalone)').matches)||navigator.standalone===true;
  if(!tip||off||!phone||installed||!location.hostname.endsWith('github.io'))return;
  const ios=/iPhone|iPad|iPod/i.test(ua);
  tip.className='ttip'; tip.hidden=false;
  tip.innerHTML='<b>Keep De Rock on your home screen</b>'+(ios?'In Safari, tap the Share button at the bottom of the screen, then Add to Home Screen.':'Tap the three dots at the top of the browser, then Add to Home screen.')+'<button type="button" aria-label="Dismiss">×</button>';
  tip.querySelector('button').addEventListener('click',()=>{tip.hidden=true;try{localStorage.setItem('hub-tip-home','1')}catch(e){}});})();
if(wantEvent)window.hubWantEvent=wantEvent;  // the planner page reads this when it loads inside the Hub
go(p);
if(wantPlace)window.addEventListener('load',()=>setTimeout(()=>{if(window.hubOpenPlace)window.hubOpenPlace(wantPlace)},300));
if(wantPlace||wantEvent){try{QS.delete('place');QS.delete('event');const q=QS.toString();history.replaceState(null,'',location.pathname+(q?'?'+q:'')+location.hash)}catch(e){}}

// ---- Today tab: the date, what is on, and this week's best buys
(function(){
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const now=new Date(), iso=now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), m=+iso.slice(5,7), d=+iso.slice(8,10);
  document.getElementById('tdate').textContent=now.toLocaleDateString('en-GB',{timeZone:'Atlantic/Bermuda',weekday:'long',day:'numeric',month:'long'})+' in Bermuda';
  let T={events:[]};try{T=JSON.parse(document.getElementById('today-data').textContent)}catch(e){}
  const ev=(T.events||[]).filter(e=>e.m===m&&e.d===d), tm=new Date(now.getTime()+86400000).toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), ev2=(T.events||[]).filter(e=>e.m===+tm.slice(5,7)&&e.d===+tm.slice(8,10));
  const row=e=>'<li><b>'+esc(e.name)+'</b><span>'+esc([e.t,e.venue].filter(Boolean).join(', '))+'</span></li>';
  if(ev.length||ev2.length)document.getElementById('td-on').innerHTML='<h3>On today</h3>'+(ev.length?'<ul class="tlist">'+ev.slice(0,5).map(row).join('')+'</ul>'+(ev.length>5?'<p class="tmuted">and '+(ev.length-5)+' more</p>':''):'<p class="tmuted">Nothing listed for today.</p>')+(ev2.length?'<h3 style="margin-top:12px">Tomorrow</h3><ul class="tlist">'+ev2.slice(0,3).map(row).join('')+'</ul>':'')+'<button type="button" data-go="planner">All of what&#39;s on</button>';
  let B={items:[]};try{B=JSON.parse(document.getElementById('best-buys').textContent)}catch(e){}
  if(B.items&&B.items.length){const c=document.getElementById('td-deal');c.hidden=false;c.innerHTML='<h3>Best buys this week</h3><ul class="tlist">'+B.items.slice(0,4).map(b=>'<li><b>'+esc(b.name)+'</b><span>'+esc(b.store)+', $'+esc(b.price)+' '+esc(b.unit)+'</span></li>').join('')+'</ul><button type="button" data-go="deals">All the deals</button>';}
})();

// ---- Explore tab: a map of the island you tap through, with each place's story opening right here on the page.
(function(){
  let X={};try{X=JSON.parse(document.getElementById('explore-data').textContent)}catch(e){}
  const el=document.getElementById('xp'); if(!X||!X.sites||!X.sites.length)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const kinds=Object.assign({},X.kinds||{},{turtle:'Turtle sightings'}); let kind='all', q='', map=null, layer=null, pins={}, placing=false, all=false;
  const COL={trail:'#9fd3ff',turtle:'#3fe0a0',house:'#f7a8ff',grave:'#b8c4d6',fort:'#ffb25e',wreck:'#2af0d9',ruin:'#c9a7ff',beach:'#fff27a',art:'#ff4fa3',park:'#7ff0a8',nature:'#7ff0a8',tattoo:'#ff7a59',science:'#5ad1ff',lionfish:'#ff3b3b',triangle:'#b3ff5a',haunted:'#f2f2f7',island:'#ffd9a0',kiln:'#e9e2c8',stories:'#ffe08a',people:'#ffb3a7',family:'#ff9ecb',arts:'#ffd24a',taste:'#ffa94d',howto:'#8be9fd',landmark:'#f5c2ff',pubs:'#ffcf5c',onwater:'#4fd8ff',made:'#c8f27a',picks:'#ff8fb1'};
  const col=k=>COL[k]||'#ffffff';
  const cls=s=>/^(no |no,|not |closed|private|by boat only, no)/i.test(s.access)?'no':/look only|look from|from a boat|from the ferry|from the harbour|visible from|seen from|^dive/i.test(s.access+' '+s.kids)?'look':'ok';
  const goWord={ok:'You can go',look:'Look from outside, or a dive',no:'Closed or private'};
  // The hunt: tick off places you have been and mosaics you have found, and add mosaics of your own where you stand.
  // Kept on this device only (browser storage), so each phone has its own tally.
  const load=(k,d)=>{try{const v=JSON.parse(localStorage.getItem(k));return v==null?d:v}catch(e){return d}}, save=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
  const seen=new Set(load('hub-seen',[])); let mine=load('hub-my-finds',[]);
  const MOSAICS=47;
  X.sites=X.sites.concat(mine);
  // Photos: one per place, taken or picked on the phone, shrunk to 1280 pixels and kept in this browser's own
  // database (IndexedDB), so they stay on the device and never leave it.
  const hasPhoto=new Set();
  const pdb=()=>new Promise((res,rej)=>{const r=indexedDB.open('hub-photos',1);r.onupgradeneeded=()=>r.result.createObjectStore('photos');r.onsuccess=()=>res(r.result);r.onerror=()=>rej(r.error)});
  const ptx=async(mode,fn)=>{const d=await pdb();return new Promise((res,rej)=>{const t=d.transaction('photos',mode), q=fn(t.objectStore('photos'));t.oncomplete=()=>res(q.result);t.onerror=()=>rej(t.error)})};
  const putPhoto=(id,blob)=>ptx('readwrite',st=>st.put(blob,id)).then(()=>{hasPhoto.add(id)});
  const getPhoto=id=>ptx('readonly',st=>st.get(id));
  const delPhoto=id=>ptx('readwrite',st=>st.delete(id)).then(()=>{hasPhoto.delete(id)});
  const shrink=file=>new Promise((res,rej)=>{const im=new Image(), u=URL.createObjectURL(file);
    im.onload=()=>{const k=Math.min(1,1280/Math.max(im.naturalWidth,im.naturalHeight)), c=document.createElement('canvas');c.width=Math.round(im.naturalWidth*k);c.height=Math.round(im.naturalHeight*k);
      c.getContext('2d').drawImage(im,0,0,c.width,c.height);URL.revokeObjectURL(u);c.toBlob(b=>b?res(b):rej(new Error('no picture')),'image/jpeg',0.82)};
    im.onerror=()=>{URL.revokeObjectURL(u);rej(new Error('not a picture'))};im.src=u});
  const pick=()=>new Promise(res=>{const f=document.createElement('input');f.type='file';f.accept='image/*';f.onchange=()=>res(f.files&&f.files[0]?f.files[0]:null);f.click()});
  const shown=()=>X.sites.filter(s=>(kind==='all'||s.kind===kind||(s.also||[]).indexOf(kind)>-1||(kind==='bnt'&&s.bnt))&&(!q||(s.name+' '+s.parish+' '+(kinds[s.kind]||'')).toLowerCase().includes(q)));
  const live=location.hostname.endsWith('github.io')||location.hostname==='localhost'||location.hostname==='127.0.0.1'||location.protocol==='file:';
  // The pictures on a place's sheet: our own photos (s.own, files in places/) and the one found on Wikimedia Commons
  // (s.photo). One picture shows full width, several show as a row to swipe. Only on the website copy.
  const xpics=s=>{ if(!live)return '';
    const own=(s.own||[]).map(o=>'<figure class="xweb"><img loading="lazy" alt="'+esc(o.cap||'')+'" src="'+esc(o.u)+'"'+(o.w&&o.h?' style="aspect-ratio:'+(+o.w)+'/'+(+o.h)+'"':'')+'><figcaption>'+(o.cap?esc(o.cap)+'. ':'')+'Photo: De Rock</figcaption></figure>');
    const web=s.photo&&s.photo.u?['<figure class="xweb"><img loading="lazy" alt="" src="'+esc(s.photo.u)+'"><figcaption>Photo: '+esc(s.photo.by)+', '+esc(s.photo.lic)+', <a href="'+esc(s.photo.page)+'" target="_blank" rel="noopener">Wikimedia Commons</a></figcaption></figure>']:[];
    const all=s.webfirst?web.concat(own):own.concat(web);
    return all.length>1?'<div class="xpics">'+all.join('')+'</div><p class="xpicn">Swipe for more photos</p>':all.join('')};
  el.innerHTML='<h2 class="xtitle">Explore the island</h2><p class="xlead">'+X.sites.length+' places. Pick a kind, search for a name, or see what is near you.</p>'
    +'<div class="wmtog" id="xmode" role="group" aria-label="Explore"><button type="button" data-m="places" aria-pressed="true">Places</button><button type="button" data-m="guide" aria-pressed="false">Field guide</button></div>'
    +'<div class="xbadges" id="xbadges"></div><div id="xplaces" class="xpane">'
    +(navigator.geolocation?'<div class="tnear" id="xnearbox"><div class="tnrow"><button type="button" id="tnb">What is near me?</button><button type="button" id="thb">History near me</button></div><div id="tnl"></div></div>':'')
    +'<div id="xroutes"></div><div class="xchips" id="xchips"></div><div class="xprog" id="xprog"></div>'
    +(live?'<div class="xmapbox"><div id="xmap" role="application" aria-label="Map of Bermuda with a pin for each place"></div><span class="xmaphint" id="xmaphint">Loading the map...</span><div class="xbase" id="xbase" role="group" aria-label="Map style" hidden><button type="button" data-b="street">Map</button><button type="button" data-b="sat">Satellite</button></div></div>':'')
    +'<div class="xfindrow"><input id="xfind" type="search" placeholder="Find a place, a parish or a kind" aria-label="Find a place">'+'</div>'
    +'<div class="xkinds" id="xkinds"></div><div class="xcards" id="xcards"></div><p class="wsrc">'+esc(X.note||'')+'</p></div>'
    +'<div id="xguide" class="xpane" hidden><p class="xlead">What people are seeing in Bermuda, from the sightings islanders and visitors log on iNaturalist. Tap one for its story and where it was last seen.</p><div class="wcard sea gturtle"><h3>Seen a sea turtle?</h3><p>Young green turtles and hawksbills grow up on Bermuda&#39;s seagrass beds and reefs. Log each one you see and it goes on your own map with the date, the time and the spot.</p><div class="acts"><button type="button" id="gturtlelog">Log a turtle sighting</button><a href="tel:+14412932727">Hurt or stranded turtle: call 293-2727, then #999</a></div></div><div class="xchips" id="gchips"></div><div class="xchips" id="gopts"></div><div class="xprog" id="gprog"></div><div class="gcards" id="gcards"></div><p class="wsrc">Sightings, names and photos from iNaturalist (inaturalist.org), limited to confirmed records in Bermuda, saved into De Rock by the morning run. Descriptions from Wikipedia. Photos are shown only where the photographer has shared them under a Creative Commons licence.</p></div>';
  // Near me: where the phone is, kept only while the page is open. Distances are straight lines in kilometres.
  let me=null, meDot=null;
  const far=s=>{if(!me||!s.lat||!s.lon)return Infinity;const R=6371,r=Math.PI/180,a=Math.sin((s.lat-me.lat)*r/2),b=Math.sin((s.lon-me.lon)*r/2),h=a*a+Math.cos(me.lat*r)*Math.cos(s.lat*r)*b*b;return 2*R*Math.asin(Math.sqrt(h))};
  const farText=d=>d===Infinity?'':(d<1?Math.round(d*100)*10+' m away':d.toFixed(1)+' km away');
  const inBda=()=>me&&me.lat>32.18&&me.lat<32.46&&me.lon>-65.02&&me.lon<-64.52;
  function drawMe(){if(!map)return;if(meDot){map.removeLayer(meDot);meDot=null}if(!me||!inBda())return;
    meDot=L.circleMarker([me.lat,me.lon],{radius:8,color:'#ffffff',weight:3,fillColor:'#2f7bff',fillOpacity:1,interactive:false}).addTo(map);}
  // Read it to me: the phone reads the sheet aloud, a sentence or two at a time so long stories are not cut off.
  const canSay='speechSynthesis' in window&&'SpeechSynthesisUtterance' in window;
  const hush=()=>{try{speechSynthesis.cancel()}catch(e){}};
  function say(btn,texts){
    if(btn.classList.contains('on')){hush();btn.classList.remove('on');btn.textContent='Read it to me';return}
    const bits=[];texts.filter(Boolean).forEach(t=>{String(t).replace(/([.!?])[ ]+/g,'$1|').split('|').forEach(x=>{x=x.trim();if(!x)return;const last=bits[bits.length-1];if(last&&last.length+x.length<180)bits[bits.length-1]=last+' '+x;else bits.push(x)})});
    if(!bits.length)return;
    try{hush();bits.forEach((t,i)=>{const u=new SpeechSynthesisUtterance(t);u.lang='en-GB';u.rate=0.95;if(i===bits.length-1)u.onend=()=>{btn.classList.remove('on');btn.textContent='Read it to me'};speechSynthesis.speak(u)});
      btn.classList.add('on');btn.textContent='Stop reading';}catch(e){btn.textContent='This device cannot read aloud'}
  }
  // The first screen: one tile per kind of place. The map and the cards wait until a kind is picked, a search
  // is typed, Near me is on or a pin is being placed, so the map never opens with every pin on it.
  const nOf=k=>X.sites.filter(s=>s.kind===k||(s.also||[]).indexOf(k)>-1).length;
  // The five groups Explore opens on, in order, each with its kinds in the order they are shown. Edit here to
  // move a kind. Colours are the dot on the group's tile.
  const EXPLORE_GROUPS=[
    {id:'history',name:'History and stories',c:'#ffe08a',k:['stories','people','fort','house','landmark','ruin','grave','kiln','haunted','triangle','bnt']},
    {id:'sea',name:'Sea and shore',c:'#2af0d9',k:['beach','wreck','island','lionfish','turtle']},
    {id:'nature',name:'Nature and science',c:'#7ff0a8',k:['park','trail','science']},
    {id:'culture',name:'Art and culture',c:'#ff4fa3',k:['art','arts','made','tattoo']},
    {id:'do',name:'Eat, drink and do',c:'#ffb25e',k:['taste','pubs','family','picks','howto']}];
  let grp=null;
  // Island of lights: every place with a pin as a dot, coloured by its group, so the island's shape appears.
  // Drawn from the pins alone (no coastline file). Far offshore pins are left out so the island fills the frame.
  function isle(gs){
    const P=X.sites.filter(s=>s.lat>32.22&&s.lat<32.42&&s.lon>-64.92&&s.lon<-64.62); if(P.length<40)return '';
    const colOf={};gs.forEach(g=>g.k.forEach(k=>{if(!colOf[k])colOf[k]=g.c}));
    // The frame is set by the middle 96 percent of pins each way, so one far reef wreck does not shrink the island.
    const lo=P.map(s=>s.lon).sort((x,y)=>x-y), la=P.map(s=>s.lat).sort((x,y)=>x-y), q=(v,f)=>v[Math.min(v.length-1,Math.max(0,Math.round(f*(v.length-1))))];
    const a=q(lo,.02), b=q(lo,.98), c=q(la,.02), d=q(la,.98);
    const W=346, Hh=Math.round(W*(d-c)/((b-a)*Math.cos(32.3*Math.PI/180))), pad=10;
    const dots=P.map((s,i)=>'<circle'+(i%4===0?' class="tw"':'')+' cx="'+(pad+(s.lon-a)/(b-a)*W).toFixed(1)+'" cy="'+(pad+(d-s.lat)/(d-c)*Hh).toFixed(1)+'" r="'+(s.kind==='wreck'?1.8:2.6)+'" fill="'+(colOf[s.kind]||'#cdbbea')+'"/>').join('');
    return '<button type="button" class="xisle" data-k="all" data-isle="1" aria-label="A picture of every place as a dot. Open the full map."><svg viewBox="0 0 '+(W+pad*2)+' '+(Hh+pad*2)+'" aria-hidden="true">'+dots+'</svg><span>'+P.length+' places, each one a light. Tap for the map.</span></button>';
  }
  const atHome=()=>kind==='all'&&!all&&!q&&!me&&!placing;
  let wasHome=null;
  function homeView(){
    const h=atHome(), kb=document.getElementById('xkinds'), mb=el.querySelector('.xmapbox'); if(!kb)return;
    ['xchips','xprog','xroutes','xcards'].forEach(id=>{const e=document.getElementById(id); if(e)e.style.display=h?'none':''});
    if(mb)mb.style.display=h?'none':''; kb.style.display=h?'':'none';
    if(h){
      // Groups first, then the kinds inside the one that was tapped. "bnt" is the National Trust tile, which is a
      // filter and not a kind. A kind that is in no group lands under More, so a new kind is never lost.
      const live=Object.keys(kinds).filter(k=>nOf(k)&&k!=='onwater'), inG=new Set([].concat.apply([],EXPLORE_GROUPS.map(g=>g.k)));
      const gs=EXPLORE_GROUPS.map(g=>({id:g.id,name:g.name,c:g.c,k:g.k.filter(k=>k==='bnt'||live.indexOf(k)>-1)})), rest=live.filter(k=>!inG.has(k));
      if(rest.length)gs.push({id:'more',name:'More',c:'#cdbbea',k:rest});
      const cnt=k=>k==='bnt'?X.sites.filter(s=>s.bnt).length:nOf(k), nm=k=>k==='bnt'?'National Trust':kinds[k], cl=k=>k==='bnt'?'#fff':col(k);
      const tile=k=>'<button type="button" data-k="'+k+'"><i style="background:'+cl(k)+'"></i><b>'+esc(nm(k))+'</b><span>'+cnt(k)+(cnt(k)===1?' place':' places')+'</span></button>';
      const g=gs.filter(x=>x.id===grp)[0];
      if(g)kb.innerHTML='<button type="button" class="xback" data-g=""><b>&lsaquo; All of Explore</b><span>'+esc(g.name)+'</span></button>'+g.k.map(tile).join('');
      else kb.innerHTML=isle(gs)+gs.filter(x=>x.k.length).map(x=>'<button type="button" class="xgrp" data-g="'+x.id+'"><i style="background:'+x.c+'"></i><b>'+esc(x.name)+'</b><span>'+esc(x.k.slice(0,4).map(nm).join(', '))+(x.k.length>4?' and '+(x.k.length-4)+' more':'')+'</span></button>').join('')
        +'<button type="button" data-k="all"><i style="background:#ff4fa3"></i><b>Everything</b><span>'+X.sites.length+' places</span></button>';
    }
    if(wasHome===true&&!h&&map)setTimeout(()=>{try{map.invalidateSize();drawPins()}catch(e){}},90);
    wasHome=h;
  }
  function chips(){
    document.getElementById('xchips').innerHTML='<button type="button" data-k="home" aria-pressed="false">All kinds</button><button type="button" data-k="all" aria-pressed="'+(kind==='all')+'">Everything ('+X.sites.length+')</button>'+Object.keys(kinds).filter(k=>k!=='onwater').map(k=>'<button type="button" data-k="'+k+'" aria-pressed="'+(kind===k)+'"><i style="background:'+col(k)+'"></i>'+esc(kinds[k])+' ('+X.sites.filter(s=>s.kind===k||(s.also||[]).indexOf(k)>-1).length+')</button>').join('')+'<button type="button" data-k="bnt" aria-pressed="'+(kind==='bnt')+'"><i style="background:#fff"></i>National Trust ('+X.sites.filter(s=>s.bnt).length+')</button>';
  }
  function cards(){
    homeView();
    const list=me?shown().slice().sort((a,b)=>far(a)-far(b)):shown();
    document.getElementById('xcards').innerHTML=list.length?list.map(s=>{const c=cls(s);return '<button type="button" class="xcard '+c+'" data-id="'+esc(s.id)+'"><span class="k"><i style="background:'+col(s.kind)+'"></i>'+esc(kinds[s.kind]||s.kind)+', '+esc(s.parish)+'</span><span class="n">'+esc(s.name)+'</span><span class="a">'+esc(s.kids)+'</span><span class="go">'+(s.kind==='turtle'?'Logged ✓':seen.has(s.id)?(s.kind==='art'?'Found ✓':'Been here ✓'):goWord[c])+(hasPhoto.has(s.id)?', photo ✓':'')+(me&&far(s)!==Infinity?', '+farText(far(s)):'')+'</span></button>'}).join(''):'<p class="xlead">Nothing matches that. Try a parish, or clear the box.</p>';
  }
  function drawPins(){
    if(!map)return;
    layer.clearLayers(); pins={};
    const list=shown().filter(s=>s.lat&&s.lon&&s.id!=='invader-hunt');
    for(const s of list){
      const m=L.circleMarker([s.lat,s.lon],{radius:9,color:seen.has(s.id)?'#ffffff':'#170f3a',weight:seen.has(s.id)?3.5:2,fillColor:col(s.kind),fillOpacity:1});
      m.bindTooltip(s.name,{direction:'top',offset:[0,-8],className:'xtip'}); m.on('click',()=>open(s.id)); m.addTo(layer); pins[s.id]=m;
    }
    document.getElementById('xmaphint').textContent=list.length+' on the map. Tap a pin.';
    drawMe();
  }
  function prog(){
    const pool=X.sites.filter(s=>s.id!=='invader-hunt'&&(kind==='all'||s.kind===kind||(s.also||[]).indexOf(kind)>-1||(kind==='bnt'&&s.bnt))), n=pool.filter(s=>seen.has(s.id)).length;
    if(kind!=='turtle')placing=false; let t=kind==='turtle'?(placing?'Tap the map at the spot where you saw the turtle.':'You have logged '+pool.length+' turtle sighting'+(pool.length===1?'':'s')+' on this device.'):kind==='art'?'Mosaics found: '+n+' of '+MOSAICS+'. Only '+pool.filter(s=>!s.mine).length+' have been named publicly, so add the others as you find them.':'You have been to '+n+' of '+pool.length+(kind==='all'?' places':kind==='bnt'?' National Trust places':' '+(kinds[kind]||'').toLowerCase())+'.';
    document.getElementById('xprog').innerHTML='<div class="bar"><i style="width:'+(kind==='turtle'?100:100*n/(kind==='art'?MOSAICS:Math.max(1,pool.length))).toFixed(0)+'%"></i></div><span>'+esc(t)+'</span>'+(kind==='art'?'<button type="button" id="xadd">Tag a mosaic: photo and pin</button>':kind==='turtle'?(placing?'<button type="button" id="xhere">Use where I am now</button><button type="button" id="xcancel">Cancel</button>':'<button type="button" id="xadd">Log a turtle sighting</button>'):'');
  }
  // Badges: sets to finish. Counted from the places ticked, mosaics tagged, turtles logged and species seen.
  function badges(){
    const cnt=f=>X.sites.filter(s=>s.id!=='invader-hunt'&&f(s)&&seen.has(s.id)).length, sp=[...seen].filter(k=>String(k).startsWith('sp-')).length;
    const B=[['Explorer',cnt(s=>true),25],['Fort finder',cnt(s=>s.kind==='fort'),10],['Beach hopper',cnt(s=>s.kind==='beach'),10],['Mosaic hunter',cnt(s=>s.kind==='art'),10],['Trust regular',cnt(s=>s.bnt),10],['Trail walker',cnt(s=>s.kind==='trail'),5],['Wreck diver',cnt(s=>s.kind==='wreck'),3],['Naturalist',sp,10],['Turtle spotter',X.sites.filter(s=>s.kind==='turtle').length,3]];
    document.getElementById('xbadges').innerHTML=B.map(b=>{const done=b[1]>=b[2];return '<div class="xbadge'+(done?' on':'')+'" title="'+b[0]+'"><b>'+b[0]+'</b><span>'+(done?'Earned ✓':Math.min(b[1],b[2])+' of '+b[2])+'</span><i style="width:'+Math.min(100,100*b[1]/b[2]).toFixed(0)+'%"></i></div>'}).join('');
    return B;
  }
  // Half-day routes: outings made of places already in the guide, listed in explore.json under routes.
  const ROUTES=(X.routes||[]).map(r=>Object.assign({},r,{sites:(r.stops||[]).map(id=>X.sites.find(s=>s.id===id)).filter(s=>s&&s.lat&&s.lon)})).filter(r=>r.sites.length>=2);
  const gap=(a,b)=>{const R=6371,q=Math.PI/180,u=Math.sin((b.lat-a.lat)*q/2),v=Math.sin((b.lon-a.lon)*q/2),h=u*u+Math.cos(a.lat*q)*Math.cos(b.lat*q)*v*v;return 2*R*Math.asin(Math.sqrt(h))};
  const gapText=d=>d<1?Math.max(10,Math.round(d*100)*10)+' m':d.toFixed(1)+' km';
  let routeLine=null;
  function routes(){
    const box=document.getElementById('xroutes'); if(!box)return; if(!ROUTES.length){box.innerHTML='';return}
    box.innerHTML='<h3>Half-day routes</h3><div class="xrrow">'+ROUTES.map(r=>{const n=r.sites.filter(s=>seen.has(s.id)).length;return '<button type="button" class="xroute" data-r="'+esc(r.id)+'"><b>'+esc(r.name)+'</b><span>'+(r.story?'Story walk. ':'')+r.sites.length+' stops. '+esc(r.allow||'')+'</span><span>'+esc(r.how||'')+'</span><span class="p">'+(n===r.sites.length?'Done ✓':n?n+' of '+r.sites.length+' visited':'Not started')+'</span></button>'}).join('')+'</div>';
  }
  function openRoute(id){
    const r=ROUTES.find(x=>x.id===id); if(!r)return;
    const dlg=document.getElementById('xdlg'), sh=document.getElementById('xsheet'), st=r.sites;
    const total=st.slice(1).reduce((t,s,i)=>t+gap(st[i],s),0), pt=s=>s.lat+','+s.lon;
    const gm='https://www.google.com/maps/dir/?api=1&amp;destination='+encodeURIComponent(pt(st[st.length-1]))+(st.length>1?'&amp;waypoints='+encodeURIComponent(st.slice(0,-1).map(pt).join('|')):'')+'&amp;travelmode='+(String(r.how||'').indexOf('foot')>=0?'walking':'driving');
    const tale=r.story&&X.sites.find(s=>s.id===r.story);
    sh.innerHTML='<div class="top"><span class="k">'+(tale?'Story walk':'Half-day route')+'</span><h2>'+esc(r.name)+'</h2><span class="era">'+esc(r.allow||'')+'. '+esc(r.how||'')+'.</span></div>'
      +'<div class="body"><p>'+esc(r.blurb||'')+'</p><ol class="xstops">'+st.map((s,i)=>'<li data-id="'+esc(s.id)+'" class="'+(seen.has(s.id)?'done':'')+'"><div><b>'+esc(s.name)+'</b><span>'+esc(kinds[s.kind]||s.kind)+(i?', '+gapText(gap(st[i-1],s))+' from the last stop':', the start')+'</span></div></li>').join('')+'</ol>'
      +'<p class="src">About '+gapText(total)+' between the stops in a straight line, so the real walk or ride is longer. Pins are approximate. Tap a stop for its story.</p>'
      +'<div class="acts"><a href="'+gm+'" target="_blank" rel="noopener">Open the route in Google Maps</a>'+(tale?'<button type="button" id="xrtale">Read the story</button>':'')+(map?'<button type="button" id="xrmap">Show it on the map</button>':'')+(canSay?'<button type="button" id="xsay">Read it to me</button>':'')+'<button type="button" id="xclose">Close</button></div></div>';
    try{dlg.showModal()}catch(x){dlg.setAttribute('open','')}
    dlg.scrollTop=0; hush();
    document.getElementById('xclose').onclick=()=>dlg.close();
    const tl=document.getElementById('xrtale'); if(tl)tl.onclick=()=>open(r.story);
    sh.querySelector('.xstops').onclick=e=>{const li=e.target.closest('li[data-id]');if(li)open(li.dataset.id)};
    const sy=document.getElementById('xsay'); if(sy)sy.onclick=()=>say(sy,[r.name+'.',(r.allow||'')+'. '+(r.how||'')+'.',r.blurb,'The stops, in order: '+st.map(s=>s.name).join('. ')+'.']);
    const mb=document.getElementById('xrmap'); if(mb)mb.onclick=()=>{if(routeLine)map.removeLayer(routeLine);routeLine=L.polyline(st.map(s=>[s.lat,s.lon]),{color:'#ff4fa3',weight:5,opacity:0.9,dashArray:'2 10',lineCap:'round'}).addTo(map);kind='all';q='';document.getElementById('xfind').value='';refresh();map.fitBounds(routeLine.getBounds().pad(0.25));dlg.close();document.getElementById('xmap').scrollIntoView({behavior:'smooth',block:'center'})};
  }
  function refresh(){chips();prog();cards();drawPins();badges();routes()}
  // One place to go today, picked for the weather, shown on the Today tab. Changes each day.
  window.hubSuggest=function(mood){
    const c=document.getElementById('td-go'); if(!c)return;
    const wet=mood==='rain', dayNo=Math.floor(Date.now()/86400000);
    const indoor=['park-bamz','park-crystal-caves','bnt-globe','bnt-verdmont','bnt-samaritans-lodge','bnt-the-keep','park-botanical-gardens'];
    const pool=wet?X.sites.filter(s=>indoor.includes(s.id)):X.sites.filter(s=>!s.mine&&cls(s)==='ok'&&['fort','beach','park','trail'].includes(s.kind)&&!seen.has(s.id));
    const list=pool.length?pool:X.sites.filter(s=>cls(s)==='ok'); if(!list.length)return;
    const s=list[dayNo%list.length], n=X.sites.filter(x=>seen.has(x.id)).length;
    c.hidden=false; c.innerHTML='<h3>'+(wet?'Somewhere dry to go':'Somewhere to go')+'</h3><p><b>'+esc(s.name)+'</b>, '+esc(s.parish)+'</p><p class="tmuted">'+esc(s.kids)+'</p><p class="tmuted">You have been to '+n+' of '+X.sites.filter(x=>x.id!=='invader-hunt').length+' places.</p><button type="button" id="tdopen">Its story</button><button type="button" data-go="explore">Explore the map</button>';
    document.getElementById('tdopen').onclick=()=>{go('explore');open(s.id)};
  };
  // Dropping your own pin. A mosaic is tagged with a photo first; a turtle sighting is logged straight away (a photo
  // can be added afterwards from its sheet). Both are kept on this device.
  function logTurtle(lat,lon){
    const day=new Date().toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'}), n=mine.filter(m=>m.kind==='turtle').length+1;
    const s={id:'mine-'+Date.now(),kind:'turtle',name:'Turtle sighting '+n,parish:'Seen by you',lat:+lat.toFixed(5),lon:+lon.toFixed(5),approx:false,mine:true,era:'Logged '+day+', '+new Date().toLocaleTimeString('en-GB',{hour:'numeric',minute:'2-digit'}),access:'',kids:'A turtle you saw and logged yourself.',see:'',story:'A sighting you logged. Rename it with what you saw, such as a green turtle near the seagrass, and add a photo if you got one.',links:[]};
    placing=false; mine.push(s); save('hub-my-finds',mine); X.sites.push(s); seen.add(s.id); save('hub-seen',[...seen]);
    refresh(); open(s.id);
  }
  async function addFind(what,here){
    const turtle=what==='turtle', tell=t=>{const b=document.getElementById('xadd')||document.getElementById('xhere');if(b)b.textContent=t};
    if(turtle&&live&&!here){placing=true; refresh(); const mb=document.getElementById('xmap'); if(mb&&mb.scrollIntoView)mb.scrollIntoView({block:'center'}); const h=document.getElementById('xmaphint'); if(h)h.textContent='Tap the map where you saw the turtle'; return}
    if(!navigator.geolocation){tell('This device cannot share its location');return}
    let blob=null;
    if(!turtle){const file=await pick(); if(!file){return}
      try{blob=await shrink(file)}catch(e){tell('That file is not a picture. Tap to try again');return}}
    tell((turtle?'':'Photo taken. ')+'Finding where you are...');
    navigator.geolocation.getCurrentPosition(async p=>{
      const day=new Date().toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'}), n=mine.filter(m=>m.kind===(turtle?'turtle':'art')).length+1;
      if(turtle){logTurtle(p.coords.latitude,p.coords.longitude);return}
      const s={id:'mine-'+Date.now(),kind:'art',name:'My find '+n,parish:'Tagged by you',lat:+p.coords.latitude.toFixed(5),lon:+p.coords.longitude.toFixed(5),approx:false,mine:true,era:'Tagged '+day,access:'',kids:'A mosaic you found, photographed and pinned yourself.',see:'',story:'You tagged this one where you were standing.',links:[]};
      mine.push(s); save('hub-my-finds',mine); X.sites.push(s); seen.add(s.id); save('hub-seen',[...seen]);
      if(blob){try{await putPhoto(s.id,blob)}catch(e){}}
      refresh(); open(s.id);
    },()=>tell('Could not get your location. Allow location for this page and tap again.'),{enableHighAccuracy:true,timeout:15000});
  }
  // The story sheet. History sits here in full: who built it, who came, what is found only here, odd facts.
  document.addEventListener('hub-open',e=>{go('explore');open(e.detail)});  // other tabs ask for a place this way
  function open(id){
    const s=X.sites.find(x=>x.id===id);if(!s)return;
    if(window.hubUsed)window.hubUsed('place',s.id,s.name);
    const dlg=document.getElementById('xdlg'), sh=document.getElementById('xsheet');
    const part=(h,v)=>v?'<div><h3>'+h+'</h3>'+(Array.isArray(v)?'<ul>'+v.map(t=>'<li>'+esc(t)+'</li>').join('')+'</ul>':'<p>'+esc(v)+'</p>')+'</div>':'';
    sh.innerHTML='<div class="top"><span class="k">'+esc(kinds[s.kind]||s.kind)+', '+esc(s.parish)+(s.bnt?', Bermuda National Trust':'')+'</span><h2>'+esc(s.name)+'</h2><span class="era">'+esc(s.era)+'</span></div>'
      +'<div class="body">'+xpics(s)+'<div class="xphoto" id="xphoto" hidden></div><p>'+esc(s.story)+'</p><div class="facts">'+part('What went wrong',s.cause)+part('Lives lost',s.lost)+part('Camping',s.camp)+part('Who built it',s.built)+part('Who has been here',s.visitors)+part('Only here',s.unique)+part('Good to know',s.tidbits)+part('The walk',s.walk)+part('Look for',s.see)+part('With children',s.kids)+part('Getting there',s.access)+(s.sections||[]).map(z=>part(esc(z[0]),z[1])).join('')+'</div>'
      +((s.wiki||[]).length?'<div class="acts"><button type="button" id="xdive">Deep dive: the full history</button></div><div class="xdeep" id="xdeep" hidden></div>':'')
      +(s.mine?'<label class="xname">Name it <input id="xname" type="text" maxlength="60" value="'+esc(s.name)+'"></label>':'')
      +(s.id==='invader-hunt'?'':'<div class="acts">'+(s.kind==='turtle'?'':'<button type="button" id="xseen" class="'+(seen.has(s.id)?'on':'')+'">'+(seen.has(s.id)?(s.kind==='art'?'Found ✓ (tap to undo)':'Been here ✓ (tap to undo)'):(s.kind==='art'?'I found it':'I have been here'))+'</button>')+'<button type="button" id="xpic">'+(hasPhoto.has(s.id)?'Change my photo':(s.kind==='art'?'Tag it with a photo':'Add my photo'))+'</button>'+(hasPhoto.has(s.id)?'<button type="button" id="xpicdel">Remove photo</button>':'')+(s.mine?'<button type="button" id="xdrop">Remove this pin</button>':'')+'</div>')
      +'<div class="acts">'+(s.kind==='turtle'?'':'<a href="https://www.google.com/maps/dir/?api=1&amp;destination='+encodeURIComponent(s.lat+','+s.lon)+'" target="_blank" rel="noopener">Directions'+(s.approx?' (pin is approximate)':'')+'</a>')+(canSay?'<button type="button" id="xsay">Read it to me</button>':'')+(s.mine||s.kind==='turtle'?'':'<button type="button" id="xshare">Share</button>')+'<button type="button" id="xclose">Close</button></div>'
      +((s.links||[]).length?'<p class="src">Sources: '+s.links.map(l=>'<a href="'+esc(l[1])+'" target="_blank" rel="noopener">'+esc(l[0])+'</a>').join(', ')+'</p>':'')+'</div>';
    try{dlg.showModal()}catch(x){dlg.setAttribute('open','')}
    dlg.scrollTop=0;
    document.getElementById('xclose').onclick=()=>dlg.close();
    {const sb=document.getElementById('xshare'); if(sb)sb.onclick=()=>window.hubShare(sb,s.name,s.name+(s.parish?', '+s.parish:'')+', on De Rock','https://mkatzsch.github.io/bermuda-hub/s/p-'+encodeURIComponent(s.id)+'.html')}
    hush(); const sy=document.getElementById('xsay'); if(sy)sy.onclick=()=>{const flat=v=>Array.isArray(v)?v.join('. '):v;say(sy,[s.name+'.',s.era?s.era+'.':'',s.story,s.built&&'Who built it. '+flat(s.built),s.visitors&&'Who has been here. '+flat(s.visitors),s.unique&&'Only here. '+flat(s.unique),s.tidbits&&'Good to know. '+flat(s.tidbits),s.walk&&'The walk. '+flat(s.walk),s.see&&'Look for. '+flat(s.see),s.kids&&'With children. '+flat(s.kids),s.access&&'Getting there. '+flat(s.access)])};
    const dv=document.getElementById('xdive'); if(dv)dv.onclick=()=>dive(s);
    if(hasPhoto.has(id))getPhoto(id).then(b=>{const ph=document.getElementById('xphoto');if(b&&ph){ph.innerHTML='<img alt="Your photo of '+esc(s.name)+'" src="'+URL.createObjectURL(b)+'">';ph.hidden=false}}).catch(()=>{});
    const pc=document.getElementById('xpic'); if(pc)pc.onclick=async()=>{const f=await pick();if(!f)return;try{await putPhoto(id,await shrink(f));if(s.kind==='art'&&!seen.has(id)){seen.add(id);save('hub-seen',[...seen])}refresh();open(id)}catch(e){pc.textContent='That did not work. Tap to try again'}};
    const pd=document.getElementById('xpicdel'); if(pd)pd.onclick=async()=>{try{await delPhoto(id)}catch(e){}refresh();open(id)};
    const sb=document.getElementById('xseen'); if(sb)sb.onclick=()=>{if(seen.has(id))seen.delete(id);else{seen.add(id);if(window.hubBuzz)window.hubBuzz(18)}save('hub-seen',[...seen]);refresh();open(id)};
    const nm=document.getElementById('xname'); if(nm)nm.onchange=()=>{s.name=nm.value.trim()||s.name;save('hub-my-finds',mine);refresh()};
    const dr=document.getElementById('xdrop'); if(dr)dr.onclick=()=>{delPhoto(id).catch(()=>{});mine=mine.filter(m=>m.id!==id);save('hub-my-finds',mine);X.sites=X.sites.filter(m=>m.id!==id);seen.delete(id);save('hub-seen',[...seen]);dlg.close();refresh()};
    if(map&&pins[id])map.panTo(pins[id].getLatLng());
  }
  // Deep dive: the full encyclopedia article (or articles) for the place, fetched from Wikipedia when asked for and
  // laid out here on the page. Reference lists and link sections are left out. Needs a connection.
  const SKIP=['references','external links','see also','notes','bibliography','further reading','sources','citations','footnotes','gallery'];
  async function dive(s){
    const box=document.getElementById('xdeep'), btn=document.getElementById('xdive'); if(!box)return;
    if(!live){box.hidden=false;btn.hidden=true;box.innerHTML='<p class="src">The deep dive fetches the full article, which this copy of De Rock is not allowed to do. It works on the website: <a href="https://mkatzsch.github.io/bermuda-hub/#explore" target="_blank" rel="noopener" style="color:#2af0d9">mkatzsch.github.io/bermuda-hub</a></p>';return}
    box.hidden=false; btn.disabled=true; btn.textContent='Fetching the history...';
    let out='';
    for(const title of s.wiki){
      try{
        const j=await fetch('https://en.wikipedia.org/w/api.php?action=query&format=json&origin=*&redirects=1&prop=extracts&explaintext=1&exsectionformat=wiki&titles='+encodeURIComponent(title)).then(r=>r.json());
        const pg=Object.values((j.query&&j.query.pages)||{})[0]; if(!pg||!pg.extract)continue;
        let skip=false, body='';
        for(const raw of pg.extract.split(String.fromCharCode(10))){
          const line=raw.trim(); if(!line)continue;
          if(line.startsWith('==')&&line.endsWith('==')){
            const lvl=line.length-line.replace(new RegExp('^=+'),'').length, name=line.split('=').join('').trim();
            if(lvl===2)skip=SKIP.includes(name.toLowerCase());
            if(!skip)body+=(lvl===2?'<h4>':'<h5>')+esc(name)+(lvl===2?'</h4>':'</h5>');
          }else if(!skip)body+='<p>'+esc(line)+'</p>';
        }
        out+='<section><h3>'+esc(pg.title)+'</h3>'+body+'<p class="src">From Wikipedia, the free encyclopedia, shared under the CC BY-SA licence. <a href="https://en.wikipedia.org/wiki/'+encodeURIComponent(pg.title.split(' ').join('_'))+'" target="_blank" rel="noopener">Original article</a></p></section>';
      }catch(e){}
    }
    // A button that stays in view while the article scrolls: it folds the deep dive away and returns to the summary.
    const fold=()=>{box.hidden=true;box.innerHTML='';btn.hidden=false;btn.disabled=false;btn.textContent='Deep dive: the full history';document.getElementById('xdlg').scrollTop=0};
    if(out){box.innerHTML='<button type="button" class="xdtop" id="xdtop">Back to the summary</button>'+(s.wiki_general?'<p class="src">This place has no article of its own yet, so this is the history of the area around it.</p>':'')+out;btn.hidden=true;document.getElementById('xdtop').onclick=fold;}
    else{box.hidden=true;btn.disabled=false;btn.textContent='Could not fetch it. Check your connection and tap again';}
  }
  chips(); prog(); cards(); badges(); routes(); window.hubSuggest(document.body.dataset.mood||'');
  ptx('readonly',st=>st.getAllKeys()).then(ks=>{(ks||[]).forEach(k=>hasPhoto.add(k));if(hasPhoto.size)cards()}).catch(()=>{});
  document.getElementById('xchips').addEventListener('click',e=>{const c=e.target.closest('button[data-k]');if(c){if(c.dataset.k==='home'){kind='all';all=false}else{kind=c.dataset.k;all=kind==='all'}refresh()}});
  document.getElementById('xkinds').addEventListener('click',e=>{const g=e.target.closest('button[data-g]');if(g){grp=g.dataset.g||null;if(grp)try{if(window.hubCount)window.hubCount('xgroup',grp)}catch(z){}homeView();window.scrollTo(0,0);return}
    const c=e.target.closest('button[data-k]');if(c){if(c.dataset.isle)try{if(window.hubCount)window.hubCount('xgroup','island')}catch(z){}kind=c.dataset.k;all=kind==='all';refresh();window.scrollTo(0,0)}});
  document.getElementById('xcards').addEventListener('click',e=>{const c=e.target.closest('.xcard');if(c)open(c.dataset.id)});
  document.getElementById('xprog').addEventListener('click',e=>{if(e.target.id==='xadd')addFind(kind==='turtle'?'turtle':'art');else if(e.target.id==='xhere')addFind('turtle',true);else if(e.target.id==='xcancel'){placing=false;refresh()}});
  document.getElementById('xfind').addEventListener('input',e=>{q=e.target.value.trim().toLowerCase();cards();drawPins()});
  document.body.appendChild(document.getElementById('xdlg'));
  window.hubOpenPlace=open;
  document.getElementById('xdlg').addEventListener('click',e=>{if(e.target.id==='xdlg'||e.target.id==='xx')document.getElementById('xdlg').close()});
  document.getElementById('xdlg').addEventListener('error',e=>{const f=e.target&&e.target.closest?e.target.closest('.xweb'):null;if(f)f.remove()},true);
  document.getElementById('xdlg').addEventListener('error',e=>{const f=e.target&&e.target.closest?e.target.closest('.xown'):null;if(f){if(f.nextElementSibling&&f.nextElementSibling.className==='src')f.nextElementSibling.remove();f.remove()}},true);
  document.getElementById('xdlg').addEventListener('close',hush);
  document.getElementById('xdlg').addEventListener('close',()=>document.querySelectorAll('#xdlg video').forEach(v=>{try{v.pause()}catch(e){}}));
  document.getElementById('xroutes').addEventListener('click',e=>{const b=e.target.closest('.xroute');if(b)openRoute(b.dataset.r)});
  const nb=document.getElementById('xnear'); if(nb)nb.addEventListener('click',()=>{
    if(me){me=null;nb.setAttribute('aria-pressed','false');nb.textContent='Near me';cards();drawMe();return}
    nb.textContent='Finding you...';
    navigator.geolocation.getCurrentPosition(p=>{me={lat:p.coords.latitude,lon:p.coords.longitude};nb.setAttribute('aria-pressed','true');nb.textContent=inBda()?'Nearest first ✓':'Not in Bermuda ✓';cards();drawMe();if(map&&inBda())map.setView([me.lat,me.lon],Math.max(map.getZoom(),14))},
      ()=>{nb.textContent='Location is off';setTimeout(()=>{if(!me)nb.textContent='Near me'},4000)},{enableHighAccuracy:true,timeout:15000,maximumAge:60000});
  });
  // ---- Field guide: what is being seen in Bermuda, by group and by month, straight from iNaturalist's public
  // records for the island (place 8638). Only confirmed ("research grade") sightings count. Needs a connection.
  const INAT='https://api.inaturalist.org/v1/', BDA=8638;
  const GROUPS=[['Aves','Birds'],['Actinopterygii','Fish'],['Mammalia','Mammals and whales'],['Reptilia,Amphibia','Lizards, turtles and frogs'],['Mollusca','Snails and shells'],['Insecta,Arachnida','Insects and spiders'],['Plantae','Plants, trees and flowers'],['Animalia','Corals and other sea life'],['Fungi','Fungi']];
  const ORIGIN=[['all','Everything'],['endemic','Only in Bermuda'],['native','Native'],['introduced','Introduced']];
  const MEANS={endemic:'Only in Bermuda',native:'Native',introduced:'Introduced'};
  const monthNo=+new Date().toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}).slice(5,7), monthName=new Date().toLocaleDateString('en-GB',{timeZone:'Atlantic/Bermuda',month:'long'});
  let gGroup='Aves', gWhen='month', gOrigin='all', gList=[], gTok=0; const gCache={};
  // The saved copy made by the morning run (guide-data). When it is there the guide never goes online, so it
  // opens at once and works in the artifact. Without it the guide falls back to asking iNaturalist live.
  const FG=(()=>{try{return JSON.parse(document.getElementById('guide-data').textContent)}catch(e){return null}})();
  const baked=!!(FG&&FG.sp&&FG.groups&&Object.keys(FG.sp).length);
  const gMonth=baked?['January','February','March','April','May','June','July','August','September','October','November','December'][FG.month-1]:monthName;
  const gCard=(t,ph,count)=>{const em=MEANS[t.preferred_establishment_means]||'';return '<button type="button" class="gcard" data-t="'+t.id+'">'+(ph?'<img loading="lazy" alt="" src="'+esc(ph)+'">':'<span class="noimg">No shared photo</span>')+'<span class="n">'+esc(t.preferred_common_name||t.name)+'</span><span class="sci">'+esc(t.name)+'</span>'+(em?'<span class="em '+esc(t.preferred_establishment_means)+'">'+em+'</span>':'')+'<span class="c">'+count+' sighting'+(count===1?'':'s')+(seen.has('sp-'+t.id)?', seen by you ✓':'')+'</span></button>'};
  const gget=async u=>{if(!gCache[u])gCache[u]=await fetch(u).then(r=>{if(!r.ok)throw new Error('http');return r.json()});return gCache[u]};
  function gChips(){
    document.getElementById('gchips').innerHTML=GROUPS.map(g=>'<button type="button" data-g="'+g[0]+'" aria-pressed="'+(gGroup===g[0])+'">'+g[1]+'</button>').join('');
    document.getElementById('gopts').innerHTML='<button type="button" data-w="month" aria-pressed="'+(gWhen==='month')+'">Seen in '+gMonth+'</button><button type="button" data-w="year" aria-pressed="'+(gWhen==='year')+'">All year</button>'+ORIGIN.map(o=>'<button type="button" data-o="'+o[0]+'" aria-pressed="'+(gOrigin===o[0])+'">'+o[1]+'</button>').join('');
  }
  async function gLoad(){
    const mine=++gTok, box=document.getElementById('gcards'); gChips();
    if(baked){
      const G=FG.groups[gGroup]||{}, src=(gOrigin!=='all'&&gWhen==='year')?(G[gOrigin]||[]):(gWhen==='month'?(G.month||[]):(G.year||[]));
      const rows=src.filter(r=>{const s=FG.sp[r[0]];return s&&(gOrigin==='all'||(s.o||[]).indexOf(gOrigin)>=0)});
      gList=rows.map(r=>{const s=FG.sp[r[0]];return {count:r[1],sp:s,taxon:{id:r[0],name:s.s,preferred_common_name:s.n,preferred_establishment_means:s.em||''}}});
      const total=gOrigin==='all'?((gWhen==='month'?G.month_total:G.year_total)||rows.length):rows.length;
      const saved=new Date(FG.updated+'T12:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'short'});
      document.getElementById('gprog').innerHTML='<span>'+total+' kinds recorded'+(gWhen==='month'?' in '+gMonth+' over the years':'')+(total>rows.length?', the '+rows.length+' most seen shown':', most seen first')+'. You have ticked '+[...seen].filter(k=>String(k).startsWith('sp-')).length+' species in all. Saved '+esc(saved)+'.</span>';
      // A month view can hide the stars of a group (no whales in November): name what the rest of the year holds.
      if(gWhen==='month'&&gOrigin==='all'){const have=new Set(rows.map(r=>r[0])), rest=(G.year||[]).filter(r=>!have.has(r[0])&&FG.sp[r[0]]);
        const SEASON={Mammalia:'Humpback whales pass Bermuda on their way north in March and April. That is the time to look for them, from the south shore cliffs or a whale watching boat.'};
        if(rest.length)document.getElementById('gprog').innerHTML+='<span style="display:block;margin-top:8px">Not recorded in '+gMonth+', but seen in other months: <b>'+rest.slice(0,6).map(r=>esc(FG.sp[r[0]].n)).join(', ')+'</b>'+(rest.length>6?' and '+(rest.length-6)+' more':'')+'. '+(SEASON[gGroup]?esc(SEASON[gGroup])+' ':'')+'<button type="button" data-w="year" style="background:none;border:0;color:#2af0d9;font:inherit;font-weight:700;padding:6px 0;cursor:pointer">Show all year</button></span>';}
      box.innerHTML=gList.length?gList.map(r=>gCard(r.taxon,r.sp.ph?'guide/'+r.taxon.id+'.jpg':'',r.count)).join(''):'<p class="xlead">Nothing recorded for that choice. Try All year or Everything.</p>';
      return}
    if(!live){document.getElementById('gprog').innerHTML='';box.innerHTML='<p class="xlead">The Field guide loads live sightings, which this copy of De Rock is not allowed to fetch. It works on the website: <a href="https://mkatzsch.github.io/bermuda-hub/#explore" target="_blank" rel="noopener" style="color:#2af0d9">mkatzsch.github.io/bermuda-hub</a></p>';return}
    box.innerHTML='<p class="xlead">Looking up the sightings...</p>';
    try{
      const j=await gget(INAT+'observations/species_counts?place_id='+BDA+'&preferred_place_id='+BDA+'&locale=en&quality_grade=research&per_page=48&iconic_taxa='+gGroup+(gWhen==='month'?'&month='+monthNo:'')+(gOrigin!=='all'?'&'+gOrigin+'=true':''));
      if(mine!==gTok)return;
      gList=j.results||[];
      const n=gList.filter(r=>seen.has('sp-'+r.taxon.id)).length;
      document.getElementById('gprog').innerHTML='<span>'+(j.total_results||0)+' kinds recorded'+(gWhen==='month'?' in '+monthName+' over the years':'')+', most seen first. You have ticked '+[...seen].filter(k=>String(k).startsWith('sp-')).length+' species in all.</span>';
      box.innerHTML=gList.length?gList.map(r=>{const t=r.taxon, ph=t.default_photo&&t.default_photo.license_code?t.default_photo.medium_url:'', em=MEANS[t.preferred_establishment_means]||'';
        return '<button type="button" class="gcard" data-t="'+t.id+'">'+(ph?'<img loading="lazy" alt="" src="'+esc(ph)+'">':'<span class="noimg">No shared photo</span>')+'<span class="n">'+esc(t.preferred_common_name||t.name)+'</span><span class="sci">'+esc(t.name)+'</span>'+(em?'<span class="em '+esc(t.preferred_establishment_means)+'">'+em+'</span>':'')+'<span class="c">'+r.count+' sighting'+(r.count===1?'':'s')+(seen.has('sp-'+t.id)?', seen by you ✓':'')+'</span></button>'}).join(''):'<p class="xlead">Nothing recorded for that choice. Try All year or Everything.</p>';
    }catch(e){if(mine===gTok)box.innerHTML='<p class="xlead">Could not reach iNaturalist. Check your connection and tap a group again.</p>';}
  }
  async function gOpen(id){
    const r=gList.find(x=>String(x.taxon.id)===String(id)); if(!r)return;
    const t=r.taxon, dlg=document.getElementById('xdlg'), sh=document.getElementById('xsheet'), key='sp-'+t.id, em=MEANS[t.preferred_establishment_means]||'';
    const ph=r.sp?(r.sp.ph?{medium_url:'guide/'+t.id+'.jpg',attribution:r.sp.at}:null):(t.default_photo&&t.default_photo.license_code?t.default_photo:null);
    const wtitle=r.sp?(r.sp.w||''):t.wikipedia_url?decodeURIComponent(t.wikipedia_url.slice(t.wikipedia_url.lastIndexOf('/')+1)).split('_').join(' '):'';
    sh.innerHTML='<div class="top"><span class="k">'+esc((GROUPS.find(g=>g[0]===gGroup)||['',''])[1])+(em?', '+em:'')+'</span><h2>'+esc(t.preferred_common_name||t.name)+'</h2><span class="era"><i>'+esc(t.name)+'</i></span></div>'
      +'<div class="body">'+((r.sp&&r.sp.own)||[]).map(o=>'<div class="xphoto xown">'+(o.v?'<video controls muted loop playsinline preload="none"'+(o.p?' poster="'+esc(o.p)+'"':'')+(o.w&&o.h?' style="aspect-ratio:'+(+o.w)+'/'+(+o.h)+'"':'')+' src="'+esc(o.u)+'"></video>':'<img alt="'+esc(o.cap||'')+'" src="'+esc(o.u)+'">')+'</div><p class="src">'+(o.cap?esc(o.cap)+'. ':'')+(o.v?'Video':'Photo')+': De Rock</p>').join('')
      +(ph?'<div class="xphoto"><img alt="'+esc(t.preferred_common_name||t.name)+'" src="'+esc(ph.medium_url)+'"></div><p class="src">Photo '+esc(ph.attribution||'')+'</p>':'')
      +'<p id="gsum">Loading its description...</p><div class="facts"><div><h3>Seen in Bermuda</h3><p>'+r.count+' confirmed sighting'+(r.count===1?'':'s')+(gWhen==='month'?' in '+gMonth+' over the years':' on record')+'.</p></div><div id="glast"></div></div>'
      +(wtitle?'<div class="acts"><button type="button" id="xdive">Deep dive: the full article</button></div><div class="xdeep" id="xdeep" hidden></div>':'')
      +'<div class="acts"><button type="button" id="xseen" class="'+(seen.has(key)?'on':'')+'">'+(seen.has(key)?'Seen it ✓ (tap to undo)':'I have seen one')+'</button>'+(canSay&&r.sp?'<button type="button" id="xsay">Read it to me</button>':'')+'<button type="button" id="xclose">Close</button></div></div>';
    try{dlg.showModal()}catch(x){dlg.setAttribute('open','')}
    dlg.scrollTop=0;
    document.getElementById('xclose').onclick=()=>dlg.close();
    document.getElementById('xseen').onclick=()=>{if(seen.has(key))seen.delete(key);else seen.add(key);save('hub-seen',[...seen]);gLoad().then(()=>gOpen(id))};
    hush(); const gsy=document.getElementById('xsay'); if(gsy)gsy.onclick=()=>say(gsy,[(t.preferred_common_name||t.name)+'.',em?em+'.':'',r.sp.sum,r.sp.cs?'Conservation status: '+r.sp.cs+'.':'']);
    const dv=document.getElementById('xdive'); if(dv)dv.onclick=()=>dive({wiki:[wtitle]});
    if(r.sp){const el2=document.getElementById('gsum'), g=document.getElementById('glast'), obs=r.sp.last||[];
      el2.textContent=r.sp.sum||'No summary is available for this one yet.';
      if(r.sp.cs){const d=document.createElement('p');d.className='src';d.textContent='Conservation status: '+r.sp.cs+'.';el2.after(d);}
      if(obs.length)g.innerHTML='<h3>Latest sightings</h3><ul>'+obs.map(o=>'<li>'+esc(new Date(o[0]+'T12:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'}))+(o[1]?', '+esc(o[1]):'')+'</li>').join('')+'</ul>';
      return}
    gget(INAT+'taxa/'+t.id+'?locale=en').then(j=>{const x=(j.results||[])[0]||{}, el2=document.getElementById('gsum'); if(!el2)return;
      const txt=x.wikipedia_summary?new DOMParser().parseFromString(x.wikipedia_summary,'text/html').body.textContent:'';
      el2.textContent=txt||'No summary is available for this one yet.';
      if(x.conservation_status&&x.conservation_status.status_name){const d=document.createElement('p');d.className='src';d.textContent='Conservation status: '+x.conservation_status.status_name+'.';el2.after(d);}
    }).catch(()=>{const el2=document.getElementById('gsum');if(el2)el2.textContent='Could not fetch its story just now.'});
    gget(INAT+'observations?place_id='+BDA+'&taxon_id='+t.id+'&quality_grade=research&order=desc&order_by=observed_on&per_page=5').then(j=>{const g=document.getElementById('glast'), obs=(j.results||[]).filter(o=>o.observed_on); if(!g||!obs.length)return;
      g.innerHTML='<h3>Latest sightings</h3><ul>'+obs.map(o=>'<li>'+esc(new Date(o.observed_on+'T12:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'}))+(o.place_guess?', '+esc(o.place_guess):'')+'</li>').join('')+'</ul>';
    }).catch(()=>{});
  }
  let gStarted=false;
  document.getElementById('xmode').addEventListener('click',e=>{const b=e.target.closest('button[data-m]');if(!b)return;const guide=b.dataset.m==='guide';
    document.getElementById('xmode').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));
    document.getElementById('xplaces').hidden=guide; document.getElementById('xguide').hidden=!guide;
    if(guide&&!gStarted){gStarted=true;gLoad()} if(!guide&&map)setTimeout(()=>map.invalidateSize(),60);});
  // The Places and Field guide switch now lives in the header row. The header calls this to flip the page.
  window.hubXMode=m=>{const b=document.querySelector('#xmode button[data-m="'+m+'"]');if(b&&b.getAttribute('aria-pressed')!=='true')b.click()};
  if(window.hubXWant==='guide')window.hubXMode('guide');
  document.getElementById('gturtlelog').addEventListener('click',()=>{kind='turtle';if(window.hubGo)window.hubGo('explore');else document.querySelector('#xmode button[data-m="places"]').click();refresh();addFind('turtle')});
  document.getElementById('gchips').addEventListener('click',e=>{const b=e.target.closest('button[data-g]');if(b){gGroup=b.dataset.g;gLoad()}});
  document.getElementById('gprog').addEventListener('click',e=>{const b=e.target.closest('button[data-w]');if(b){gWhen=b.dataset.w;gLoad()}});
  document.getElementById('gopts').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.w)gWhen=b.dataset.w;if(b.dataset.o)gOrigin=b.dataset.o;gLoad()});
  document.getElementById('gcards').addEventListener('click',e=>{const c=e.target.closest('.gcard');if(c)gOpen(c.dataset.t)});
  document.getElementById('gcards').addEventListener('error',e=>{const im=e.target;if(im&&im.tagName==='IMG'){const sp=document.createElement('span');sp.className='noimg';sp.textContent='No photo yet';im.replaceWith(sp)}},true);
  // The map itself (Leaflet). Two backgrounds: OpenStreetMap streets, darkened to suit the page, and Esri satellite
  // pictures. Neither needs an account or a key. GitHub Pages copy only: the artifact
  // viewer blocks outside scripts and pictures, so that copy shows the cards without the map.
  if(live){
    let started=false;
    const boot=()=>{
      window.hubLeaflet(()=>{
        map=L.map('xmap',{zoomControl:true,attributionControl:true,minZoom:10,maxZoom:18,maxBounds:[[31.85,-65.6],[32.8,-63.95]],maxBoundsViscosity:0.3}).fitBounds([[32.245,-64.89],[32.395,-64.645]]);
        const street=L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; OpenStreetMap contributors'});
        const sat=L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',{maxZoom:18,attribution:'Imagery &copy; Esri, Maxar, Earthstar Geographics'});
        let base='street'; try{if(localStorage.getItem('hub-map-base')==='sat')base='sat'}catch(e){}
        const box=document.getElementById('xmap'), tog=document.getElementById('xbase');
        const setBase=b=>{base=b;map.removeLayer(street);map.removeLayer(sat);(b==='sat'?sat:street).addTo(map);box.classList.toggle('xdark',b!=='sat');
          tog.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.b===b?'true':'false'));try{localStorage.setItem('hub-map-base',b)}catch(e){}};
        tog.hidden=false; tog.addEventListener('click',e=>{const b=e.target.closest('button[data-b]');if(b)setBase(b.dataset.b)});
        setBase(base);
        layer=L.layerGroup().addTo(map); drawPins();
        map.on('click',e=>{if(placing)logTurtle(e.latlng.lat,e.latlng.lng)});
        setTimeout(()=>map.invalidateSize(),300);
      },()=>{document.getElementById('xmaphint').textContent='The map could not load. The cards below still work.'});
    };
    const wait=setInterval(()=>{if(xpSec.hidden)return;if(!started){started=true;boot()}else if(map){map.invalidateSize();clearInterval(wait)}},400);
  }
})();

// ---- Bus & ferry tab. The timetable comes from the official feed, saved by transit_collect and trimmed by transit_doc
// to the services that run on each of the next seven days. Every time shown is the departure from the first stop.
(function(){
  const el=document.getElementById('bs'); let T=null;
  try{T=JSON.parse(document.getElementById('transit-data').textContent)}catch(e){}
  if(!el||!T||!(T.routes||[]).length||!(T.days||[]).length)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const now=new Date(), bdaDay=now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), hm=now.toLocaleTimeString('en-GB',{timeZone:'Atlantic/Bermuda',hour:'2-digit',minute:'2-digit',hour12:false}), nowMin=(+hm.slice(0,2)%24)*60+ +hm.slice(3,5);
  const days=T.days.filter(d=>d.date>=bdaDay); if(!days.length)return;
  let day=days[0].date;
  const mins=t=>+t.slice(0,2)*60+ +t.slice(3,5), t12=t=>{const h=+t.slice(0,2)%24;return (h%12||12)+':'+t.slice(3,5)+(h<12?'am':'pm')};
  const dayName=d=>d===bdaDay?'Today':new Date(d+'T12:00:00Z').toLocaleDateString('en-GB',{weekday:'short',day:'numeric',timeZone:'UTC'});
  const longDay=d=>new Date(d+'T12:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'long',timeZone:'UTC'});
  const place=n=>n==='Central Bus Terminal'?'Hamilton bus terminal':n;
  // one direction of one route on the chosen day: its departures in order, with repeats removed
  const runsOn=(g,on)=>{const seen=new Set();return g.trips.filter(t=>on.has(t[0])).filter(t=>!seen.has(t[1])&&seen.add(t[1])).sort((a,b)=>mins(a[1])-mins(b[1]))};
  function dirHTML(g,trips,live){
    const up=live?trips.filter(t=>mins(t[1])>=nowMin):trips, len=Math.round(trips.reduce((a,t)=>a+Math.max(0,mins(t[2])-mins(t[1])),0)/trips.length);
    return '<div class="bdir"><p><b>To '+esc(g.head||place(g.to))+'</b>'+(len?', about '+len+' min end to end':'')+'</p><p class="bfrom">Leaves '+esc(place(g.from))+(g.head&&g.head!==g.to?', ends at '+esc(place(g.to)):'')+'</p>'
      +'<p class="bnext">'+(live?(up.length?'Next: <b>'+up.slice(0,3).map(t=>t12(t[1])).join('</b>, <b>')+'</b>':'No more today. Last one left at '+t12(trips[trips.length-1][1])+'.'):'First '+t12(trips[0][1])+', last '+t12(trips[trips.length-1][1])+'.')+'</p>'
      +'<details><summary>All '+trips.length+' departures</summary><div class="btimes">'+trips.map(t=>'<span'+(live&&mins(t[1])<nowMin?' class="gone"':'')+'>'+t12(t[1])+'</span>').join('')+'</div></details></div>';
  }
  function routeHTML(r,on,live){
    const gs=r.groups.map(g=>[g,runsOn(g,on)]).filter(x=>x[1].length); if(!gs.length)return '';
    const main=gs.filter(x=>x[1].length>=3), few=gs.filter(x=>x[1].length<3);
    return '<div class="broute"><h3>'+(r.short?'<span class="bnum" style="background:#'+esc(r.color||'2af0d9')+'">'+esc(r.short)+'</span>':'')+esc(r.long)+'</h3>'
      +(main.length?main:few).map(x=>dirHTML(x[0],x[1],live)).join('')
      +(main.length&&few.length?'<details><summary>'+few.length+' other run'+(few.length>1?'s':'')+' on this route</summary>'+few.map(x=>'<p class="bfrom" style="color:var(--w-soft);font-size:13.5px;margin:4px 0">'+x[1].map(t=>t12(t[1])).join(', ')+' from '+esc(place(x[0].from))+' to '+esc(x[0].head||place(x[0].to))+'</p>').join('')+'</details>':'')+'</div>';
  }
  // Ferries: the schedule in force, typed in from the Marine and Ports brochure (ferry-data). A table is for weekdays
  // or for weekends and public holidays, so the chosen date picks which tables show.
  let F={};try{F=JSON.parse(document.getElementById('ferry-data').textContent)}catch(e){}
  const dayType=d=>{const wd=new Date(d+'T12:00:00Z').getUTCDay();return (wd===0||wd===6||(F.holidays||[]).includes(d))?'weekend':'weekday'};
  const ferryNext=(d,live)=>{const out=[];(F.routes||[]).forEach(r=>r.tables.filter(t=>t.days===dayType(d)).forEach(t=>t.rows.forEach(row=>{if(row[0]&&(!live||mins(row[0])>=nowMin))out.push([mins(row[0]),row[0],r])})));return out.sort((a,b)=>a[0]-b[0])};
  function ferryHTML(d,live){
    if(!(F.routes||[]).length)return '';
    const kind=dayType(d);
    let o='<h2 class="w" id="bferry">Ferries</h2>'+(F.stale?'<div class="bold"><b>Check before you travel.</b> This is the '+esc((F.name||'').toLowerCase())+', and a newer one may have replaced it.</div>':'');
    for(const r of F.routes){
      const tabs=r.tables.filter(t=>t.days===kind), nx=tabs.length?tabs[0].rows.filter(row=>row[0]&&(!live||mins(row[0])>=nowMin)):[];
      o+='<div class="broute"><h3><span class="bnum" style="background:#'+esc(r.color)+'">&nbsp;</span>'+esc(r.name)+'</h3><p class="bfrom" style="color:var(--w-soft);font-size:13px;margin:2px 0 0">'+esc(r.line)+'. '+esc(r.note||'')+'</p>';
      if(!tabs.length)o+=r.tables.length?'<p class="bnext">No service on this day. Runs: '+esc(r.tables.map(t=>t.label).join('; '))+'.</p>':'';
      for(const t of tabs){
        o+='<p class="bnext">'+(live?(nx.length?'Next from Hamilton: <b>'+nx.slice(0,3).map(row=>t12(row[0])).join('</b>, <b>')+'</b>':'No more today. The last one left Hamilton at '+t12(t.rows[t.rows.length-1][0])+'.'):'First from Hamilton '+t12(t.rows[0][0])+', last '+t12(t.rows[t.rows.length-1][0])+'.')+'</p>'
          +'<div class="ftab"><table><thead><tr>'+t.cols.map(c=>'<th>'+esc(c)+'</th>').join('')+'</tr></thead><tbody>'+t.rows.map(row=>'<tr'+(live&&mins(row[0])<nowMin?' class="gone"':'')+'>'+row.map(v=>'<td>'+(v?t12(v):'')+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';
      }
      o+='</div>';
    }
    return o+'<p class="wsrc">'+esc(F.name)+' from the '+esc(F.publisher)+', in force from '+esc(longDay(F.effective))+', checked against <a href="'+esc(F.source)+'" target="_blank" rel="noopener" style="color:#2af0d9">the published brochure</a> on '+esc(longDay(F.checked))+'. Service can change on the day, so for anything that matters ring the Hamilton terminal on '+esc(F.phone)+'.</p>';
  }
  // Where to? The front of the tab works the way the big transit apps do: pick where you are leaving from and where
  // you are going, and it answers with the next departures and how long the ride is, and draws the ride on a map.
  // Each trip carries a stop pattern and a set of running times, so the time at any stop is the trip start plus the
  // minutes to that stop. A place can be a bus stop, a ferry dock or a place from Explore; a place stands for the
  // stops within a short walk of it, so both sides of the road count. Ferries come from the typed in schedule.
  const hasStops=(T.stops||[]).length&&(T.patterns||[]).length, atStop={};
  function stopTimes(d){
    if(atStop[d])return atStop[d];
    const on=new Set(days.find(x=>x.date===d).on), by={};
    T.routes.forEach(r=>r.groups.forEach(g=>g.trips.forEach(t=>{
      if(!on.has(t[0])||t[3]==null)return;
      const pat=T.patterns[t[3]], tim=T.timings[t[4]], st=mins(t[1]);
      for(let i=0;i<pat.length-1;i++)(by[pat[i]]=by[pat[i]]||[]).push([st+tim[i],r.short||'School',r.color,g.head||place(g.to)]);
    })));
    for(const k in by){const seen=new Set();by[k]=by[k].sort((a,b)=>a[0]-b[0]).filter(x=>{const key=x[0]+'|'+x[1]+'|'+x[3];return !seen.has(key)&&seen.add(key)})}
    return atStop[d]=by;
  }
  const clock=m=>{const h=Math.floor(m/60)%24, mm=m%60;return (h%12||12)+':'+(mm<10?'0':'')+mm+(h<12?'am':'pm')};
  const metres=(a,b,c,d)=>{const R=6371000,r=Math.PI/180,x=Math.sin((c-a)*r/2),y=Math.sin((d-b)*r/2),h=x*x+Math.cos(a*r)*Math.cos(c*r)*y*y;return 2*R*Math.asin(Math.sqrt(h))};
  const walkText=m=>m<60?'':(m<1000?Math.round(m/10)*10+' m walk':(m/1000).toFixed(1)+' km walk');
  const mapLive=location.hostname.endsWith('github.io')||location.hostname==='localhost'||location.hostname==='127.0.0.1'||location.protocol==='file:';
  const canFind=mapLive&&!!navigator.geolocation;
  const DOCKS=T.docks||[];
  // every place the two boxes can find
  const PL=[];
  if(hasStops)T.stops.forEach((s,i)=>{if(s[1]!=null&&!DOCKS.some(d=>d.name===s[0]))PL.push({n:place(s[0]),raw:s[0],s:'Bus stop',lat:s[1],lon:s[2],k:'stop',i:i})});
  DOCKS.forEach((d,i)=>PL.push({n:d.name,s:'Ferry dock',lat:d.lat,lon:d.lon,k:'dock',d:i}));
  (function(){let X={};try{X=JSON.parse(document.getElementById('explore-data').textContent)}catch(e){}
    const skip={wreck:1,triangle:1,art:1}, kinds=X.kinds||{};
    (X.sites||[]).forEach(s=>{if(!s.lat||!s.lon||skip[s.kind]||!hasStops)return;
      if(!T.stops.some(t=>t[1]!=null&&metres(s.lat,s.lon,t[1],t[2])<900))return;
      PL.push({n:s.name,s:(kinds[s.kind]||'Place')+', '+s.parish,lat:s.lat,lon:s.lon,k:'place'})})})();
  const stopsNear=p=>{const R=p.k==='stop'?170:450, out=[];
    T.stops.forEach((s,i)=>{if(s[1]==null)return;const m=metres(p.lat,p.lon,s[1],s[2]);if(m<=R)out.push([i,m])});
    if(!out.length){const all=T.stops.map((s,i)=>[i,s[1]==null?1e9:metres(p.lat,p.lon,s[1],s[2])]).sort((a,b)=>a[1]-b[1]).slice(0,2).filter(x=>x[1]<1500);return all}
    return out};
  const docksNear=p=>{const out={};DOCKS.forEach((d,i)=>{const m=metres(p.lat,p.lon,d.lat,d.lon);if(m<=(p.k==='dock'?60:600))out[i]=m});return out};
  // a ferry table column, such as "Leave Dockyard" or "Salt Kettle (Paget)", matched to its dock
  const dockOf=label=>{let k=String(label).replace('Leave ','').replace('Arrive ','');const b=k.indexOf(' (');if(b>0)k=k.slice(0,b);k=k.toLowerCase();
    for(let i=0;i<DOCKS.length;i++)if(DOCKS[i].name.toLowerCase().indexOf(k)===0)return i;return -1};
  // stops that are a few steps apart count as one place to change buses
  let CL=null;
  const clusters=()=>{if(CL)return CL;CL=[];for(let i=0;i<T.stops.length;i++){CL[i]=i;const a=T.stops[i];if(a[1]==null)continue;
    for(let j=0;j<i;j++){const b=T.stops[j];if(b[1]!=null&&Math.abs(a[1]-b[1])<0.001&&metres(a[1],a[2],b[1],b[2])<90){CL[i]=CL[j];break}}}return CL};
  let F0=null, T0=null, me=null, JL=[], jsel=0, jd=null;
  function journeys(d){
    const A=new Map(stopsNear(F0)), B=new Map(stopsNear(T0)), on=new Set(days.find(x=>x.date===d).on), out=[], seen=new Set();
    const leg=(r,g,pat,tim,st,i,j)=>({r:r,g:g,pat:pat,i:i,j:j,dep:st+tim[i],arr:st+tim[j]});
    const each=fn=>T.routes.forEach(r=>r.groups.forEach(g=>g.trips.forEach(t=>{if(!on.has(t[0])||t[3]==null)return;fn(r,g,t,T.patterns[t[3]],T.timings[t[4]],mins(t[1]))})));
    each((r,g,t,pat,tim,st)=>{let la=-1,best=null;
      for(let i=0;i<pat.length;i++){const inA=A.has(pat[i]);if(!inA&&B.has(pat[i])&&la>=0){if(!best||tim[i]-tim[la]<tim[best[1]]-tim[best[0]])best=[la,i]}if(inA)la=i}
      if(!best)return;const l=leg(r,g,pat,tim,st,best[0],best[1]), key=l.dep+'|'+l.arr+'|'+r.short;
      if(seen.has(key)||l.arr<=l.dep)return;seen.add(key);out.push({dep:l.dep,arr:l.arr,legs:[l],w0:A.get(pat[best[0]]),w1:B.get(pat[best[1]])})});
    // ferries: a row is one sailing, and a dock later in time on the same row can be reached from an earlier one
    const da=docksNear(F0), db=docksNear(T0);
    (F.routes||[]).forEach(r=>r.tables.filter(t=>t.days===dayType(d)).forEach(t=>{const cd=t.cols.map(dockOf);
      t.rows.forEach(row=>{let best=null;
        for(let i=0;i<cd.length;i++){if(!row[i]||da[cd[i]]==null||String(t.cols[i]).indexOf('Arrive')===0)continue;
          for(let j=0;j<cd.length;j++){if(j===i||j===0||!row[j]||db[cd[j]]==null||cd[j]===cd[i])continue;const a=mins(row[i]),b=mins(row[j]);if(b>a&&(!best||b-a<best[1]-best[0]))best=[a,b,cd[i],cd[j]]}}
        if(best)out.push({dep:best[0],arr:best[1],legs:[{ferry:true,r:r,a:DOCKS[best[2]],b:DOCKS[best[3]],dep:best[0],arr:best[1]}],w0:da[best[2]],w1:db[best[3]]})})}));
    if(!out.length){
      // no direct bus or ferry on this day: one change of bus. Ride from the start to any stop, then a second bus
      // that leaves that spot at least three minutes later and reaches the destination.
      const C=clusters(), first={};
      each((r,g,t,pat,tim,st)=>{let la=-1;for(let i=0;i<pat.length;i++){if(A.has(pat[i]))la=i;else if(la>=0)(first[C[pat[i]]]=first[C[pat[i]]]||[]).push([st+tim[i],st+tim[la],r,g,pat,tim,st,la,i])}});
      const cand=[];
      each((r,g,t,pat,tim,st)=>{let jb=-1;for(let i=1;i<pat.length;i++)if(B.has(pat[i])){jb=i;break}if(jb<1)return;let best=null,bk=-1;
        for(let k=0;k<jb;k++){if(A.has(pat[k])){best=null;break}const li=first[C[pat[k]]];if(!li)continue;const board=st+tim[k];
          for(let n=0;n<li.length;n++){const e=li[n];if(e[0]<=board-3&&board-e[0]<=45&&e[3]!==g&&(!best||e[1]>best[1])){best=e;bk=k}}}
        if(best)cand.push({dep:best[1],arr:st+tim[jb],legs:[leg(best[2],best[3],best[4],best[5],best[6],best[7],best[8]),leg(r,g,pat,tim,st,bk,jb)],w0:A.get(best[4][best[7]]),w1:B.get(pat[jb])})});
      cand.sort((a,b)=>a.arr-b.arr||b.dep-a.dep);let top=-1;cand.forEach(x=>{if(x.dep>top){top=x.dep;out.push(x)}});
    }
    // drop any ride that another one beats outright: leaving no earlier and arriving no later
    const keep=[];let top=-1;out.sort((a,b)=>a.arr-b.arr||b.dep-a.dep).forEach(x=>{if(x.dep>top){top=x.dep;keep.push(x)}});
    return keep.sort((a,b)=>a.dep-b.dep||a.arr-b.arr);
  }
  const badge=l=>l.ferry?'<span class="bnum sm" style="background:#'+esc(l.r.color||'01aeef')+'">Ferry</span>':'<span class="bnum sm" style="background:#'+esc(l.r.color||'2af0d9')+'">'+esc(l.r.short||'School')+'</span>';
  const sname=i=>place(T.stops[i][0]);
  function legHTML(l){
    if(l.ferry)return '<div class="jleg">'+badge(l)+'<span><b>'+clock(l.dep)+'</b> '+esc(l.r.name)+' from '+esc(l.a.name)+'. At '+esc(l.b.name)+' by <b>'+clock(l.arr)+'</b>.</span></div>';
    return '<div class="jleg">'+badge(l)+'<span><b>'+clock(l.dep)+'</b> from '+esc(sname(l.pat[l.i]))+', the bus to '+esc(l.g.head||place(l.g.to))+'. Get off at '+esc(sname(l.pat[l.j]))+' at <b>'+clock(l.arr)+'</b>, '+(l.j-l.i)+(l.j-l.i===1?' stop':' stops')+'.</span></div>';
  }
  function jHTML(x,k,liveDay,full){
    const wait=x.dep-nowMin, w=[walkText(x.w0||0),walkText(x.w1||0)];
    return '<div class="jrow'+(k===jsel?' on':'')+'" data-j="'+k+'" role="button" tabindex="0"><div class="jtop"><b>'+clock(x.dep)+'</b><span>to '+clock(x.arr)+'</span><i>'+(x.arr-x.dep)+' min</i>'+x.legs.map(badge).join('')+(liveDay&&wait>=0&&wait<=90?'<em>'+(wait<1?'now':'in '+wait+' min')+'</em>':'')+'</div>'
      +(full?x.legs.map(legHTML).join('')+(x.legs.length>1?'<p class="jnote">Change at '+esc(sname(x.legs[1].pat[x.legs[1].i]))+', '+(x.legs[1].dep-x.legs[0].arr)+' min to spare.</p>':'')
        +((w[0]||w[1])?'<p class="jnote">'+[w[0]?w[0]+' to the start':'',w[1]?w[1]+' at the far end':''].filter(Boolean).join(', ')+'.</p>':''):'')+'</div>';
  }
  function board(liveDay){
    // only a start is chosen: the next buses through the stops beside it
    const by=stopTimes(day), near=stopsNear(F0).sort((a,b)=>a[1]-b[1]), rows=[];
    near.forEach(n=>(by[n[0]]||[]).forEach(t=>{if(!liveDay||t[0]>=nowMin)rows.push([t[0],t[1],t[2],t[3],n[0]])}));
    rows.sort((a,b)=>a[0]-b[0]);
    const many=new Set(rows.map(r=>r[4])).size>1, row=t=>'<div class="bcall"><i>'+clock(t[0])+'</i><span class="bnum sm" style="background:#'+esc(t[2]||'2af0d9')+'">'+esc(t[1])+'</span><span>to '+esc(t[3])+(many?', from '+esc(sname(t[4])):'')+'</span></div>';
    return '<p class="jnote">Add where you are going to see the ride and how long it takes. Until then, these are the next buses from here.</p>'
      +(rows.length?rows.slice(0,6).map(row).join('')+(rows.length>6?'<details><summary>'+(rows.length-6)+' more '+(liveDay?'today':'that day')+'</summary>'+rows.slice(6).map(row).join('')+'</details>':''):'<p class="bfrom">No '+(liveDay?'more ':'')+'buses from here on this day.</p>');
  }
  function update(){
    const box=document.getElementById('jres'); if(!box)return;
    const liveDay=day===bdaDay; JL=[]; jsel=0;
    if(!F0&&!T0)box.innerHTML='<p class="jnote">Pick a start and an end. Type a stop, a beach, a fort or a ferry dock'+(mapLive?', or tap a stop on the map':'')+'.</p>';
    else if(F0&&!T0)box.innerHTML=hasStops?board(liveDay):'';
    else if(!F0)box.innerHTML='<p class="jnote">Now pick where you are leaving from.</p>';
    else{
      const all=journeys(day); JL=liveDay?all.filter(x=>x.dep>=nowMin):all;
      const D=days.find(x=>x.date===day);
      let o=D.old?'<p class="jnote">From an older timetable, so check before you travel.</p>':'';
      if(!all.length)o+='<p class="bfrom" style="font-size:14.5px">No bus or ferry links these two on '+(liveDay?'this day':esc(longDay(day)))+', even with one change. Try a stop on a main road nearby, or another day.</p>';
      else if(!JL.length)o+='<p class="bfrom" style="font-size:14.5px">No more today. The last one left at '+clock(all[all.length-1].dep)+'. Pick tomorrow above for the morning times.</p>';
      else{const fast=Math.min(...JL.map(x=>x.arr-x.dep));
        o+='<p class="jsum"><b>'+esc(F0.n)+'</b> to <b>'+esc(T0.n)+'</b>: about '+fast+' min'+(JL[0].legs.length>1?', with one change':'')+'. '+JL.length+(liveDay?' more today.':' that day.')+'</p>'
          +JL.slice(0,3).map((x,k)=>jHTML(x,k,liveDay,true)).join('')
          +(JL.length>3?'<details class="jmore"><summary>'+(JL.length-3)+' later</summary>'+JL.slice(3).map((x,k)=>jHTML(x,k+3,liveDay,false)).join('')+'</details>':'');}
      box.innerHTML=o;
    }
    draw();
  }
  // the two boxes: type and pick from the list under the box
  const kindRank={dock:0,place:1,stop:2};
  function suggest(q){
    q=q.trim().toLowerCase();
    if(q.length<2){const want=['central bus terminal','hamilton ferry terminal','royal naval dockyard','st. george','airport','horseshoe bay'], out=[];
      want.forEach(w=>{const p=PL.find(x=>(x.raw||x.n).toLowerCase().indexOf(w)===0)||PL.find(x=>x.n.toLowerCase().indexOf(w)>-1);if(p&&out.indexOf(p)<0)out.push(p)});return out}
    const hit=[];PL.forEach(p=>{const n=p.n.toLowerCase(), at=n.indexOf(q);if(at<0)return;hit.push([at===0?0:n.charAt(at-1)===' '?1:2,p])});
    return hit.sort((a,b)=>a[0]-b[0]||kindRank[a[1].k]-kindRank[b[1].k]||a[1].n.localeCompare(b[1].n)).slice(0,7).map(x=>x[1]);
  }
  let sugFor=null, sugList=[];
  function showSug(which){
    const inp=document.getElementById(which==='F'?'bq':'bto'), box=document.getElementById('jsug'+which), other=document.getElementById('jsug'+(which==='F'?'T':'F'));
    if(other)other.innerHTML=''; if(!inp||!box)return;
    sugFor=which; sugList=suggest(inp.value);
    box.innerHTML=sugList.length?(inp.value.trim().length<2?'<p class="jnote" style="margin:6px 0 2px">Popular</p>':'')+sugList.map((p,i)=>'<button type="button" data-s="'+i+'"><b>'+esc(p.n)+'</b><span>'+esc(p.s)+'</span></button>').join(''):'<p class="jnote">Nothing matches that. Stops are named after what they are beside, so try a road, a shop or a beach.</p>';
  }
  function setPlace(which,p){
    if(which==='F')F0=p;else T0=p;
    const inp=document.getElementById(which==='F'?'bq':'bto'); if(inp)inp.value=p?p.n:'';
    ['F','T'].forEach(w=>{const b=document.getElementById('jsug'+w);if(b)b.innerHTML=''});
    if(which==='F'&&p!==me){const nb=document.getElementById('bnear');if(nb){nb.setAttribute('aria-pressed','false');nb.textContent='Near me'}}
    update();
  }
  // The map (GitHub Pages copy only, like the Explore map). Every stop is a dot: tap one to start or end there.
  // The chosen ride is drawn along its stops in the colour of its route.
  let bmap=null, dots=null, ride=null;
  function draw(){
    if(!bmap)return; ride.clearLayers();
    const hint=document.getElementById('bmaphint'), x=JL[jsel], pts=[];
    const pin=(p,c,label)=>{L.circleMarker([p.lat,p.lon],{radius:10,color:'#ffffff',weight:3,fillColor:c,fillOpacity:1,interactive:false}).addTo(ride).bindTooltip(label,{permanent:true,direction:'top',offset:[0,-10],className:'xtip'});pts.push([p.lat,p.lon])};
    if(x)x.legs.forEach(l=>{
      if(l.ferry){const ll=[[l.a.lat,l.a.lon],[l.b.lat,l.b.lon]];L.polyline(ll,{color:'#'+(l.r.color||'01aeef'),weight:5,dashArray:'4 10',lineCap:'round'}).addTo(ride);ll.forEach(p=>pts.push(p));return}
      const ll=l.pat.slice(l.i,l.j+1).map(s=>[T.stops[s][1],T.stops[s][2]]).filter(p=>p[0]!=null);
      L.polyline(ll,{color:'#170f3a',weight:9,opacity:0.9}).addTo(ride);L.polyline(ll,{color:'#'+(l.r.color||'2af0d9'),weight:5}).addTo(ride);
      ll.forEach(p=>{L.circleMarker(p,{radius:3,color:'#170f3a',weight:1,fillColor:'#ffffff',fillOpacity:1,interactive:false}).addTo(ride);pts.push(p)})});
    if(F0)pin(F0,'#2af0d9','Start'); if(T0)pin(T0,'#ff4fa3','End');
    if(pts.length>1)bmap.fitBounds(pts,{padding:[36,36],maxZoom:16});else if(pts.length)bmap.setView(pts[0],15);
    if(hint)hint.textContent=x?'The ride, stop by stop':F0||T0?'Tap a stop to set the other end':'Tap a stop to start or end there';
  }
  function bootMap(){
    if(bmap||!window.L)return; const box=document.getElementById('bmap'); if(!box)return;
    bmap=L.map('bmap',{zoomControl:true,minZoom:10,maxZoom:18,maxBounds:[[31.85,-65.6],[32.8,-63.95]],maxBoundsViscosity:0.3,preferCanvas:true}).fitBounds([[32.245,-64.89],[32.395,-64.645]]);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; OpenStreetMap contributors'}).addTo(bmap);
    box.classList.add('xdark');
    dots=L.layerGroup().addTo(bmap); ride=L.layerGroup().addTo(bmap);
    PL.forEach((p,i)=>{if(p.k==='place')return;
      const m=L.circleMarker([p.lat,p.lon],p.k==='dock'?{radius:8,color:'#170f3a',weight:2,fillColor:'#01aeef',fillOpacity:1}:{radius:5,color:'#170f3a',weight:1,fillColor:'#ffc83d',fillOpacity:0.95});
      m.bindPopup('<b>'+esc(p.n)+'</b><br>'+esc(p.s)+'<div class="jpop"><button type="button" data-pf="'+i+'">Start here</button><button type="button" data-pt="'+i+'">End here</button></div>');m.addTo(dots)});
    setTimeout(()=>{bmap.invalidateSize();draw()},300);
  }
  function listHTML(){
    const D=days.find(x=>x.date===day), on=new Set(D.on), liveDay=day===bdaDay;
    let o='<details class="ball"><summary>Full timetable: every bus route and ferry</summary><p class="xlead" style="margin-top:10px">Bus times are when the bus leaves its first stop.</p>';
    if(D.old)o+='<div class="bold"><b>Check before you travel.</b> The official timetable feed has nothing for this day. These are the times from the last timetable it published for this day of the week, which ran until '+esc(longDay(D.old))+'.</div>';
    const reg=T.routes.filter(r=>r.short).map(r=>routeHTML(r,on,liveDay)).filter(Boolean), sch=T.routes.filter(r=>!r.short).map(r=>routeHTML(r,on,false)).filter(Boolean);
    o+='<h2 class="w">Buses</h2>';
    if((F.routes||[]).length)o+='<p style="margin:-4px 0 0"><button type="button" id="bjump" style="background:none;border:0;color:#2af0d9;font:inherit;font-weight:700;padding:8px 0;min-height:44px;cursor:pointer">Skip down to the ferries</button></p>';
    o+=reg.length?reg.join(''):'<div class="wcard"><p>No buses are listed for this day.</p></div>';
    if(sch.length)o+='<details><summary>School buses on this day ('+sch.length+' parishes)</summary>'+sch.join('')+'</details>';
    o+=ferryHTML(day,liveDay)||'<div class="wcard sea"><h3>Ferries</h3><p>No ferry schedule is saved in this build.</p></div>';
    // Four hundred years of ferries: a hand kept history carried in ferries.json, folded away below the timetable.
    const hist=(F.history||[]).length?'<details class="ball"><summary>Four hundred years of Bermuda ferries</summary>'+F.history.map(h=>'<div class="wcard sea"><h3>'+esc(h[0])+'</h3><ul>'+h[1].map(t=>'<li>'+esc(t)+'</li>').join('')+'</ul></div>').join('')+(F.history_source?'<p class="wsrc">'+esc(F.history_source[0])+' <a href="'+esc(F.history_source[1])+'" target="_blank" rel="noopener">Read the article</a></p>':'')+'</details>':'';
    return o+'</details>'+hist+'<p class="wsrc">Bus times from the Department of Public Transportation timetable feed, read '+esc(T.read)+'. It is the planned timetable, not live positions, and it does not know about cancelled runs. Times along a route are the timetable&#39;s own estimates. Bus alerts are on the Shorelink site.</p>';
  }
  const dayChips=()=>days.map(d=>'<button type="button" data-d="'+d.date+'" aria-pressed="'+(d.date===day)+'">'+dayName(d.date)+'</button>').join('');
  function paint(){
    el.innerHTML='<h2 class="xtitle">Bus &amp; ferry</h2>'
      +'<div class="wcard jplan"><h3>Where to?</h3>'
      +'<div class="jfield"><label for="bq">From</label><input id="bq" type="search" autocomplete="off" placeholder="Stop, beach, fort or dock">'+(canFind?'<button type="button" id="bnear" aria-pressed="false">Near me</button>':'')+'</div><div class="jsug" id="jsugF"></div>'
      +'<div class="jfield"><label for="bto">To</label><input id="bto" type="search" autocomplete="off" placeholder="Where are you going?"><button type="button" id="bswap" aria-label="Swap start and end">Swap</button></div><div class="jsug" id="jsugT"></div>'
      +'<div class="xchips" id="bdays">'+dayChips()+'</div><div id="jres"></div></div>'
      +(mapLive&&hasStops?'<div class="xmapbox"><div id="bmap" role="application" aria-label="Map of bus stops and ferry docks"></div><span class="xmaphint" id="bmaphint">Loading the map...</span></div>':'')
      +'<div id="blist">'+listHTML()+'</div>';
    update();
  }
  el.addEventListener('input',e=>{const id=e.target.id; if(id!=='bq'&&id!=='bto')return; const which=id==='bq'?'F':'T', v=e.target.value.trim().toLowerCase();
    const exact=v?PL.filter(p=>p.n.toLowerCase()===v||(p.raw||'').toLowerCase()===v):[];
    if(exact.length===1){setPlace(which,exact[0]);return}
    if(which==='F')F0=null;else T0=null; showSug(which); update()});
  el.addEventListener('focusin',e=>{const id=e.target.id; if(id==='bq'&&!F0)showSug('F'); else if(id==='bto'&&!T0)showSug('T')});
  el.addEventListener('keydown',e=>{if(e.key!=='Enter')return;const r=e.target.closest('.jrow');if(r){r.click();return}if((e.target.id==='bq'||e.target.id==='bto')&&sugList.length){setPlace(e.target.id==='bq'?'F':'T',sugList[0]);e.target.blur()}});
  el.addEventListener('click',e=>{
    const s=e.target.closest('.jsug button[data-s]'); if(s&&sugFor&&sugList[+s.dataset.s]){setPlace(sugFor,sugList[+s.dataset.s]);return}
    const pf=e.target.closest('button[data-pf]'), pt=e.target.closest('button[data-pt]');
    if(pf||pt){if(bmap)bmap.closePopup();setPlace(pf?'F':'T',PL[+(pf||pt).dataset[pf?'pf':'pt']]);const c=el.querySelector('.jplan');if(c)c.scrollIntoView({block:'start',behavior:'smooth'});return}
    const jr=e.target.closest('.jrow'); if(jr&&JL[+jr.dataset.j]){jsel=+jr.dataset.j;el.querySelectorAll('.jrow').forEach(x=>x.classList.toggle('on',x===jr));draw();
      const mb=document.getElementById('bmap');if(mb&&bmap&&!jr.closest('.jmore'))mb.scrollIntoView({block:'nearest',behavior:'smooth'});return}
    if(e.target.closest('#bswap')){const a=F0,b=T0;F0=b;T0=a;const i1=document.getElementById('bq'),i2=document.getElementById('bto');if(i1)i1.value=F0?F0.n:'';if(i2)i2.value=T0?T0.n:'';
      const nb=document.getElementById('bnear');if(nb&&F0!==me){nb.setAttribute('aria-pressed','false');nb.textContent='Near me'}update();return}
    const b=e.target.closest('#bdays button[data-d]');
    if(b){day=b.dataset.d;document.getElementById('bdays').innerHTML=dayChips();document.getElementById('blist').innerHTML=listHTML();update();return}
    const nb=e.target.closest('#bnear');
    if(nb){ if(F0&&F0===me){me=null;setPlace('F',null);return}
      nb.textContent='Finding you';
      navigator.geolocation.getCurrentPosition(p=>{const la=p.coords.latitude,lo=p.coords.longitude;
          if(!(la>32.18&&la<32.46&&lo>-65.02&&lo<-64.52)){nb.textContent='Near me';document.getElementById('jsugF').innerHTML='<p class="jnote">You do not seem to be in Bermuda, so type a start instead.</p>';return}
          me={n:'My location',s:'',lat:la,lon:lo,k:'place'};setPlace('F',me);nb.setAttribute('aria-pressed','true');nb.textContent='Near me ✓'},
        ()=>{nb.textContent='Near me';document.getElementById('jsugF').innerHTML='<p class="jnote">Your location was not shared. Type a start instead.</p>'},{enableHighAccuracy:true,timeout:15000,maximumAge:60000});
      return}
    if(e.target.closest('#bjump')){const h=document.getElementById('bferry');if(h)h.scrollIntoView({block:'start'})}});
  paint();
  if(mapLive&&hasStops&&window.hubLeaflet){let asked=false;const wait=setInterval(()=>{if(bsSec.hidden)return;
    if(!asked){asked=true;window.hubLeaflet(bootMap,()=>{const h=document.getElementById('bmaphint');if(h)h.textContent='The map could not load. The planner above still works.'})}
    else if(bmap){bmap.invalidateSize();clearInterval(wait)}},400)}
  // Today: the next buses out of Hamilton, all routes together
  const tb=document.getElementById('td-bus'), D0=days[0];
  if(tb&&D0.date===bdaDay){
    const on=new Set(D0.on), list=[], fn=ferryNext(bdaDay,true);
    T.routes.filter(r=>r.short).forEach(r=>r.groups.forEach(g=>{if(g.from==='Central Bus Terminal')runsOn(g,on).forEach(t=>{if(mins(t[1])>=nowMin)list.push([mins(t[1]),t[1],r,g])})}));
    list.sort((a,b)=>a[0]-b[0]);
    tb.hidden=false;
    tb.innerHTML='<h3>Next buses from Hamilton</h3>'+(list.length?'<ul class="tlist">'+list.slice(0,5).map(x=>'<li><b>'+t12(x[1])+'</b><span>Route '+esc(x[2].short)+' to '+esc(x[3].head||x[3].to)+'</span></li>').join('')+'</ul>':'<p class="tmuted">No more buses leave the Hamilton terminal today in the timetable.</p>')
      +(D0.old?'<p class="tmuted">From an older timetable. Check before you travel.</p>':'')+(fn.length?'<p class="tmuted"><b>Next ferry:</b> '+t12(fn[0][1])+', '+esc(fn[0][2].name)+'</p>':(F.routes||[]).length?'<p class="tmuted">No more ferries from Hamilton today.</p>':'')+'<button type="button" data-go="transit">All routes and times</button>';
  }
})();
// ---- Sports tab. First group: wind sports (kite, wing foil, windsurf), worked out from the hourly wind forecast
// the morning run already saves. Each spot lists the wind directions it works in as a compass arc, read clockwise
// from the first bearing to the second. Directions and notes follow the Bermuda Kitesurfing community spot guide.
(function(){
  const el=document.getElementById('sp'); let W=null;
  try{W=JSON.parse(document.getElementById('weather-data').textContent)}catch(e){}
  if(!el||!W||!(W.hourly||[]).length)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const pts16=['N','NNE','NE','ENE','E','ESE','SE','SSE','S','SSW','SW','WSW','W','WNW','NW','NNW'], pt=d=>pts16[Math.round(d/22.5)%16];
  // knots, one scale for kite, wing foil and windsurf: too light below LIM[0], best from LIM[1] to LIM[2], too much
  // above LIM[3]. Rough figures for an average rider.
  const LIM=[10,15,25,32];
  const SPOTS=[
    ['Elbow Beach','Paget, south shore',45,225,'The biggest beach and the most wind directions. Deep water and heavy chop.','Swimmers in the warmer months.','Parking on the public access road, steps down to the sand.'],
    ['Horseshoe Bay','Southampton, south shore',135,180,'The wave spot. Shore break, best around mid to high tide.','Very little room, surfers when there is swell, crowds on cruise ship days.','Parking, showers and bathrooms.'],
    ['Somerset Long Bay','Sandys',292,23,'Flat with small chop. The friendliest spot for beginners.','Sea turtles, old glass on the beach, wind shadow if you launch from the grass.','Parking and plenty of grass to rig on.'],
    ['Daniel&#39;s Head, south side','Sandys',202,270,'Small chop with shallows you can stand in. Easier to launch at lower tides.','Turtles, and trees beside the launch.','Parking, rig on the grass, launch from the sand.'],
    ['Daniel&#39;s Head, north side','Sandys',315,45,'Small chop, close to the wreck of the Vixen.','Turtles, and trees beside the launch.','Parking, rig on the grass, launch from the sand.'],
    ['West Side Road','Sandys',225,315,'Small clean chop, shallow a long way out.','Debris on the beach, and the beach can disappear at high tide.','Very little parking, then a short walk between two houses.'],
    ['Grape Bay','Paget, south shore',67,203,'Deep water and heavy chop, much like Elbow.','Shallow reef at low tide.','No public parking.'],
    ['Shelly Bay','Hamilton Parish, north shore',235,275,'Onshore, with small clean waves. A small riding area.','Swimmers in the warmer months, the road right behind you, hard to launch at high tide.','Parking and restrooms.'],
    ['Cooper&#39;s Island and Clearwater','St David&#39;s',45,113,'Chop or flat water depending on where you ride.','Keep well away from the airport end. Swimmers in the warmer months.','Parking and bathrooms, then a walk to the far beaches.'],
    ['Fort St Catherine','St George&#39;s',67,113,'Mostly chop.','People on the beach, the old jetty, gusty in some directions.','Parking by the beach.'],
    ['Spanish Point','Pembroke',225,23,'Chop, with flat water behind Cobbler Island.','A very hard launch among rocks, trees and flagpoles. Experienced riders only.','Parking, rig on the grass.'],
    ['Blue Hole Park','Hamilton Parish',0,135,'Smaller chop than most. A favourite with wing foilers.','Wind shadows, rocks beside the launch, and a beach only at lower tides.','Roadside parking.']];
  const inArc=(d,a,b)=>a<=b?(d>=a&&d<=b):(d>=a||d<=b);
  const band=k=>k<LIM[0]?'low':k<LIM[1]?'ok':k<=LIM[2]?'prime':k<=LIM[3]?'strong':'over';
  const now=new Date(), bdaDay=now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), bdaHour=+now.toLocaleTimeString('en-GB',{timeZone:'Atlantic/Bermuda',hour:'2-digit',hour12:false}).slice(0,2);
  const dates=[...new Set(W.hourly.map(r=>r.t.slice(0,10)))].filter(d=>d>=bdaDay).slice(0,5);
  let day=dates[0];
  const hoursFor=d=>{const info=(W.days||[]).find(x=>x.date===d)||{}, up=info.sunrise?+info.sunrise.slice(0,2)+1:7, dn=info.sunset?+info.sunset.slice(0,2):18;
    return W.hourly.filter(r=>r.t.slice(0,10)===d&&r.dir!=null&&r.wind!=null).map(r=>({h:+r.t.slice(11,13),k:r.wind,dir:r.dir,rain:r.rain||0})).filter(r=>r.h>=up&&r.h<dn&&(d!==bdaDay||r.h>=bdaHour))};
  const hr=h=>(h%12||12)+(h<12?'am':'pm');
  const meanDir=rows=>{const sx=rows.reduce((t,r)=>t+Math.sin(r.dir*Math.PI/180),0), cx=rows.reduce((t,r)=>t+Math.cos(r.dir*Math.PI/180),0);return (Math.atan2(sx,cx)*180/Math.PI+360)%360};
  // the best window: the longest unbroken run of hours that are neither too light nor too strong
  function windowFor(rows){let best=[],cur=[];for(const r of rows){const b=band(r.k);if(b==='low'||b==='over'){if(cur.length>best.length)best=cur;cur=[]}else cur.push(r)}if(cur.length>best.length)best=cur;return best}
  const kiteSize=k=>k<12?'':k<16?'12 to 14 m':k<21?'10 to 12 m':k<27?'8 to 9 m':'7 m or smaller';
  function dial(a,b,wind,on){
    const P=(deg,r)=>[(24+r*Math.sin(deg*Math.PI/180)).toFixed(1),(24-r*Math.cos(deg*Math.PI/180)).toFixed(1)], span=(b-a+360)%360, p1=P(a,18), p2=P(b,18), w=P(wind,18);
    return '<svg width="48" height="48" viewBox="0 0 48 48" role="img" aria-label="Works in winds from '+pt(a)+' round to '+pt(b)+'"><circle cx="24" cy="24" r="18" fill="none" stroke="#4b2d8a" stroke-width="5"/><path d="M'+p1[0]+' '+p1[1]+' A18 18 0 '+(span>180?1:0)+' 1 '+p2[0]+' '+p2[1]+'" fill="none" stroke="#2af0d9" stroke-width="5" stroke-linecap="round"/><text x="24" y="10" text-anchor="middle" font-size="7" font-weight="800" fill="#cdbbea">N</text><circle cx="'+w[0]+'" cy="'+w[1]+'" r="5" fill="'+(on?'#ff4fa3':'#8f7cbd')+'" stroke="#170f3a" stroke-width="1.5"/></svg>';
  }
  const spotRow=(s,wind,on)=>'<div class="sspot">'+dial(s[2],s[3],wind,on)+'<div><h4>'+s[0]+'</h4><p>'+s[1]+'. Works in winds from '+pt(s[2])+' round to '+pt(s[3])+'.</p><p><b>Water:</b> '+s[4]+'</p><p><b>Watch for:</b> '+s[5]+'</p><p><b>Getting in:</b> '+s[6]+'</p></div></div>';
  let todayCall=null;
  function paint(){
    const rows=hoursFor(day), win=windowFor(rows);
    const dayName=d=>d===bdaDay?'Today':new Date(d+'T12:00:00Z').toLocaleDateString('en-GB',{weekday:'short',day:'numeric',timeZone:'UTC'});
    let o='<h2 class="xtitle">Wind sports</h2><p class="xlead">Kite, wing foil and windsurf. When it is on, how strong, and which beach works in that wind.</p>';
    if(day===bdaDay&&(W.warnings||[]).length)o+='<div class="swarn">'+W.warnings.map(x=>esc(x.title)+(x.valid?': '+esc(x.valid):'')).filter((v,i,l)=>l.indexOf(v)===i).join('. ')+'. Read the marine forecast before you rig.</div>';
    o+='<div class="xchips" id="sdays">'+dates.map(d=>'<button type="button" data-d="'+d+'" aria-pressed="'+(d===day)+'">'+dayName(d)+'</button>').join('')+'</div>';
    let dir=null;
    if(!rows.length){o+='<div class="wcard"><p class="sbig skip">No daylight left in this forecast.</p><p class="wsyn">Pick another day.</p></div>'}
    else{
      const hi=Math.round(Math.max(...rows.map(r=>r.k))), lo=Math.round(Math.min(...rows.map(r=>r.k)));
      let head, cls, sub;
      if(win.length>=2){const a=Math.round(Math.min(...win.map(r=>r.k))), b=Math.round(Math.max(...win.map(r=>r.k))), avg=win.reduce((t,r)=>t+r.k,0)/win.length; dir=meanDir(win);
        const prime=win.filter(r=>band(r.k)==='prime').length, strong=win.filter(r=>band(r.k)==='strong').length;
        cls=prime>=2?'go':'maybe'; head=(prime>=2?'It is on: ':strong>win.length/2?'Strong, for confident riders: ':'Light, a foil day: ')+hr(win[0].h)+' to '+hr(win[win.length-1].h+1);
        sub='Wind from the '+pt(dir)+', '+(a===b?b:a+' to '+b)+' kt.'+(kiteSize(avg)?' Roughly a '+kiteSize(avg)+' kite for an average weight rider.':' Enough for a wing or kite foil, light for a twin tip.')+(Math.max(...win.map(r=>r.rain))>=50?' Showers likely, and the wind gusts harder in them.':'');}
      else if(lo>LIM[3]){cls='skip';head='Too much wind';sub=lo+' to '+hi+' kt all day. More than most riders want.';dir=meanDir(rows)}
      else{cls='skip';head='Not enough wind';sub='Peaks at '+hi+' kt. You want about '+LIM[0]+' kt or more, even on a foil.';dir=meanDir(rows)}
      if(day===bdaDay)todayCall=[head,sub];
      o+='<div class="wcard"><p class="sbig '+cls+'">'+head+'</p><p class="wsyn">'+sub+'</p><div class="shours">'+rows.map(r=>'<div class="shr '+band(r.k)+'"><span>'+hr(r.h)+'</span><b>'+Math.round(r.k)+'</b><i style="transform:rotate('+((r.dir+180)%360)+'deg)" title="From the '+pt(r.dir)+'">↑</i><span>'+pt(r.dir)+'</span></div>').join('')+'</div>'
        +'<div class="skey"><span><i style="background:#2e1a66"></i>Too light</span><span><i style="background:#16356b"></i>Light</span><span><i style="background:#2af0d9"></i>Best</span><span><i style="background:#ff4fa3"></i>Strong</span><span><i style="background:#7a1030"></i>Too much</span></div>'
        +'<p class="wsrc">Knots, from this morning&#39;s forecast. Arrows show where the wind is blowing to. This is a forecast, not a live reading: gusts and lulls at the beach will differ.</p></div>';
      const good=SPOTS.filter(s=>inArc(dir,s[2],s[3])), rest=SPOTS.filter(s=>!inArc(dir,s[2],s[3]));
      o+='<div class="wcard"><h3>Where it works when the wind is '+pt(dir)+'</h3>'+(good.length?good.map(s=>spotRow(s,dir,true)).join(''):'<p class="wsyn">No spot on the list is known to work in this direction.</p>')
        +(rest.length?'<details><summary>The other '+rest.length+' spots</summary>'+rest.map(s=>spotRow(s,dir,false)).join('')+'</details>':'')+'</div>';
    }
    const td=(W.tides||[]).find(x=>x.date===day), info=(W.days||[]).find(x=>x.date===day)||{};
    o+='<div class="wcard"><h3>Before you go</h3><ul>'
      +(td&&(td.events||[]).length?'<li>Tides: '+td.events.map(e=>esc(e.kind)+' '+esc(e.time)).join(', ')+'. Several spots launch more easily at lower tides.</li>':'')
      +(W.climate&&W.climate.sea_surface?'<li>Sea temperature '+esc(W.climate.sea_surface)+'.</li>':'')
      +(info.sunset?'<li>Sunset '+esc(info.sunset)+'. Be off the water before it.</li>':'')
      +'<li>Never ride alone, and tell someone where you are going.</li><li>Give swimmers and beachgoers a wide berth. Access to these beaches depends on it.</li><li>If in doubt, do not go out.</li></ul>'
      +'<p class="wsrc">Spot directions and notes follow the <a href="https://www.bermudakitesurfing.com/spotguide" target="_blank" rel="noopener" style="color:#2af0d9">Bermuda Kitesurfing spot guide</a>, written by local riders. Wind limits and kite sizes are rough figures for an average rider: your weight, board and skill change them.</p></div>';
    el.innerHTML=o;
  }
  el.addEventListener('click',e=>{const b=e.target.closest('button[data-d]');if(b){day=b.dataset.d;paint()}});
  paint();
  const tw=document.getElementById('td-wind'); if(tw&&todayCall){tw.hidden=false;tw.innerHTML='<h3>Wind sports</h3><p><b>'+esc(todayCall[0])+'</b></p><p class="tmuted">'+esc(todayCall[1])+'</p><button type="button" data-go="sports">Hour by hour and where it works</button>';}
})();

// ---- Sports tab switch. Wind sports is always there. Each other sport turns its own button on (hubSportOn) once its
// data has loaded, so a sport with no data never shows an empty view. hubShowSport flips the view and, when asked,
// puts the sport in the page address so a link can open it directly.
(function(){
  const sw=document.getElementById('spsw'); if(!sw)return;
  const ids={wind:'sp',pb:'pb',yoga:'yg',snorkel:'snk',scuba:'scu'}, tags={wind:'sports',pb:'pickleball',yoga:'yoga',snorkel:'snorkel',scuba:'scuba'}, on={wind:true};
  window.hubSport=window.hubSport||'wind';
  // three groups sit above the sport buttons, and only the sports of the chosen group are shown
  const GR={water:['wind','snorkel','scuba','sailing','powerboats'],land:['pb','running','cycling','triathlon','golf'],fit:['yoga','dance','crossfit','gyms']}, GN={water:'On the water',land:'On land',fit:'Fitness and classes'};
  const grOf=k=>Object.keys(GR).find(g=>GR[g].indexOf(k)>-1)||'land';
  const gb=document.createElement('div'); gb.className='xchips'; gb.id='spgr'; gb.setAttribute('role','group'); gb.setAttribute('aria-label','Kind of sport'); gb.style.marginBottom='10px'; sw.parentNode.insertBefore(gb,sw);
  let grNow='water';
  const paintG=g=>{grNow=g; gb.innerHTML=Object.keys(GR).map(k=>'<button type="button" data-g="'+k+'" aria-pressed="'+(k===g)+'">'+GN[k]+'</button>').join(''); sw.querySelectorAll('button').forEach(b=>{b.style.display=grOf(b.dataset.s)===g?'':'none'})};
  gb.addEventListener('click',e=>{const b=e.target.closest('button[data-g]'); if(!b)return; const first=(GR[b.dataset.g]||[]).find(k=>on[k]); if(first)window.hubShowSport(first,true); else paintG(b.dataset.g)});
  window.hubShowSport=function(which,setHash){ if(!on[which])which='wind'; window.hubSport=which; paintG(grOf(which));
    if(setHash&&window.hubUsed){const lb=sw.querySelector('button[data-s='+which+']'); window.hubUsed('sport',which,lb?lb.textContent:which)}
    Object.keys(ids).forEach(k=>{const e=document.getElementById(ids[k]);if(e)e.hidden=k!==which});
    sw.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===which?'true':'false'));
    if(setHash)location.hash=tags[which]};
  window.hubSportTags=tags;
  // a section built from data adds itself here: its key is also its address ending
  window.hubSportAdd=function(key,label,elId){ ids[key]=elId; tags[key]=key; const b=document.createElement('button'); b.type='button'; b.dataset.s=key; b.setAttribute('aria-pressed','false'); b.hidden=true; b.textContent=label; sw.appendChild(b); paintG(grNow); };
  window.hubSportOn=function(which){ on[which]=true; const b=sw.querySelector('button[data-s='+which+']'); if(b)b.hidden=false; sw.hidden=false;
    if(window.hubSport===which)window.hubShowSport(which,false)};
  sw.addEventListener('click',e=>{const b=e.target.closest('button[data-s]');if(b)window.hubShowSport(b.dataset.s,true)});
})();

// ---- Sports tab, second group: pickleball. Where to play, the regular drop in sessions, what is coming up, and a
// call on outdoor play worked out from the same hourly forecast as wind sports. The venues, sessions and events
// are kept by hand in events/data/pickleball.json (pickleball-data), read from the Pickleball Association of
// Bermuda website. The switch at the top of the tab is the shared code just above.
(function(){
  const el=document.getElementById('pb'); if(!el||!window.hubSportOn)return;
  let P={}, W={};
  try{P=JSON.parse(document.getElementById('pickleball-data').textContent)}catch(e){}
  try{W=JSON.parse(document.getElementById('weather-data').textContent)}catch(e){}
  if(!(P.venues||[]).length)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const now=new Date(), bdaDay=now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), bdaHour=+now.toLocaleTimeString('en-GB',{timeZone:'Atlantic/Bermuda',hour:'2-digit',hour12:false}).slice(0,2);
  const hr=h=>(h%12||12)+(h<12?'am':'pm'), t12=t=>{const h=+t.slice(0,2), m=t.slice(3,5);return (h%12||12)+(m==='00'?'':':'+m)+(h<12?'am':'pm')};
  const addDays=(d,n)=>{const x=new Date(d+'T12:00:00Z');x.setUTCDate(x.getUTCDate()+n);return x.toISOString().slice(0,10)};
  const dow=d=>new Date(d+'T12:00:00Z').getUTCDay();
  const longDay=d=>new Date(d+'T12:00:00Z').toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'short',timeZone:'UTC'});
  const shortDay=d=>d===bdaDay?'Today':new Date(d+'T12:00:00Z').toLocaleDateString('en-GB',{weekday:'short',day:'numeric',timeZone:'UTC'});
  // Outdoor play, hour by hour from 7am to 9pm. Knots: comfortable under CALM, playable up to BREEZY, and above
  // that the ball goes where the wind wants. An hour counts as wet when rain is likely or already falling.
  const CALM=10, BREEZY=15;
  const kind=r=>(r.rain>=70||r.mm>=0.5)?'wet':r.k<CALM?'good':r.k<=BREEZY?'breezy':'windy';
  const cls={good:'prime',breezy:'ok',windy:'strong',wet:'over'};
  const dates=[...new Set((W.hourly||[]).map(r=>r.t.slice(0,10)))].filter(d=>d>=bdaDay).slice(0,5);
  let day=dates[0]||bdaDay, filt='all', who='all';
  const hoursFor=d=>(W.hourly||[]).filter(r=>r.t.slice(0,10)===d&&r.wind!=null).map(r=>({h:+r.t.slice(11,13),k:r.wind,rain:r.rain||0,mm:r.mm||0})).filter(r=>r.h>=7&&r.h<21&&(d!==bdaDay||r.h>=bdaHour));
  function run(rows,ok){let best=[],cur=[];for(const r of rows){if(ok(kind(r)))cur.push(r);else{if(cur.length>best.length)best=cur;cur=[]}}if(cur.length>best.length)best=cur;return best}
  const indoor=(P.venues||[]).filter(v=>v.indoor).map(v=>v.name);
  function callFor(d){
    const rows=hoursFor(d); if(!rows.length)return null;
    const lo=Math.round(Math.min(...rows.map(r=>r.k))), hi=Math.round(Math.max(...rows.map(r=>r.k))), span=w=>hr(w[0].h)+' to '+hr(w[w.length-1].h+1);
    const good=run(rows,k=>k==='good'), fair=run(rows,k=>k==='good'||k==='breezy'), wet=rows.filter(r=>kind(r)==='wet').length;
    const inside=indoor.length?' '+indoor.join(' and ')+(indoor.length>1?' are':' is')+' indoors.':'';
    if(good.length>=2)return {rows:rows,cls:'go',head:'Good for outdoor play: '+span(good),sub:'Light wind, '+Math.round(Math.min(...good.map(r=>r.k)))+' to '+Math.round(Math.max(...good.map(r=>r.k)))+' kt.'+(wet?' Showers at other times of the day.':'')};
    if(fair.length>=2)return {rows:rows,cls:'maybe',head:'Breezy but playable: '+span(fair),sub:'Wind '+Math.round(Math.min(...fair.map(r=>r.k)))+' to '+Math.round(Math.max(...fair.map(r=>r.k)))+' kt. Expect the ball to drift: lobs and soft dinks suffer most.'+inside};
    if(wet>rows.length/2)return {rows:rows,cls:'skip',head:'A wet one: play indoors',sub:'Showers are likely for most of the day, and outdoor courts are slippery when wet.'+inside};
    return {rows:rows,cls:'skip',head:'Too windy outside: play indoors',sub:'Wind '+(lo===hi?hi:lo+' to '+hi)+' kt '+(d===bdaDay?'for the rest of the day':'all day')+'. The ball will go where the wind wants.'+inside};
  }
  const sessionsOn=(d,all)=>(P.sessions||[]).filter(s=>(all||who==='all'||s.venue===who)&&s.day===dow(d)&&(d!==bdaDay||+s.end.slice(0,2)>bdaHour)).sort((a,b)=>a.start<b.start?-1:1);
  const tag=v=>(v.indoor?'<span class="pbtag in">Indoor</span>':'')+(v.access==='public'?'<span class="pbtag pub">Public</span>':'<span class="pbtag">Members or guests</span>');
  const venueRow=v=>'<div class="pbv"><h4>'+esc(v.name)+tag(v)+'</h4><p>'+esc(v.parish)+(v.courts?', '+v.courts+(v.courts===1?' court':' courts'):'')+(v.hours?'. '+esc(v.hours):'')+'.</p>'
    +(v.note?'<p>'+esc(v.note)+'</p>':'')+(v.fee?'<p><b>Cost:</b> '+esc(v.fee)+'</p>':'')+(v.book?'<p><b>Booking:</b> '+esc(v.book)+'</p>':'')
    +'<div class="wlinks">'+(v.phone?'<a href="tel:+1'+v.phone.replace(/[^0-9]/g,'')+'">'+esc(v.phone)+'</a>':'')+(v.site?'<a href="'+esc(v.site)+'" target="_blank" rel="noopener">Website</a>':'')
    +'<a href="https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(v.name+', '+v.address+', Bermuda')+'" target="_blank" rel="noopener">Map</a></div></div>';
  function paint(){
    const A=P.pab||{};
    let o='<h2 class="xtitle">Pickleball</h2><p class="xlead">Where to play, when the drop in games are, and whether the wind will let you play outside.</p>';
    if(P.stale)o+='<div class="swarn">These details were last checked on '+esc(P.asof)+' and may be out of date. Confirm with the venue.</div>';
    // one button per venue plus All: picking one narrows the sessions, the events and the details to that place
    const short=n=>n.replace(' Tennis and Pickleball Club','').replace(' and Tennis Club','').replace(' Tennis Stadium','').replace(' Squash and Wellness','').replace(' at Newstead','').replace(' Resort','').replace(' Bermuda','');
    const one=who==='all'?null:(P.venues||[]).find(v=>v.name===who);
    o+='<div class="xchips" id="pbwho" style="margin-bottom:8px">'+[['all','All venues']].concat(P.venues.map(v=>[v.name,v.short||short(v.name)])).map(x=>'<button type="button" data-w="'+esc(x[0])+'" aria-pressed="'+(x[0]===who)+'">'+esc(x[1])+'</button>').join('')+'</div>';
    if(one)o+='<div class="wcard">'+venueRow(one)+'</div>';
    if(dates.length&&!(one&&one.indoor)){
      const c=callFor(day);
      o+='<div class="xchips" id="pbdays">'+dates.map(d=>'<button type="button" data-d="'+d+'" aria-pressed="'+(d===day)+'">'+shortDay(d)+'</button>').join('')+'</div>';
      if(!c)o+='<div class="wcard"><p class="sbig skip">No playing hours left in this forecast.</p><p class="wsyn">Pick another day.</p></div>';
      else{const info=(W.days||[]).find(x=>x.date===day)||{};
        o+='<div class="wcard"><p class="sbig '+c.cls+'">'+c.head+'</p><p class="wsyn">'+esc(c.sub)+'</p><div class="shours">'+c.rows.map(r=>'<div class="shr '+cls[kind(r)]+'"><span>'+hr(r.h)+'</span><b>'+Math.round(r.k)+'</b><span>kt</span><span>'+Math.round(r.rain)+'%</span></div>').join('')+'</div>'
          +'<div class="skey"><span><i style="background:#2af0d9"></i>Good</span><span><i style="background:#16356b"></i>Breezy</span><span><i style="background:#ff4fa3"></i>Windy</span><span><i style="background:#7a1030"></i>Wet</span></div>'
          +'<p class="wsrc">Wind in knots and the chance of rain, from this morning&#39;s forecast. A rough guide: under '+CALM+' kt is comfortable, up to '+BREEZY+' kt is playable, more than that is hard work.'+(info.sunset?' Sunset is at '+esc(info.sunset)+': after that you need a lit court.':'')+'</p></div>';}
    }
    const week=[]; for(let i=0;i<8;i++){const d=addDays(bdaDay,i), ss=sessionsOn(d); if(ss.length)week.push([d,ss])}
    o+='<div class="wcard"><h3>Drop in this week</h3>'+(week.length?week.map(x=>'<div class="pbd"><b>'+(x[0]===bdaDay?'Today, ':'')+esc(longDay(x[0]))+'</b><ul class="tlist">'+x[1].map(s=>'<li><b>'+t12(s.start)+' to '+t12(s.end)+': '+esc(s.name)+'</b><span>'+esc(s.venue)+'. '+esc(s.level)+'. '+esc(s.cost)+'. Run by '+esc(s.by)+'.</span></li>').join('')+'</ul></div>').join(''):'<p class="wsyn">'+(one?'No regular drop in sessions are listed here. Ring the venue to book a court.':'No regular sessions listed.')+'</p>')
      +(one&&one.name!=='WER Joell Tennis Stadium'?'':(A.mixers?'<p class="pbnote"><b>Association mixers:</b> '+esc(A.mixers)+'</p>':'')+(A.chat?'<p class="pbnote">'+esc(A.chat)+'</p>':''))
      +'<p class="wsrc">Regular weekly sessions as the association lists them. They move for weather, holidays and tournaments, so check before you travel.</p></div>';
    const ev=(P.events||[]).filter(e=>e.end>=bdaDay&&(!one||e.venue===who)).sort((a,b)=>a.start<b.start?-1:1);
    if(ev.length)o+='<div class="wcard"><h3>Coming up</h3>'+ev.map(e=>'<div class="pbv"><h4>'+esc(e.name)+(e.start<=bdaDay?'<span class="pbtag pub">On now</span>':'')+'</h4><p>'+esc(longDay(e.start))+' to '+esc(longDay(e.end))+', '+esc(e.venue)+'.</p>'+(e.note?'<p>'+esc(e.note)+'</p>':'')+(e.url?'<div class="wlinks"><a href="'+esc(e.url)+'" target="_blank" rel="noopener">Details</a></div>':'')+'</div>').join('')+'</div>';
    const vs=(P.venues||[]).filter(v=>filt==='all'||(filt==='public'&&v.access==='public')||(filt==='indoor'&&v.indoor)||(filt==='members'&&v.access!=='public'));
    if(!one)o+='<div class="wcard"><h3>Where to play</h3><div class="xchips" id="pbfilt" style="margin:6px 0 4px">'+[['all','All '+P.venues.length],['public','Public'],['indoor','Indoor'],['members','Members and resorts']].map(x=>'<button type="button" data-f="'+x[0]+'" aria-pressed="'+(x[0]===filt)+'">'+x[1]+'</button>').join('')+'</div>'+vs.map(venueRow).join('')+'</div>';
    if(!one)o+='<div class="wcard"><h3>New to it, or want to get better</h3>'
      +(A.membership?'<p class="pbnote"><b>Join the association:</b> '+esc(A.membership)+'</p>':'')
      +((P.coaches||[]).length?'<p class="pbnote"><b>Lessons and clinics:</b></p><ul class="tlist">'+P.coaches.map(c=>'<li><b>'+esc(c.name)+'</b><span>'+esc(c.what)+'</span></li>').join('')+'</ul>':'')
      +(A.league?'<p class="pbnote"><b>League:</b> '+esc(A.league)+'</p>':'')
      +'<div class="wlinks" style="margin-top:10px">'+(A.training?'<a href="'+esc(A.training)+'" target="_blank" rel="noopener">Coach contacts</a>':'')+(A.join?'<a href="'+esc(A.join)+'" target="_blank" rel="noopener">Membership</a>':'')+(A.rules?'<a href="'+esc(A.rules)+'" target="_blank" rel="noopener">Rules and ratings</a>':'')+(A.league_url?'<a href="'+esc(A.league_url)+'" target="_blank" rel="noopener">League</a>':'')+(A.instagram?'<a href="'+esc(A.instagram)+'" target="_blank" rel="noopener">Instagram</a>':'')+'</div>'
      +'<p class="wsrc">Venues, sessions and prices are from the <a href="'+esc((P.source||{}).url||'')+'" target="_blank" rel="noopener" style="color:#2af0d9">'+esc((P.source||{}).name||'')+'</a> website, read on '+esc(P.asof)+'. '+(A.email?'Corrections go to them at '+esc(A.email)+'.':'')+'</p></div>';
    el.innerHTML=o;
  }
  el.addEventListener('click',e=>{const b=e.target.closest('button[data-d]'), f=e.target.closest('button[data-f]'), w=e.target.closest('#pbwho button[data-w]');if(w){who=w.dataset.w;paint()}else if(b){day=b.dataset.d;paint()}else if(f){filt=f.dataset.f;paint()}});
  paint();
  window.hubSportOn('pb');
  // Today: one card with the outdoor call and what is left of today&#39;s sessions
  const tp=document.getElementById('td-pb'), c0=dates.length?callFor(bdaDay):null, s0=sessionsOn(bdaDay,true);
  if(tp&&(c0||s0.length)){tp.hidden=false;
    tp.innerHTML='<h3>Pickleball</h3>'+(c0?'<p><b>'+esc(c0.head)+'</b></p>':'')+(s0.length?'<p class="tmuted">'+s0.map(s=>t12(s.start)+' '+esc(s.name).toLowerCase()+' at '+esc(s.venue)).join('. ')+'.</p>':(c0?'<p class="tmuted">'+esc(c0.sub)+'</p>':''))+'<button type="button" data-go="sports" id="td-pbgo">Courts, sessions and the hour by hour</button>';
    document.getElementById('td-pbgo').addEventListener('click',()=>{window.hubSport='pb';window.hubShowSport('pb',false)});}
})();

// ---- Sports tab, third group: yoga. The classes on each day across the studios and hotels whose timetables could
// be read, special sessions coming up, and a directory of every studio and hotel with a link to its own schedule.
// Kept by hand in events/data/yoga.json (yoga-data), read from each studio&#39;s own website.
(function(){
  const el=document.getElementById('yg'); if(!el||!window.hubSportOn)return;
  let Y={}; try{Y=JSON.parse(document.getElementById('yoga-data').textContent)}catch(e){}
  if(!(Y.places||[]).length)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const now=new Date(), bdaDay=now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), bdaTime=now.toLocaleTimeString('en-GB',{timeZone:'Atlantic/Bermuda',hour:'2-digit',minute:'2-digit',hour12:false}).slice(0,5);
  const t12=t=>{const h=+t.slice(0,2), m=t.slice(3,5);return (h%12||12)+(m==='00'?'':':'+m)+(h<12?'am':'pm')};
  const addDays=(d,n)=>{const x=new Date(d+'T12:00:00Z');x.setUTCDate(x.getUTCDate()+n);return x.toISOString().slice(0,10)};
  const dow=d=>new Date(d+'T12:00:00Z').getUTCDay();
  const longDay=d=>new Date(d+'T12:00:00Z').toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'short',timeZone:'UTC'});
  const shortDay=d=>d===bdaDay?'Today':new Date(d+'T12:00:00Z').toLocaleDateString('en-GB',{weekday:'short',day:'numeric',timeZone:'UTC'});
  const PL={}; Y.places.forEach(p=>{PL[p.id]=p});
  const dates=[]; for(let i=0;i<7;i++)dates.push(addDays(bdaDay,i));
  let day=bdaDay, filt='all', who='all';
  // everything on a given date: the weekly classes for that weekday, plus any dated special session
  const onDay=d=>(Y.sessions||[]).filter(s=>s.day===dow(d)&&(!s.until||d<=s.until)).map(s=>Object.assign({},s))
    .concat((Y.events||[]).filter(e=>e.date===d).map(e=>Object.assign({special:true},e)))
    .concat((Y.live||[]).filter(e=>e.date===d).map(e=>{const p=PL[e.p]||{}, v=(e.venue||'').toLowerCase(), n=(p.name||'').toLowerCase();return Object.assign({},e,{note:e.venue&&v&&n.indexOf(v)<0&&v.indexOf(n.split(' ')[0])<0?'At '+e.venue:''})}))
    .filter(s=>d!==bdaDay||s.end>bdaTime).sort((a,b)=>a.start<b.start?-1:a.start>b.start?1:0);
  const row=s=>{const p=PL[s.p]||{};return '<tr><td>'+t12(s.start)+'</td><td><b>'+esc(s.name)+(s.special?'<span class="pbtag in">Special</span>':'')+'</b><span>'+esc(p.name||'')+', to '+t12(s.end)+(s.with?'. With '+esc(s.with):'')+(s.cost?'. '+esc(s.cost):'')+(s.note?'. '+esc(s.note):'')+'</span></td></tr>'};
  const placeRow=p=>'<div class="pbv"><h4>'+esc(p.name)+(p.kind==='hotel'?'<span class="pbtag in">Hotel</span>':'<span class="pbtag pub">Studio</span>')+(p.full?'':'<span class="pbtag">See their site</span>')+'</h4><div class="gfacts">'+[['Where',p.address],['To join in',p.price],['Booking',p.book]].map(f=>f[1]?'<div class="gfact"><span>'+f[0]+'</span><b>'+esc(f[1])+'</b></div>':'').join('')+'</div>'
    +(p.note?'<p>'+esc(p.note)+'</p>':'')
    +'<div class="wlinks">'+(p.site?'<a href="'+esc(p.site)+'" target="_blank" rel="noopener">'+(p.full?'Website':'Their schedule')+'</a>':'')+(p.insta?'<a href="'+esc(p.insta)+'" target="_blank" rel="noopener">Instagram</a>':'')
    +'<a href="https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(p.name+', '+p.address+', Bermuda')+'" target="_blank" rel="noopener">Map</a></div></div>';
  function paint(){
    const list=onDay(day).filter(s=>who==='all'||s.p===who), one=PL[who], listed=Y.places.filter(p=>p.full).map(p=>p.name), unlisted=Y.places.filter(p=>!p.full).map(p=>p.name);
    let o='<h2 class="xtitle">Yoga</h2><p class="xlead">Classes across the island by day, special sessions coming up, and every studio and hotel with a link to its own schedule.</p>';
    if(Y.stale)o+='<div class="swarn">These details were last checked on '+esc(Y.asof)+' and may be out of date. Confirm with the studio.</div>';
    o+='<div class="xchips" id="ygdays" style="margin-bottom:8px">'+dates.map(d=>'<button type="button" data-d="'+d+'" aria-pressed="'+(d===day)+'">'+shortDay(d)+'</button>').join('')+'</div>';
    o+='<div class="xchips" id="ygwho">'+[['all','All studios']].concat(Y.places.map(p=>[p.id,p.short||p.name])).map(x=>'<button type="button" data-w="'+esc(x[0])+'" aria-pressed="'+(x[0]===who)+'">'+esc(x[1])+'</button>').join('')+'</div>';
    o+='<div class="wcard"><h3>'+(one?esc(one.name)+': ':'')+(day===bdaDay?(one?'still to come today':'Still to come today'):esc(longDay(day)))+'</h3>'+(one&&!one.full?'<p class="wsyn">'+esc(one.name)+' publishes no fixed timetable. Use the link to its own schedule below.</p>':list.length?'<table class="ctt">'+list.map(row).join('')+'</table>':'<p class="wsyn">'+(day===bdaDay?'Nothing more today in the timetables listed here.':'Nothing in the timetables listed here.')+'</p>')
      +(one?'':'<p class="wsrc">Timetables listed: '+esc(listed.join(', '))+'.'+(unlisted.length?' Not listed, because they publish no fixed timetable: '+esc(unlisted.join(', '))+'. Use the links below for those.':'')+(Y.live_read?' Classes from the studios&#39; booking service were read on '+esc(Y.live_read)+' and cover the next week only.':'')+' Classes move for holidays and teachers&#39; leave, so check before you travel.</p>')+'</div>';
    const ev=(Y.events||[]).filter(e=>e.date>=bdaDay&&(who==='all'||e.p===who)).sort((a,b)=>a.date<b.date?-1:1).slice(0,8);
    if(ev.length)o+='<div class="wcard"><h3>Special sessions coming up</h3><ul class="tlist">'+ev.map(e=>{const p=PL[e.p]||{};return '<li><b>'+esc(longDay(e.date))+', '+t12(e.start)+': '+esc(e.name)+'</b><span>'+esc(p.name||'')+', '+esc(p.area||'')+(e.cost?'. '+esc(e.cost):'')+'.</span></li>'}).join('')+'</ul>'+(Y.monthly?'<p class="pbnote">'+esc(Y.monthly)+'</p>':'')+'</div>';
    const ps=one?[one]:Y.places.filter(p=>filt==='all'||p.kind===filt);
    o+='<div class="wcard"><h3>'+(one?'About '+esc(one.name):'Studios and hotels')+'</h3><div class="xchips" id="ygfilt" style="margin:6px 0 4px;'+(one?'display:none':'')+'">'+[['all','All '+Y.places.length],['studio','Studios'],['hotel','Hotels']].map(x=>'<button type="button" data-f="'+x[0]+'" aria-pressed="'+(x[0]===filt)+'">'+x[1]+'</button>').join('')+'</div>'+ps.map(placeRow).join('')
      +'<p class="wsrc">Read from each studio&#39;s or hotel&#39;s own website on '+esc(Y.asof)+'. Facebook and Instagram pages were not read.</p></div>';
    el.innerHTML=o;
  }
  el.addEventListener('click',e=>{const b=e.target.closest('button[data-d]'), f=e.target.closest('button[data-f]'), w=e.target.closest('button[data-w]');if(w){who=w.dataset.w;paint()}else if(b){day=b.dataset.d;paint()}else if(f){filt=f.dataset.f;paint()}});
  paint();
  window.hubSportOn('yoga');
  // Today: the next classes still to come today, or tomorrow&#39;s first ones once today is done
  const ty=document.getElementById('td-yg'); if(ty){
    let d0=bdaDay, l0=onDay(d0); if(!l0.length){d0=addDays(bdaDay,1);l0=onDay(d0)}
    if(l0.length){ty.hidden=false;
      ty.innerHTML='<h3>Yoga</h3><p><b>'+(d0===bdaDay?'Still to come today':'Tomorrow')+'</b></p><ul class="tlist">'+l0.slice(0,3).map(s=>'<li><b>'+t12(s.start)+' '+esc(s.name)+'</b><span>'+esc((PL[s.p]||{}).name||'')+'</span></li>').join('')+'</ul><button type="button" data-go="sports" id="td-yggo">All classes and studios</button>';
      document.getElementById('td-yggo').addEventListener('click',()=>{window.hubSport='yoga';window.hubShowSport('yoga',false)});}
  }
})();

// ---- Sports tab, fourth and fifth groups: snorkel and scuba. Snorkel is places you can swim to from a beach; scuba is
// sites you need a boat for. Spots, operators and notes are kept by hand in events/data/dive.json (dive-data). The
// snorkel beaches and the wrecks are the same ones Explore holds, linked by id, so their positions and the compass
// bearing each beach faces come from explore-data. The calls use the hourly wind forecast the morning run saves.
(function(){
  const sn=document.getElementById('snk'), sc=document.getElementById('scu'); if(!sn||!sc||!window.hubSportOn)return;
  let V={}, W={}, X={};
  try{V=JSON.parse(document.getElementById('dive-data').textContent)}catch(e){}
  try{W=JSON.parse(document.getElementById('weather-data').textContent)}catch(e){}
  try{X=JSON.parse(document.getElementById('explore-data').textContent)}catch(e){}
  if(!(V.snorkel||[]).length&&!(V.operators||[]).length)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const SITE={}; (X.sites||[]).forEach(s=>{SITE[s.id]=s});
  const pts16=['N','NNE','NE','ENE','E','ESE','SE','SSE','S','SSW','SW','WSW','W','WNW','NW','NNW'], pt=d=>pts16[Math.round(d/22.5)%16];
  const now=new Date(), bdaDay=now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), bdaHour=+now.toLocaleTimeString('en-GB',{timeZone:'Atlantic/Bermuda',hour:'2-digit',hour12:false}).slice(0,2);
  const dates=[...new Set((W.hourly||[]).map(r=>r.t.slice(0,10)))].filter(d=>d>=bdaDay).slice(0,5);
  const shortDay=d=>d===bdaDay?'Today':new Date(d+'T12:00:00Z').toLocaleDateString('en-GB',{weekday:'short',day:'numeric',timeZone:'UTC'});
  // the daylight wind for a day: average strength and average direction
  function windFor(d){const info=(W.days||[]).find(x=>x.date===d)||{}, up=info.sunrise?+info.sunrise.slice(0,2)+1:7, dn=info.sunset?+info.sunset.slice(0,2):18;
    const rows=(W.hourly||[]).filter(r=>r.t.slice(0,10)===d&&r.wind!=null&&r.dir!=null).map(r=>({h:+r.t.slice(11,13),k:r.wind,dir:r.dir})).filter(r=>r.h>=up&&r.h<dn&&(d!==bdaDay||r.h>=bdaHour));
    if(!rows.length)return null;
    const sx=rows.reduce((t,r)=>t+Math.sin(r.dir*Math.PI/180),0), cx=rows.reduce((t,r)=>t+Math.cos(r.dir*Math.PI/180),0);
    return {k:rows.reduce((t,r)=>t+r.k,0)/rows.length, hi:Math.max(...rows.map(r=>r.k)), dir:(Math.atan2(sx,cx)*180/Math.PI+360)%360}}
  const off=(a,b)=>{const x=Math.abs(a-b)%360;return x>180?360-x:x};
  // how a beach sits to the wind: onto the beach within 60 degrees of the way it faces means chop and cloudy water
  function rate(site,w){ if(!w||site.faces==null)return {r:1,c:'maybe',t:'No forecast for this day'};
    if(w.k<8)return {r:0,c:'go',t:'Light wind, should be calm'};
    const on=off(w.dir,site.faces)<=60;
    if(!on)return {r:0,c:'go',t:'Sheltered from the '+pt(w.dir)+' wind'};
    return w.k<15?{r:1,c:'maybe',t:'Wind onto the beach, expect some chop'}:{r:2,c:'skip',t:'Wind straight onto the beach, rough and cloudy'}}
  const mapLink=(lat,lon)=>'https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(lat+','+lon);
  function toExplore(name){go('explore');const el=document.getElementById('xfind');if(el){el.value=name;el.dispatchEvent(new Event('input',{bubbles:true}))}}
  // A place opens in its own sheet right here (the same sheet Explore uses, with its Deep dive button), so nobody
  // is sent to another tab to hunt for it.
  const openPlace=id=>{if(window.hubOpenPlace&&SITE[id])window.hubOpenPlace(id);else if(SITE[id])toExplore(SITE[id].name)};
  // The maps (GitHub Pages copy only, like the Explore map). A map is rebuilt each time its section is painted,
  // once the section is on screen. Each pin carries the colour of the call for the chosen day.
  const mapLive=location.hostname.endsWith('github.io')||location.hostname==='localhost'||location.hostname==='127.0.0.1'||location.protocol==='file:';
  const MAPS={}, WAIT={}, TONE={go:'#2af0d9',maybe:'#ffc83d',skip:'#ff4fa3',op:'#ffffff'};
  const mapBox=id=>mapLive?'<div class="xmapbox" style="margin-top:10px"><div class="smap" id="'+id+'" role="application" aria-label="Map"></div></div>':'';
  function drawMap(id,pins){
    if(!mapLive||!window.hubLeaflet||!pins.length)return;
    const make=()=>{const box=document.getElementById(id); if(!box||box.offsetParent===null)return false;
      window.hubLeaflet(()=>{const b=document.getElementById(id); if(!b||b.offsetParent===null||b.classList.contains('leaflet-container'))return;
        if(MAPS[id]){try{MAPS[id].remove()}catch(e){}}
        const m=L.map(id,{zoomControl:true,minZoom:10,maxZoom:18,maxBounds:[[31.85,-65.6],[32.8,-63.95]],maxBoundsViscosity:0.3});
        L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; OpenStreetMap contributors'}).addTo(m);
        b.classList.add('xdark');
        pins.forEach(p=>{const mk=L.circleMarker([p.lat,p.lon],{radius:p.c==='op'?7:10,color:'#170f3a',weight:2,fillColor:TONE[p.c]||'#2af0d9',fillOpacity:1}).addTo(m);
          mk.bindTooltip(p.label,{direction:'top',offset:[0,-8],className:'xtip'});
          if(p.id)mk.on('click',()=>openPlace(p.id));else if(p.pop)mk.bindPopup(p.pop)});
        m.fitBounds(pins.map(p=>[p.lat,p.lon]),{padding:[34,34],maxZoom:14});
        MAPS[id]=m; setTimeout(()=>m.invalidateSize(),250);});
      return true};
    clearInterval(WAIT[id]); if(!make())WAIT[id]=setInterval(()=>{if(make())clearInterval(WAIT[id])},500);
  }
  let dayS=dates[0]||bdaDay, dayC=dates[0]||bdaDay;
  const chips=(id,day)=>dates.length?'<div class="xchips" id="'+id+'">'+dates.map(d=>'<button type="button" data-d="'+d+'" aria-pressed="'+(d===day)+'">'+shortDay(d)+'</button>').join('')+'</div>':'';
  function paintSnorkel(){
    const w=windFor(dayS), list=(V.snorkel||[]).map(s=>({s:s,site:SITE[s.id]})).filter(x=>x.site).map(x=>Object.assign(x,{rt:rate(x.site,w)})).sort((a,b)=>a.rt.r-b.rt.r);
    const good=list.filter(x=>x.rt.r===0);
    let o='<h2 class="xtitle">Snorkel</h2><p class="xlead">Places you can swim to from the beach, and which of them the wind leaves calm.</p>'+chips('snkdays',dayS);
    o+='<div class="wcard">'+(w?'<p class="sbig '+(good.length?'go':'skip')+'">'+(good.length?'Best bets: '+good.slice(0,3).map(x=>esc(x.site.name)).join(', '):'A rough day for snorkelling')+'</p><p class="wsyn">Wind from the '+pt(w.dir)+', about '+Math.round(w.k)+' kt in daylight, up to '+Math.round(w.hi)+' kt.'+(good.length?'':' Every beach on the list has the wind blowing onto it.')+'</p>':'<p class="sbig skip">No daylight left in this forecast.</p><p class="wsyn">Pick another day.</p>')
      +'<p class="wsrc">Worked out from this morning&#39;s wind forecast and the way each beach faces. It does not know about swell, so look at the water before you get in.</p></div>';
    o+='<div class="wcard"><h3>The spots on the map</h3><p>Tap a pin for the place and its story.</p>'+mapBox('snkmap')+'<div class="skeyrow"><span><i style="background:#2af0d9"></i>Good</span><span><i style="background:#ffc83d"></i>Choppy</span><span><i style="background:#ff4fa3"></i>Rough</span></div></div>';
    o+='<div class="wcard"><h3>Where to snorkel from shore</h3>'+list.map(x=>'<div class="pbv"><h4>'+esc(x.site.name)+'<span class="pbtag'+(x.rt.c==='go'?' pub':x.rt.c==='maybe'?' in':'')+'">'+(x.rt.c==='go'?'Good':x.rt.c==='maybe'?'Choppy':'Rough')+'</span></h4><p>'+esc(x.site.parish)+'. '+esc(x.rt.t)+'.</p><p>'+esc(x.s.note)+'</p><p><b>For:</b> '+esc(x.s.level)+'</p>'
      +'<div class="wlinks"><a href="'+mapLink(x.site.lat,x.site.lon)+'" target="_blank" rel="noopener">Map</a><a href="#explore" data-id="'+esc(x.site.id)+'">The full story</a></div></div>').join('')+'</div>';
    o+='<div class="wcard"><h3>Before you get in</h3><ul>'+(V.snorkel_tips||[]).map(t=>'<li>'+esc(t)+'</li>').join('')+(W.climate&&W.climate.sea_surface?'<li>Sea temperature '+esc(W.climate.sea_surface)+'.</li>':'')+'</ul></div>';
    sn.innerHTML=o;
    drawMap('snkmap',list.filter(x=>x.site.lat&&x.site.lon).map(x=>({lat:x.site.lat,lon:x.site.lon,c:x.rt.c,id:x.site.id,label:x.site.name+': '+(x.rt.c==='go'?'good':x.rt.c==='maybe'?'choppy':'rough')})));
  }
  function paintScuba(){
    const w=windFor(dayC);
    let head='No daylight left in this forecast.', cls='skip', sub='Pick another day.';
    if(w){ if(w.hi<12){cls='go';head='Good boat diving weather';sub='Light wind, about '+Math.round(w.k)+' kt from the '+pt(w.dir)+'.'}
      else if(w.hi<=18){cls='maybe';head='Lumpy, but trips usually run';sub='Wind '+Math.round(w.k)+' kt from the '+pt(w.dir)+', up to '+Math.round(w.hi)+' kt. Operators may pick a site on the sheltered side.'}
      else{cls='skip';head='Windy: call before you go';sub='Wind up to '+Math.round(w.hi)+' kt from the '+pt(w.dir)+'. Boat trips are often moved or cancelled in this.'} }
    let o='<h2 class="xtitle">Scuba</h2><p class="xlead">Boat dives: the operators, the wrecks they visit, and whether the weather suits.</p>'+chips('scudays',dayC);
    o+='<div class="wcard"><p class="sbig '+cls+'">'+head+'</p><p class="wsyn">'+esc(sub)+'</p><p class="wsrc">A rough rule from this morning&#39;s wind forecast: under 12 kt is easy, 12 to 18 kt is bumpy, more than that and trips often change. The operator decides on the day.</p></div>';
    o+='<div class="wcard"><h3>Dive operators</h3>'+(V.operators||[]).map(p=>'<div class="pbv"><h4>'+esc(p.name)+'</h4><p>'+esc(p.base)+'.</p><p>'+esc(p.note)+'</p><div class="wlinks">'+(p.phone?'<a href="tel:+1'+p.phone.replace(/[^0-9]/g,'')+'">'+esc(p.phone)+'</a>':'')+(p.site?'<a href="'+esc(p.site)+'" target="_blank" rel="noopener">Website</a>':'')+'<a href="'+mapLink(p.lat,p.lon)+'" target="_blank" rel="noopener">Map</a></div></div>').join('')+'</div>';
    const wr=(V.boat_sites||[]).map(id=>SITE[id]).filter(Boolean);
    if(wr.length)o+='<div class="wcard"><h3>Wrecks you dive from a boat</h3><p>Tap a wreck, on the map or by name, and its story opens right here. Deep dive inside it has the full history.</p>'+mapBox('scumap')
      +'<div class="skeyrow"><span><i style="background:'+TONE[cls]+'"></i>Wreck, coloured by the weather call for the day</span><span><i style="background:#ffffff"></i>Dive operator</span></div>'
      +'<div class="xchips" style="margin-top:10px">'+wr.map(s=>'<button type="button" data-id="'+esc(s.id)+'">'+esc(s.name)+'</button>').join('')+'</div></div>';
    o+='<div class="wcard"><h3>Good to know</h3><ul>'+(V.scuba_facts||[]).concat(V.scuba_tips||[]).map(t=>'<li>'+esc(t)+'</li>').join('')+(W.climate&&W.climate.sea_surface?'<li>Sea temperature now: '+esc(W.climate.sea_surface)+'.</li>':'')+'</ul><div class="wlinks" style="margin-top:8px"><a href="#explore" data-x="Hunting lionfish">Lionfish guide</a></div>'
      +'<p class="wsrc">Operators and prices from their own websites, checked on '+esc(V.asof)+'.'+(V.stale?' These details may be out of date.':'')+'</p></div>';
    sc.innerHTML=o;
    drawMap('scumap',wr.filter(s=>s.lat&&s.lon).map(s=>({lat:s.lat,lon:s.lon,c:cls,id:s.id,label:s.name+(s.approx?' (position approximate)':'')}))
      .concat((V.operators||[]).filter(p=>p.lat&&p.lon).map(p=>({lat:p.lat,lon:p.lon,c:'op',label:p.name,pop:'<b>'+esc(p.name)+'</b><br>'+esc(p.base)}))));
  }
  function onClick(e,which){const b=e.target.closest('button[data-d]'), x=e.target.closest('[data-x]'), pid=e.target.closest('[data-id]');
    if(pid){e.preventDefault();openPlace(pid.dataset.id)}
    else if(b){if(which==='s'){dayS=b.dataset.d;paintSnorkel()}else{dayC=b.dataset.d;paintScuba()}}
    else if(x){e.preventDefault();toExplore(x.dataset.x)}}
  sn.addEventListener('click',e=>onClick(e,'s')); sc.addEventListener('click',e=>onClick(e,'c'));
  if((V.snorkel||[]).length){paintSnorkel();window.hubSportOn('snorkel')}
  if((V.operators||[]).length){paintScuba();window.hubSportOn('scuba')}
})();

// ---- Sports tab, further groups: running, cycling, triathlon, sailing and power boats. All five are drawn by this
// one block from events/data/clubsports.json (clubsports-data), kept by hand: who runs the sport, the regular
// sessions, and the races. A race with an end date shows under Coming up until that date passes, then drops into
// The usual calendar with the rest.
(function(){
  if(!window.hubSportAdd||!window.hubSportOn)return;
  let C={}; try{C=JSON.parse(document.getElementById('clubsports-data').textContent)}catch(e){}
  if(!(C.sports||[]).length)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const bdaDay=new Date().toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), host=document.getElementById('sports');
  const link=(u,t)=>u?'<div class="wlinks"><a href="'+esc(u)+'" target="_blank" rel="noopener">'+t+'</a></div>':'';
  const evHTML=e=>'<div class="pbv"><h4>'+esc(e.name)+'</h4><p><b>'+esc(e.when)+'</b>'+(e.where?'. '+esc(e.where)+'.':'')+'</p>'+(e.note||[]).map(n=>'<p>'+esc(n)+'</p>').join('')+link(e.url,'Details and entry')+'</div>';
  // A sport may carry "courses" (golf): each gets its own button, and choosing one draws its facts, signature hole,
  // scorecard, tees and a satellite map of the course. The map needs the website (Leaflet and map tiles).
  const live=location.hostname.endsWith('github.io')||location.hostname==='localhost'||location.hostname==='127.0.0.1'||location.protocol==='file:';
  let gm=null;
  function courseHTML(c){
    const k=c.card||{}, n=(k.par||[]).length, sum=(a,i,j)=>a.slice(i,j).reduce((x,y)=>x+y,0);
    const fact=(h,v)=>v?'<div class="gfact"><span>'+h+'</span><b>'+esc(v)+'</b></div>':'';
    const row=(lab,a,i,j,tot)=>'<tr><td>'+lab+'</td>'+a.slice(i,j).map(x=>'<td>'+x+'</td>').join('')+'<td>'+(tot?'<b>'+sum(a,i,j)+'</b>':'')+'</td></tr>';
    const tbl=(i,j,lab)=>'<div class="gscroll"><table class="gcard"><tr><th>Hole</th>'+k.par.slice(i,j).map((x,h)=>'<th>'+(i+h+1)+'</th>').join('')+'<th>'+lab+'</th></tr>'+row('Yards',k.yds,i,j,true)+row('Par',k.par,i,j,true)+row('Index',k.hcp,i,j,false)+'</table></div>';
    let o='<div class="wcard"><h3>'+esc(c.name)+'</h3><p><b>'+esc(c.kind)+'</b></p><p>'+esc(c.what)+'</p><div class="gfacts">'+fact('Par',c.par)+fact('Yards',c.yards)+fact('Course rating',c.rating)+fact('Slope',c.slope)+fact('Designer',c.designer)+fact('Opened',c.opened)+fact('Green fee',c.fee)+fact('Greens',c.greens)+'</div>'+link(c.url,'Course website')+'</div>';
    if(c.sig)o+='<div class="wcard"><h3>Signature hole</h3><div class="pbv"><h4>'+esc(c.sig[0])+'</h4><p>'+esc(c.sig[1])+'</p></div>'+((c.more||[]).length?'<h3>Other holes to know</h3><ul>'+c.more.map(t=>'<li>'+esc(t)+'</li>').join('')+'</ul>':'')+'</div>';
    if(n)o+='<div class="wcard"><h3>Scorecard</h3><p class="wsyn">'+esc(k.tee)+'. Index is the stroke index: 1 is the hardest hole. Swipe the card sideways.</p>'+tbl(0,9,'Out')+(n>9?tbl(9,18,'In'):'')+'<p><b>Total: '+sum(k.yds,0,n)+' yards, par '+sum(k.par,0,n)+'</b>'+(k.note?'. '+esc(k.note):'')+'</p></div>';
    if((c.tees||[]).length)o+='<div class="wcard"><h3>Tees, rating and slope</h3><div class="gscroll"><table class="gcard"><tr><th>Tee</th><th>Yards</th><th>Rating</th><th>Slope</th></tr>'+c.tees.map(t=>'<tr><td>'+esc(t[0])+'</td><td>'+esc(t[1])+'</td><td>'+esc(t[2])+'</td><td>'+esc(t[3])+'</td></tr>').join('')+'</table></div><p class="wsyn">Rating is the score a scratch golfer should shoot. Slope runs from 55 to 155 and says how much harder the course gets for everyone else: 113 is average.</p></div>';
    o+='<div class="wcard"><h3>Course map</h3>'+(live?'<div class="gmap" id="gmap"></div><p class="wsyn">Satellite view of the course. Pinch to zoom in on a hole, or switch to the street map at the top right.</p>':'<p class="wsyn">The satellite map of the course shows on the website, not in this copy.</p>')+link('https://www.google.com/maps/search/?api=1&query='+c.lat+','+c.lon,'Open in Google Maps')+'</div>';
    return o;
  }
  function courseMap(c){
    if(!live||!window.hubLeaflet)return;
    window.hubLeaflet(()=>{const el=document.getElementById('gmap'); if(!el)return; if(gm){try{gm.remove()}catch(e){} gm=null}
      gm=L.map(el,{scrollWheelZoom:false}).setView([c.lat,c.lon],16);
      const sat=L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',{maxZoom:18,attribution:'Imagery &copy; Esri, Maxar, Earthstar Geographics'}).addTo(gm);
      const street=L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; OpenStreetMap contributors'});
      L.control.layers({Satellite:sat,Street:street},null,{collapsed:false}).addTo(gm);
      L.circleMarker([c.lat,c.lon],{radius:8,color:'#fff',weight:2,fillColor:'#ff4fa3',fillOpacity:1}).addTo(gm).bindPopup(esc(c.name));
      setTimeout(()=>gm.invalidateSize(),80);
    },()=>{const el=document.getElementById('gmap'); if(el)el.outerHTML='<p class="wsyn">The map could not load. Check your connection.</p>'});
  }
  C.sports.forEach(S=>{
    const box=document.createElement('div'); box.className='wwrap'; box.id='cs-'+S.id; box.hidden=true; host.appendChild(box);
    const soon=(S.events||[]).filter(e=>e.end&&e.end>=bdaDay), usual=(S.events||[]).filter(e=>!(e.end&&e.end>=bdaDay));
    let o='<h2 class="xtitle">'+esc(S.name)+'</h2><p class="xlead">'+esc(S.lead||'')+'</p>';
    if(C.stale)o+='<div class="swarn">These details were last checked on '+esc(C.asof)+' and may be out of date. Confirm with the organiser.</div>';
    if(soon.length)o+='<div class="wcard"><h3>Coming up</h3>'+soon.map(evHTML).join('')+'</div>';
    if((S.classes||[]).length)o+='<div class="wcard"><h3>Timetable</h3><div class="xchips" id="ctd-'+S.id+'" role="group" aria-label="Day"></div><div class="xchips" id="ctv-'+S.id+'" role="group" aria-label="Gym"></div><div id="ctl-'+S.id+'"></div></div>';
    if((S.venues||[]).length)o+='<div class="wcard"><h3>'+esc(S.venues_title||'The gyms')+'</h3>'+S.venues.map(v=>'<div class="pbv"><h4>'+esc(v.name)+'</h4><div class="gfacts">'+[['Where',v.where],['Open',v.hours],['To join in',v.price],['Phone',v.phone]].map(f=>f[1]?'<div class="gfact"><span>'+f[0]+'</span><b>'+esc(f[1])+'</b></div>':'').join('')+'</div>'+(v.note?'<p>'+esc(v.note)+'</p>':'')+link(v.sched,'Timetable and booking')+link(v.url,'Website')+'</div>').join('')+'</div>';
    if((S.sessions||[]).length)o+='<div class="wcard"><h3>Every week</h3><ul class="tlist">'+S.sessions.map(x=>'<li><b>'+esc(x.when)+': '+esc(x.what)+'</b><span>'+esc(x.where||'')+(x.note?'. '+esc(x.note):'')+'</span></li>').join('')+'</ul>'+S.sessions.map(x=>link(x.url,'Details')).join('')+'</div>';
    if((S.courses||[]).length)o+='<div class="wcard"><h3>Pick a course</h3><div class="xchips" id="gcsw-'+S.id+'" role="group" aria-label="Courses">'+S.courses.map((c,i)=>'<button type="button" data-c="'+i+'" aria-pressed="'+(i?'false':'true')+'">'+esc(c.short||c.name)+'</button>').join('')+'</div></div><div id="gcdet-'+S.id+'" style="display:flex;flex-direction:column;gap:18px"></div>';
    if((S.places||[]).length)o+='<div class="wcard"><h3>'+esc(S.places_title||'Where')+'</h3>'+S.places.map(b=>'<div class="pbv"><h4>'+esc(b.name)+'</h4><p><b>'+esc(b.kind||'')+'</b></p><p>'+esc(b.what)+'</p>'+link(b.url,'Website')+'</div>').join('')+'</div>';
    if((S.bodies||[]).length)o+='<div class="wcard"><h3>'+esc(S.bodies_title||'Who runs it')+'</h3>'+S.bodies.map(b=>'<div class="pbv"><h4>'+esc(b.name)+'</h4><p>'+esc(b.what)+'</p>'+link(b.url,'Website')+'</div>').join('')+'</div>';
    if(usual.length)o+='<div class="wcard"><h3>The usual calendar</h3><p class="wsyn">Races that come round each year, with the last dates I could find. New dates go here when they are announced.</p>'+usual.map(evHTML).join('')+'</div>';
    if((S.tips||[]).length)o+='<div class="wcard"><h3>Good to know</h3><ul>'+S.tips.map(t=>'<li>'+esc(t)+'</li>').join('')+'</ul></div>';
    o+='<p class="wsrc">Read from the organisers&#39; own entry pages and local news on '+esc(C.asof)+'.'+(S.source_note?' '+esc(S.source_note):'')+' Dates move, so check before you travel.</p>';
    box.innerHTML=o;
    if((S.classes||[]).length){
      // the timetable: seven day buttons starting today, a button per gym, then that day in time order
      const dEl=document.getElementById('ctd-'+S.id), vEl=document.getElementById('ctv-'+S.id), lEl=document.getElementById('ctl-'+S.id);
      const base=new Date(bdaDay+'T12:00:00Z'), dn=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'], vn={}; (S.venues||[]).forEach(v=>{vn[v.id]=v.name});
      const hm=new Date().toLocaleTimeString('en-GB',{timeZone:'Atlantic/Bermuda',hour:'2-digit',minute:'2-digit',hour12:false}).slice(0,5);
      const t12=t=>{const a=t.split(':'), h=+a[0]; return (h%12||12)+':'+a[1]+(h<12?' am':' pm')};
      const has=Object.keys(vn).filter(id=>S.classes.some(c=>c.v===id)); let day=0, ven='all';
      const draw=()=>{
        const wd=(base.getUTCDay()+day)%7, list=S.classes.filter(c=>c.d===wd&&(ven==='all'||c.v===ven)).sort((a,b)=>a.t<b.t?-1:a.t>b.t?1:0);
        dEl.innerHTML=[0,1,2,3,4,5,6].map(i=>'<button type="button" data-d="'+i+'" aria-pressed="'+(i===day)+'">'+(i===0?'Today':dn[(base.getUTCDay()+i)%7])+'</button>').join('');
        vEl.innerHTML=has.length>1?'<button type="button" data-v="all" aria-pressed="'+(ven==='all')+'">All</button>'+has.map(id=>'<button type="button" data-v="'+esc(id)+'" aria-pressed="'+(ven===id)+'">'+esc(vn[id])+'</button>').join(''):'';
        lEl.innerHTML=list.length?'<table class="ctt">'+list.map(c=>'<tr'+(day===0&&c.t<hm?' class="past"':'')+'><td>'+t12(c.t)+'</td><td><b>'+esc(c.n)+'</b><span>'+esc(vn[c.v]||'')+(c.m?', '+c.m+' min':'')+(c.x?'. '+esc(c.x):'')+'</span></td></tr>').join('')+'</table>':'<p class="wsyn">No classes listed for this day'+(ven==='all'?'':' at '+esc(vn[ven]))+'.</p>';
      };
      dEl.addEventListener('click',e=>{const b=e.target.closest('button[data-d]'); if(b){day=Number(b.dataset.d);draw()}});
      vEl.addEventListener('click',e=>{const b=e.target.closest('button[data-v]'); if(b){ven=b.dataset.v;draw()}});
      draw();}
    if((S.courses||[]).length){const sw=document.getElementById('gcsw-'+S.id), det=document.getElementById('gcdet-'+S.id);
      const show=i=>{const c=S.courses[i]; sw.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===String(i)?'true':'false')); det.innerHTML=courseHTML(c); courseMap(c)};
      sw.addEventListener('click',e=>{const b=e.target.closest('button[data-c]'); if(b)show(Number(b.dataset.c))});
      det.innerHTML=courseHTML(S.courses[0]);
      // the map is drawn the first time the section is actually on screen, so Leaflet can measure it
      const first=()=>{if(!box.hidden&&!document.getElementById('sports').hidden&&!gm&&det.querySelector('#gmap')){const i=Number((sw.querySelector('button[aria-pressed=true]')||{dataset:{c:0}}).dataset.c);courseMap(S.courses[i])}};
      document.addEventListener('click',()=>setTimeout(first,120)); setTimeout(first,400);}
    window.hubSportAdd(S.id,S.name,box.id); window.hubSportOn(S.id);
  });
})();

// ---- Science from BIOS: the newest headlines of Currents, the newsletter of the Bermuda Institute of Ocean
// Sciences, read once a day by bios_collect (bios-data). Titles, dates and links only. Shown on Ocean.
(function(){
  let B={}; try{B=JSON.parse(document.getElementById('bios-data').textContent)}catch(e){}
  const N=B.items||[]; if(!N.length)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const nice=x=>new Date(x+'T12:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'});
  window.hubBIOS=function(){const el=document.getElementById('obios'); if(!el)return;
    el.innerHTML='<div class="wcard sea"><h3>Science from BIOS</h3><ul class="tlist">'+N.slice(0,6).map(n=>'<li><a href="'+esc(n.link)+'" target="_blank" rel="noopener" style="color:#2af0d9;font-weight:700;text-decoration:none">'+esc(n.title)+'</a><span>'+nice(n.date)+'</span></li>').join('')+'</ul>'
      +(B.events===false?'':'<div class="wlinks"><a href="'+esc(B.events_page)+'" target="_blank" rel="noopener">Open days and events: the BIOS events page</a></div>')
      +'<p class="wsrc">Headlines from Currents, the newsletter of the Bermuda Institute of Ocean Sciences at Ferry Reach. Each one opens the story on the BIOS website. BIOS is a working research station and is closed to the public outside its open days'+(B.events===false?', and it lists no public events right now.':'.')+'</p></div>'};
  window.hubBIOS();
})();

// ---- Today tab, Roads and Power. Road and lane closure notices as Bernews reports them, and what the BELCO
// outage pages showed when this page was built (notices-data, from notices_collect). The Hub copy is only as
// fresh as the last build, so both cards say when they were read and the power card links to the live map.
(function(){
  let N={}; try{N=JSON.parse(document.getElementById('notices-data').textContent)}catch(e){}
  if(!N.read)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const nice=x=>new Date(x+'T12:00:00Z').toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short',timeZone:'UTC'});
  const at=x=>{const d=new Date(x);return isNaN(d)?'':d.toLocaleString('en-GB',{weekday:'short',hour:'numeric',minute:'2-digit',hour12:true})};
  const rc=document.getElementById('td-roads'), R=N.roads||[];
  if(rc&&N.roads_read){rc.hidden=false;
    rc.innerHTML='<h3>Roads</h3>'+(R.length?'<ul class="tlist">'+R.slice(0,6).map(r=>'<li><a href="'+esc(r.link)+'" target="_blank" rel="noopener" style="color:#2af0d9;font-weight:700;text-decoration:none">'+esc(r.title)+'</a><span>Posted '+nice(r.date)+(r.src?', '+esc(r.src):'')+'</span></li>').join('')+'</ul>':'<p>No road or lane closure notices in the last ten days.</p>')
      +'<p class="tmuted">Traffic notices from the Ministry of Public Works, as reported by Bernews and The Royal Gazette. Checked '+esc(at(N.roads_read))+'. Tap a notice for the dates and times.</p>'}
  const pc=document.getElementById('td-power');
  if(pc){pc.hidden=false; const P=N.power;
    let h='<h3>Power</h3>';
    if(P){const ps=Object.keys(P.parishes||{}).map(k=>esc(k)+' '+P.parishes[k]).join(', ');
      h+='<p><b>'+(P.total?P.total+' customers without power':'No outages')+'</b> when De Rock last checked, '+esc(at(N.read))+'.</p>'+(ps?'<p class="tmuted">'+ps+'</p>':'')}
    else h+='<p>De Rock could not read the BELCO outage map this time.</p>';
    h+=(N.planned===false?'<p class="tmuted">BELCO lists no planned interruptions.</p>':'<p class="tmuted">BELCO may have planned interruptions listed. Check the link below.</p>');
    h+='<div><a class="tsb" style="display:inline-block;text-decoration:none" href="'+esc(N.belco_map)+'" target="_blank" rel="noopener">Live outage map</a><a class="tsb alt" style="display:inline-block;text-decoration:none" href="'+esc(N.belco_planned)+'" target="_blank" rel="noopener">Planned work</a></div>';
    if(N.belco_frame===true&&location.hostname.endsWith('github.io'))h+='<details><summary style="cursor:pointer;font-weight:700;color:#2af0d9;padding:6px 0">Show the live map here</summary><iframe src="'+esc(N.belco_map)+'" title="BELCO outage map" loading="lazy" style="width:100%;height:440px;border:0;border-radius:14px;background:#fff"></iframe></details>';
    pc.innerHTML=h}
})();

// ---- Today tab, Did you know: one Bermuda story a day, from the Explore places that carry a fact line
// (explore-data). The day of the year picks it, so everyone sees the same one. A tap opens the full card.
(function(){
  const box=document.getElementById('td-story'); if(!box)return;
  let X={}; try{X=JSON.parse(document.getElementById('explore-data').textContent)}catch(e){}
  const L=(X.sites||[]).filter(s=>s.fact); if(!L.length)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const today=new Date().toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'});
  let n=Math.round(new Date(today+'T12:00:00Z').getTime()/86400000)%L.length;
  function draw(){const s=L[n];
    box.hidden=false;
    box.innerHTML='<h3>Did you know</h3><p style="font-size:17px;line-height:1.35"><b>'+esc(s.fact)+'</b></p><p class="tmuted">'+esc(s.name)+'</p><div><button type="button" class="tsb" id="tsgo">Read the story</button><button type="button" class="tsb alt" id="tsnext">Another one</button></div>';
    document.getElementById('tsgo').onclick=function(){if(window.hubGo)window.hubGo('explore');setTimeout(function(){if(window.hubOpenPlace)window.hubOpenPlace(s.id)},60)};
    document.getElementById('tsnext').onclick=function(){n=(n+1)%L.length;draw()};}
  draw();
})();

// ---- R/V Atlantic Explorer, the BIOS research ship: where the cruise schedule says she is today and what comes
// next. The spans come from ae_doc (ae-data), read once a day from the schedule BIOS publishes. It is a plan,
// not a tracker, so every line says scheduled. Shown on Ocean (the card) and on Today (one short card).
(function(){
  let A={}; try{A=JSON.parse(document.getElementById('ae-data').textContent)}catch(e){}
  const S=A.spans||[]; if(!S.length)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const today=new Date().toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'});
  const D=x=>new Date(x+'T12:00:00Z'), nice=x=>D(x).toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short',timeZone:'UTC'});
  const when=x=>x.a===x.b?nice(x.a):nice(x.a)+' to '+nice(x.b), what=x=>x.t.join(', ');
  const word={away:'At sea',yard:'Away',move:'In Bermuda',port:'In Bermuda'};
  const cur=S.find(x=>x.a<=today&&today<=x.b), later=S.filter(x=>x.a>today), sail=later.find(x=>x.k==='away');
  let head, sub='';
  if(today>A.upto){head='This year of the schedule has ended'; sub='Waiting for BIOS to post the next one.'}
  else if(!cur){head='Nothing listed for today'}
  else if(cur.k==='away'){head='Scheduled at sea'+(cur.b>today?' until '+nice(cur.b):', back today'); sub='This trip: '+esc(what(cur))+'.'}
  else if(cur.k==='yard'){head='Away, '+esc(what(cur))+(cur.b>today?', until '+nice(cur.b):'')}
  else{head='Scheduled in Bermuda today'+(cur.t[0]==='nothing listed'?'':': '+esc(what(cur))); if(sail)sub='Next sails '+nice(sail.a)+': '+esc(what(sail))+'.'}
  const rows=later.slice(0,7).map(x=>'<li><b>'+when(x)+'</b><span>'+word[x.k]+(x.t[0]==='nothing listed'?'':': '+esc(what(x)))+'</span></li>').join('');
  const src='<p class="wsrc">From the <a href="'+esc(A.source||A.page)+'" target="_blank" rel="noopener" style="color:#2af0d9">BIOS cruise schedule</a>'+(A.updated?', dated '+esc(A.updated):'')+'. It is a plan, not a tracker: sailings move with weather, tide and dock space. Words in quotes are labels taken straight from the schedule, often the lead scientist of that cruise. BATS and Hydrostation S are the long running Sargasso Sea sampling trips.</p>';
  window.hubAE=function(){const oc=document.getElementById('oae'); if(oc)oc.innerHTML='<div class="wcard sea"><h3>R/V Atlantic Explorer</h3><p><b>'+head+'</b></p>'+(sub?'<p>'+sub+'</p>':'')+(rows?'<ul class="tlist">'+rows+'</ul>':'')+'<div class="wlinks"><a href="https://www.vesselfinder.com/vessels?name=Atlantic%20Explorer" target="_blank" rel="noopener">Where is she now: VesselFinder</a></div>'+src+'</div>'};
  window.hubAE();
  const tc=document.getElementById('td-ae');
  if(tc){tc.hidden=false; tc.innerHTML='<h3>Atlantic Explorer</h3><p><b>'+head+'</b></p>'+(sub?'<p class="tmuted">'+sub+'</p>':'')+'<p class="tmuted">The BIOS research ship, from her published schedule.</p>'}
})();

// ---- Today tab, daily life: trash day for your area, the next recycling day, and the next public holidays.
// All of it comes from events/data/island.json (island-data), kept by hand. The area you pick is remembered on
// this phone only. A holiday in the week is flagged, never guessed around: the Ministry confirms each change.
(function(){
  let I={}; try{I=JSON.parse(document.getElementById('island-data').textContent)}catch(e){}
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const today=new Date().toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'});
  const D=x=>new Date(x+'T12:00:00Z'), add=(x,n)=>{const d=D(x);d.setUTCDate(d.getUTCDate()+n);return d.toISOString().slice(0,10)}, dow=x=>D(x).getUTCDay();
  const nice=x=>x===today?'today':x===add(today,1)?'tomorrow':D(x).toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long',timeZone:'UTC'});
  const hol=I.holidays||[], up=hol.filter(h=>h.date>=today), hc=document.getElementById('td-hol');
  if(hc&&up.length){const n=Math.round((D(up[0].date)-D(today))/86400000);
    hc.hidden=false; hc.innerHTML='<h3>Next public holiday</h3><p><b>'+esc(up[0].name)+'</b>, '+nice(up[0].date)+(n>1?' ('+n+' days away)':'')+'</p>'+(up[0].note?'<p class="tmuted">'+esc(up[0].note)+'</p>':'')+'<ul class="tlist">'+up.slice(1,5).map(h=>'<li><b>'+esc(h.name)+'</b><span>'+nice(h.date)+'</span></li>').join('')+'</ul>'+(I.stale?'<p class="tmuted">Last checked '+esc(I.asof)+'.</p>':'');}
  const T=I.trash, tc=document.getElementById('td-trash'); if(!T||!tc)return;
  let z=''; try{z=localStorage.getItem('hub-zone')||''}catch(e){}
  const nextOn=wd=>{let x=today;for(let i=0;i<7;i++){if(dow(x)===wd)return x;x=add(x,1)}return x};
  const cycle=a=>{let x=a;while(x<today)x=add(x,T.recycling.every);return x};
  function paint(){
    const Z=(T.zones||[]).find(x=>String(x.day)===String(z)); let o='<h3>Trash and recycling</h3>';
    if(!Z){o+='<p>Which area are you in? It is remembered on this phone.</p>'+(T.zones||[]).map(x=>'<button type="button" data-z="'+x.day+'" style="background:transparent;border:1.5px solid #4b2d8a;color:#fdf3ff;text-align:left;border-radius:14px;align-self:stretch"><b>'+esc(x.name)+'</b><br><span style="font-weight:400">'+esc(x.area)+'</span></button>').join('');}
    else{const d=nextOn(Z.day), mon=add(d,-((dow(d)+6)%7)), hw=hol.filter(h=>h.date>=mon&&h.date<=add(mon,4));
      o+='<p><b>Trash goes out '+nice(d)+'</b></p><p class="tmuted">'+esc(Z.name)+' zone: '+esc(Z.area)+'. Out by 7:30am.</p>';
      if(hw.length)o+='<p class="tmuted"><b>'+esc(hw[0].name)+' falls that week.</b> Collections on and after a holiday usually move a day later, with Friday going to Saturday. Check the notice before you put it out.</p>';
      const w=cycle(T.recycling.west), e=cycle(T.recycling.east), ok=w<=T.recycling.valid_to;
      o+=ok?'<p><b>Recycling:</b> west '+nice(w)+', east '+nice(e)+'</p><p class="tmuted">'+esc(T.recycling.areas)+'</p>':'<p class="tmuted">Recycling dates for the new year are not published yet.</p>';
      o+='<details><summary style="cursor:pointer;font-weight:700;color:#2af0d9;padding:6px 0">Rules and drop off sites</summary><ul>'+(T.rules||[]).map(r=>'<li>'+esc(r)+'</li>').join('')+'</ul></details><button type="button" data-z="">Change area</button>';}
    if(I.stale)o+='<p class="tmuted">Last checked '+esc(I.asof)+'. A new calendar may be out.</p>';
    tc.hidden=false; tc.innerHTML=o;
  }
  tc.addEventListener('click',e=>{const b=e.target.closest('button[data-z]');if(!b)return;z=b.dataset.z;try{localStorage.setItem('hub-zone',z)}catch(x){}paint()});
  paint();
})();


// ---- Today tab: "Open late and urgent care" and "School holidays". Both come from events/data/island.json
// (island-data, keys help and school), kept by hand. Opening hours are checked against Bermuda time on this
// phone, so the card says what is open right now. On a public holiday it says the hours differ.
(function(){
  let I={}; try{I=JSON.parse(document.getElementById('island-data').textContent)}catch(e){}
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const today=new Date().toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'});
  const D=x=>new Date(x+'T12:00:00Z'), days=(a,b)=>Math.round((D(b)-D(a))/86400000);
  const nice=x=>D(x).toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short',timeZone:'UTC'});
  const H=I.help, hc=document.getElementById('td-help');
  if(H&&hc){
    const hm=new Date().toLocaleTimeString('en-GB',{timeZone:'Atlantic/Bermuda',hour:'2-digit',minute:'2-digit',hour12:false}).slice(0,5);
    const wd=D(today).getUTCDay(), hol=(I.holidays||[]).find(h=>h.date===today);
    const t12=t=>{if(t==='00:00'||t==='24:00')return 'midnight'; const a=t.split(':'), h=+a[0]; return (h%12||12)+(a[1]==='00'?'':':'+a[1])+(h<12?'am':'pm')};
    // Open or shut right now. Hours can run past midnight: a closing time at or before the opening time is the next
    // morning, so last night's hours are checked first. The third value is the minutes left, used to order the list.
    const mins=t=>+t.slice(0,2)*60+ +t.slice(3,5), nowM=mins(hm);
    const st=p=>{if(p.always)return [2,'Open all day, every day',1e6]; if(p.say&&!p.hours)return [1,String(p.say),0]; const HH=p.hours||{}, y=HH[(wd+6)%7], h=HH[wd];
      if(y&&mins(y[1])<=mins(y[0])&&nowM<mins(y[1]))return [2,'Open now until '+t12(y[1]),mins(y[1])-nowM];
      if(!h)return [0,'Closed today',0]; const o=mins(h[0]), c=mins(h[1]), over=c<=o;
      if(nowM<o)return [1,'Opens '+t12(h[0])+', closes '+t12(h[1]),0];
      if(over||nowM<c)return [2,'Open now until '+t12(h[1]),(over?c+1440:c)-nowM];
      return [0,'Closed now. Was open until '+t12(h[1]),0]};
    const rows=(H.places||[]).map(p=>({p:p,s:st(p)})).sort((a,b)=>b.s[0]-a.s[0]||b.s[2]-a.s[2]);
    const KNAME={food:'Food',gas:'Gas',grocery:'Groceries',pharmacy:'Pharmacy',urgent:'Urgent care',emergency:'Emergency'};
    const line=(r,tag)=>'<li><b>'+esc(r.p.name)+'</b><span>'+(tag===true?esc(KNAME[r.p.kind]||'')+'. ':'')+(r.s[0]===2?'<b style="color:#2af0d9">'+r.s[1]+'</b>':r.s[1])+'. '+esc(r.p.where)+(r.p.phone?'. '+esc(r.p.phone):'')+(r.p.note?'. '+esc(r.p.note):'')+'</span></li>';
    const med=rows.filter(r=>r.p.kind!=='pharmacy'), ph=rows.filter(r=>r.p.kind==='pharmacy');
    // Open late is a card over the page, not a card down the Today tab: buttons at the top pick what is listed.
    const dlg=document.getElementById('tldlg'), body=document.getElementById('tlbody');
    const KINDS=[['open','Open now'],['food','Food'],['gas','Gas'],['grocery','Groceries'],['pharmacy','Pharmacies'],['urgent','Urgent care'],['emergency','Emergency']];
    const paint=k=>{const list=k==='open'?rows.filter(r=>r.s[0]===2):rows.filter(r=>r.p.kind===k);
      body.innerHTML='<h2>Open late</h2><p class="tmuted"><b style="color:#fdf3ff">Emergency: call 911.</b> It is '+t12(hm)+' in Bermuda.</p>'
        +(hol?'<p class="tmuted"><b>Today is a public holiday ('+esc(hol.name)+').</b> Many places close or keep short hours, and these times do not allow for it. Call before you go.</p>':'')
        +'<div class="tlc">'+KINDS.map(c=>'<button type="button" data-hk="'+c[0]+'" aria-pressed="'+(c[0]===k)+'">'+c[1]+(c[0]==='open'?' ('+rows.filter(r=>r.s[0]===2).length+')':'')+'</button>').join('')+'</div>'
        +(list.length?'<ul class="tlist" style="margin-top:12px">'+list.map(r=>line(r,k==='open')).join('')+'</ul>':'<p style="margin-top:12px">Nothing on this list is open right now.</p>')
        +'<p class="tmuted" style="margin-top:12px">'+((k==='food'||k==='gas'||k==='grocery'||k==='open')&&H.late_note?esc(H.late_note)+' ':'')+((k==='food'||k==='gas'||k==='grocery')?'':esc(H.note||'')+' Pharmacy and hospital hours last checked '+esc(I.asof)+'.')+'</p>'; dlg.scrollTop=0};
    if(dlg&&body){body.addEventListener('click',e=>{const b=e.target.closest('button[data-hk]'); if(b)paint(b.dataset.hk)});
      window.hubHelp=function(k){paint(k||'open'); try{if(!dlg.open)dlg.showModal()}catch(z){dlg.setAttribute('open','')}}}
  }
  const S=I.school, sc=document.getElementById('td-school');
  if(S&&sc){
    const br=(S.breaks||[]).filter(b=>b.end>=today), now=br.find(b=>b.start<=today), nx=br.find(b=>b.start>today);
    if(!br.length)return;
    let o='<h3>School holidays</h3>';
    if(now)o+='<p><b>Schools are out: '+esc(now.name)+'</b>, back on '+nice(now.back)+'.</p>';
    else if(nx){const n=days(today,nx.start); o+='<p><b>'+esc(nx.name)+'</b> starts '+nice(nx.start)+' ('+(n===1?'tomorrow':n+' days away')+'). Back on '+nice(nx.back)+'.</p>'}
    o+='<ul class="tlist">'+br.filter(b=>b!==now&&b!==nx).slice(0,4).map(b=>'<li><b>'+esc(b.name)+'</b><span>'+nice(b.start)+(b.end>b.start?' to '+nice(b.end):'')+'</span></li>').join('')+'</ul>';
    const cp=(S.camps||[]).filter(c=>!c.end||c.end>=today);
    if(cp.length)o+='<details><summary style="cursor:pointer;font-weight:700;color:#2af0d9;padding:6px 0">Holiday camps</summary><ul class="tlist">'+cp.map(c=>'<li><a href="'+esc(c.url)+'" target="_blank" rel="noopener" style="color:#2af0d9;font-weight:700;text-decoration:none">'+esc(c.name)+'</a><span>'+esc(c.what)+'</span></li>').join('')+'</ul></details>';
    o+='<p class="tmuted">'+esc(S.note||'')+'</p>';
    sc.hidden=false; sc.innerHTML=o;
  }
})();

// ---- Whole Hub search. One box, opened from the Search button in the header, that looks across everything the page
// carries: events, grocery specials, restaurants and their menus, shops, Explore places, the Field guide, bus stops and
// routes, pickleball, yoga and ships. The index is built the first time the box is opened, from
// the same data blocks the tabs use. Tapping a result opens the right tab and, where that tab has its own search
// box, fills it in.
(function(){
  const btn=document.getElementById('hfind'); if(!btn)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const read=id=>{try{return JSON.parse(document.getElementById(id).textContent)||{}}catch(e){return {}}};
  const money=n=>'$'+Number(n).toFixed(2);
  let IDX=null, box=null;
  function build(){
    const I=[], add=(group,title,sub,act,extra)=>{if(title)I.push({g:group,t:String(title),s:sub||'',a:act,h:(title+' '+(sub||'')+' '+(extra||'')).toLowerCase()})};
    const now=new Date(), bd=now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), y=+bd.slice(0,4), cm=+bd.slice(5,7), cd=+bd.slice(8,10);
    // events: the month and day only are saved, so a month earlier than this one means next year
    (read('today-data').events||[]).forEach(e=>{const yr=e.m<cm?y+1:y; if(e.m===cm&&e.d<cd)return;
      const when=new Date(Date.UTC(yr,e.m-1,e.d,12)).toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short',timeZone:'UTC'});
      add('What&#39;s on',e.name,[when,e.t,e.venue].filter(Boolean).join(', '),{p:'planner'},e.view+' '+String(yr)+String(100+e.m).slice(1)+String(100+e.d).slice(1))});
    // the deals page keeps its data inside its own page text, so it is cut out of there
    let D={}; try{const tx=document.getElementById('page-deals').textContent, mark='id="data" type="application/json">', i=tx.indexOf(mark), j=tx.indexOf('<'+String.fromCharCode(92)+'/script',i);
      if(i>0&&j>i)D=JSON.parse(tx.slice(i+mark.length,j))}catch(e){}
    const STORE={mp:'MarketPlace',ld:'Lindo'+String.fromCharCode(39)+'s',sm:'Supermart',ml:'Miles Market',pr:'Pronto',prc:'Price Rite'};
    (D.all||[]).forEach(r=>add('Grocery specials',r[2],(STORE[r[0]]||r[0])+', '+money(r[5])+(r[3]?' '+r[3]:'')+(r[4]?' (was '+money(r[4])+')':''),{p:'deals',q:r[2]},r[1]));
    (D.staples||[]).forEach(r=>add('Everyday prices',r[0],r[1]||'',{p:'deals',q:r[0]}));
    (D.eplaces||[]).forEach(g=>(g.places||[]).forEach(p=>add('Restaurants',p.n,[g.cat,p.a||p.addr].filter(Boolean).join(', '),{p:'deals',q:p.n},(p.t||'')+' '+(p.addr||''))));
    Object.keys(D.menus||{}).forEach(id=>{const mn=D.menus[id];(mn.cats||[]).forEach(c=>(c[1]||[]).forEach(it=>{const pr=it[2]||it[1];I.push({g:'On a menu',t:String(it[0]),s:mn.n+(pr?', '+money(pr):''),a:{p:'deals',q:it[0]},h:(it[0]+' '+mn.n).toLowerCase(),n:+pr||9999})}))});
    (D.rshops||[]).forEach(g=>(g.shops||[]).forEach(o=>add('Shops',o.n,g.cat,{p:'deals',q:o.n},o.t)));
    (D.rdeals||[]).forEach(d=>add('Shop offers',d.shop,d.what,{p:'deals',q:d.shop},d.cat));
    const X=read('explore-data'); (X.sites||[]).forEach(s=>add('Places',s.name,((X.kinds||{})[s.kind]||s.kind)+', '+s.parish,{p:'explore',find:s.name},(s.see||'')+' '+(s.story||'')));
    (X.routes||[]).forEach(r=>add('Half day routes',r.name||r.title,r.blurb||'',{p:'explore'}));
    const G=read('guide-data'); Object.keys(G.sp||{}).forEach(k=>{const sp=G.sp[k];add('Field guide',sp.n,sp.s,{p:'guide'},(sp.w||'')+' '+(sp.o||[]).join(' '))});
    const T=read('transit-data'); (T.stops||[]).forEach(s=>add('Bus stops',s[0],'Next buses at this stop',{p:'transit',stop:s[0]}));
    (T.routes||[]).forEach(r=>add('Bus routes','Route '+r.short,r.long||'',{p:'transit'}));
    (read('ferry-data').routes||[]).forEach(r=>add('Ferries',r.name,'Ferry timetable',{p:'transit'}));
    const P=read('pickleball-data'); (P.venues||[]).forEach(v=>add('Pickleball',v.name,(v.indoor?'Indoor, ':'')+(v.access==='public'?'public':'members or guests')+', '+v.parish,{p:'sports',sport:'pb'},(v.note||'')+' pickleball'));
    (P.events||[]).forEach(e=>add('Pickleball',e.name,e.venue,{p:'sports',sport:'pb'},'pickleball'));
    const Y=read('yoga-data'), PL={}; (Y.places||[]).forEach(p=>{PL[p.id]=p;add('Yoga',p.name,(p.kind==='hotel'?'Hotel':'Studio')+', '+p.area,{p:'sports',sport:'yoga'},(p.note||'')+' yoga')});
    const seen={}; (Y.sessions||[]).concat(Y.live||[]).forEach(c=>{const k=c.p+'|'+String(c.name).toLowerCase(); if(seen[k])return; seen[k]=1; add('Yoga classes',c.name,(PL[c.p]||{}).name||'',{p:'sports',sport:'yoga'},'yoga class '+(c.with||''))});
    (read('clubsports-data').sports||[]).forEach(S=>{(S.bodies||[]).forEach(b=>add(S.name,b.name,'Who runs it',{p:'sports',sport:S.id},b.what));(S.places||[]).forEach(b=>add(S.name,b.name,b.kind||'',{p:'sports',sport:S.id},b.what));(S.courses||[]).forEach(b=>add(S.name,b.name,b.kind||'',{p:'sports',sport:S.id},b.what+' '+(b.designer||'')));(S.events||[]).forEach(e=>add(S.name,e.name,e.when,{p:'sports',sport:S.id},(e.where||'')+' '+(e.note||[]).join(' ')));(S.sessions||[]).forEach(x=>add(S.name,x.what,x.when,{p:'sports',sport:S.id},x.where||''))});
    const DV=read('dive-data'), SITES={}; (X.sites||[]).forEach(s=>{SITES[s.id]=s});
    (DV.snorkel||[]).forEach(z=>{const st=SITES[z.id]; if(st)add('Snorkel',st.name,z.level+', '+st.parish,{p:'sports',sport:'snorkel'},z.note+' snorkel snorkelling snorkeling')});
    (DV.operators||[]).forEach(o=>add('Scuba',o.name,o.base,{p:'sports',sport:'scuba'},o.note+' scuba dive diving'));
    (read('ships-data').ships||[]).forEach(s=>add('Ships due',s.name,s.kind+', due '+s.day,{p:'ocean'},s.said_name||''));
    return I;
  }
  const ORDER=['What&#39;s on','Grocery specials','Everyday prices','Restaurants','On a menu','Shops','Shop offers','Places','Half day routes','Field guide','Bus stops','Bus routes','Ferries','Pickleball','Yoga','Yoga classes','Snorkel','Scuba','Running','Cycling','Triathlon','Sailing','Power boats','Golf','Ships due'];
  function find(q){
    const words=q.toLowerCase().split(' ').filter(Boolean); if(!words.length||words.join('').length<2)return null;
    const hit=IDX.filter(x=>words.every(w=>x.h.indexOf(w)>-1)), ql=words.join(' '), by={};
    hit.forEach(x=>{const tl=x.t.toLowerCase();x.r=tl===ql?0:tl.indexOf(ql)===0?1:tl.indexOf(ql)>-1?2:3;(by[x.g]=by[x.g]||[]).push(x)});
    return ORDER.filter(g=>by[g]).map(g=>[g,by[g].sort((a,b)=>a.r-b.r||(a.n||0)-(b.n||0)||a.t.localeCompare(b.t))]);
  }
  let last=[];
  function paint(){
    const q=box.querySelector('input').value.trim(), out=box.querySelector('#hsr'), res=find(q); last=[];
    if(!res){out.innerHTML='<p class="hsnote">Type two or more letters. Try a food, a place, a bird, a bus stop or a class.</p>';return}
    if(!res.length){out.innerHTML='<p class="hsnote">Nothing in De Rock matches that.</p>';return}
    out.innerHTML=res.map(g=>'<h3>'+g[0]+' <span>'+g[1].length+'</span></h3>'+g[1].slice(0,6).map(x=>{last.push(x);return '<button type="button" data-i="'+(last.length-1)+'"><b>'+esc(x.t)+'</b>'+(x.s?'<span>'+esc(x.s)+'</span>':'')+'</button>'}).join('')+(g[1].length>6?'<p class="hsmore">and '+(g[1].length-6)+' more. Add a word to narrow it down.</p>':'')).join('');
  }
  const fill=(id,val)=>{const el=document.getElementById(id); if(el){el.value=val; el.dispatchEvent(new Event('input',{bubbles:true}))}};
  function act(x){
    close(); const a=x.a||{};
    if(a.sport&&window.hubShowSport){window.hubSport=a.sport;window.hubShowSport(a.sport,false)}
    // the deals page is loaded afresh each time its tab opens, so its search box is filled once it has loaded
    if(a.p==='deals'&&a.q){const fr=document.getElementById('f'); fr.addEventListener('load',()=>setTimeout(()=>{try{const d=fr.contentDocument, t=d&&d.getElementById('topq'); if(t){t.value=a.q;t.dispatchEvent(new Event('input',{bubbles:true}))}}catch(e){}},60),{once:true})}
    go(a.p);
    if(a.find)fill('xfind',a.find);
    if(a.stop)fill('bq',a.stop);
  }
  function close(){if(box)box.hidden=true}
  function open(){
    if(!box){box=document.createElement('div'); box.id='hs'; box.setAttribute('role','dialog'); box.setAttribute('aria-label','Search De Rock');
      box.innerHTML='<div class="hsbar"><input type="search" placeholder="Search all of De Rock" aria-label="Search all of De Rock" autocomplete="off"><button type="button" id="hsx" class="hubx">Close</button></div><div id="hsr"></div>';
      document.body.appendChild(box);
      box.querySelector('input').addEventListener('input',paint);
      box.querySelector('#hsx').addEventListener('click',close);
      box.addEventListener('click',e=>{const b=e.target.closest('#hsr button[data-i]'); if(b&&last[+b.dataset.i])act(last[+b.dataset.i])});
      box.addEventListener('keydown',e=>{if(e.key==='Escape')close()});}
    if(!IDX)IDX=build();
    box.hidden=false; paint(); const inp=box.querySelector('input'); inp.focus(); inp.select();
  }
  btn.addEventListener('click',open);
})();

// ---- Weather tab, from the Bermuda Weather Service pages the laptop fetched this morning
(function(){
  let W={};try{W=JSON.parse(document.getElementById('weather-data').textContent.replace(/<\\\\\\//g,'</'))}catch(e){}
  // a warning the forecast lists twice is kept once; boatOnly marks the ones that matter only on the water
  if(W.warnings){const seen={}; W.warnings=W.warnings.filter(w=>{const k=((w&&w.title)||'')+'|'+((w&&w.valid)||''); if(!w||seen[k])return false; seen[k]=1; return true})}
  const boatOnly=w=>/small craft/i.test(w.title||'');
  const el=document.getElementById('wx'); if(!W||!W.forecast||!W.forecast.length)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  // arrows point the way the wind is blowing (the forecast gives where it comes from, so callers add 180)
  const arrow=d=>'↑↗→↘↓↙←↖'[Math.round(((d||0)%360)/45)%8];
  const now=new Date(); const pad=n=>String(n).padStart(2,'0');
  const nowKey=now.getFullYear()+'-'+pad(now.getMonth()+1)+'-'+pad(now.getDate())+'T'+pad(now.getHours());
  let h=[];
  if(W.hourly){const i=W.hourly.findIndex(r=>r.t.slice(0,13)>=nowKey);h=W.hourly.slice(Math.max(0,i),Math.max(0,i)+24);}
  const hr=t=>{const n=+t.slice(11,13);return n===0?'12am':n<12?n+'am':n===12?'12pm':(n-12)+'pm'};
  const today=W.forecast[0]||{}, tonight=W.forecast[1]||{};
  const sun=(W.days&&W.days[0])||{};
  const todayIso=now.getFullYear()+'-'+pad(now.getMonth()+1)+'-'+pad(now.getDate());
  const tides=(W.tides||[]).filter(d=>d.date>=todayIso).slice(0,4);
  // The picture at the top, Harbour Road at dusk: two rows of Bermuda cottages with white stepped roofs on a hillside,
  // a moongate, a hibiscus hedge, palms and the harbour, under a striped setting sun. The sky follows the latest
  // airport report and the time of day in Bermuda (rain streaks, a moon and lit windows at night).
  const bdaNow=now.toLocaleTimeString('en-GB',{timeZone:'Atlantic/Bermuda',hour:'2-digit',minute:'2-digit'});
  const skyTxt=((W.now&&W.now.sky)||(today.lines||[]).join(' ')||'').toLowerCase();
  const night=!!(sun.sunrise&&sun.sunset&&(bdaNow<sun.sunrise||bdaNow>sun.sunset));
  const mood=night?'night':/rain|shower|drizzle|thunder/.test(skyTxt)?'rain':/overcast|cloud|fog|mist|haze/.test(skyTxt)?'cloud':'sun';
  // Christmas trim for the houses: on while an occasion with the "lights" look is running, by Bermuda date, or when
  // ?season=xmas is on the address. Depends on season-data (built from events/data/seasons.json).
  const xmasOn=(function(){try{const D=JSON.parse(document.getElementById('season-data').textContent)||{}, q=(location.search.match(/[?&]season=([a-z]+)/)||[])[1]; if(q==='off')return false;
    const md=new Date().toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}).slice(5), on=o=>o.from<=o.to?(md>=o.from&&md<=o.to):(md>=o.from||md<=o.to);
    const O=q?(D.occasions||[]).find(o=>o.id===q):(D.occasions||[]).find(on); return !!O&&O.look==='lights'}catch(e){return false}})();
  function scene(){
    const dark=night||mood==='rain', f=n=>(+n).toFixed(1);
    const BULB=['#ff4f6d','#ffe27a','#2af0d9','#8dff8a','#ff9a3d'];
    let bn=0; const bulb=(x,y,r)=>{const c=BULB[bn++%BULB.length]; return (dark?'<circle cx="'+f(x)+'" cy="'+f(y)+'" r="'+f(r*2.4)+'" fill="'+c+'" opacity=".28"/>':'')+'<circle cx="'+f(x)+'" cy="'+f(y)+'" r="'+f(r)+'" fill="'+c+'"/>'};
    const string=(x0,y0,x1,y1,step,r)=>{const n=Math.max(2,Math.round(Math.hypot(x1-x0,y1-y0)/step)); let o='<path d="M'+f(x0)+' '+f(y0)+' L'+f(x1)+' '+f(y1)+'" stroke="#2a1a4a" stroke-width=".7" fill="none"/>'; for(let i=0;i<=n;i++)o+=bulb(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,r); return o};
    // one Bermuda cottage: pastel wall with a shaded side, white stepped hip roof, chimney, top hinged shutters, arched door
    const house=(x,base,w,h,col,shade,deco)=>{
      const side=w*0.28, rh=h*0.62, ov=5, top=base-h, rx0=x-ov, rx1=x+w+ov, px0=x+w*0.24, px1=x+w*0.9, ry=top-rh, sx=x+w+side+ov;
      let s='<rect x="'+x+'" y="'+top+'" width="'+w+'" height="'+h+'" fill="'+col+'"/><rect x="'+(x+w)+'" y="'+top+'" width="'+f(side)+'" height="'+h+'" fill="'+shade+'"/>';
      s+='<path d="M'+rx0+' '+top+' L'+f(px0)+' '+f(ry)+' L'+f(px1)+' '+f(ry)+' L'+rx1+' '+top+' Z" fill="#fffdf8"/><path d="M'+rx1+' '+top+' L'+f(px1)+' '+f(ry)+' L'+f(sx)+' '+top+' Z" fill="#e9dff2"/>';
      for(let i=1;i<5;i++){const t=i/5, yy=top-rh*t;s+='<path d="M'+f(rx0+(px0-rx0)*t)+' '+f(yy)+' L'+f(rx1+(px1-rx1)*t)+' '+f(yy)+' L'+f(sx+(px1-sx)*t)+' '+f(yy)+'" stroke="#cdbfe0" stroke-width="1.1" fill="none"/>';}
      s+='<rect x="'+rx0+'" y="'+(top-1.5)+'" width="'+(w+2*ov)+'" height="3.4" fill="#fffdf8"/><rect x="'+rx0+'" y="'+(top+1.9)+'" width="'+(w+2*ov)+'" height="1.6" fill="'+shade+'" opacity=".7"/>';
      const cx=x+w*0.66;
      s+='<path d="M'+f(cx)+' '+f(ry+rh*0.42)+' L'+f(cx+2)+' '+f(ry-rh*0.2)+' L'+f(cx+11)+' '+f(ry-rh*0.2)+' L'+f(cx+13)+' '+f(ry+rh*0.42)+' Z" fill="#fffdf8"/><rect x="'+f(cx)+'" y="'+f(ry-rh*0.2-3)+'" width="13" height="3.5" fill="#fffdf8"/>';
      const pane=dark?'#ffe27a':'#3a1f6e', ww=w*0.17, wh=h*0.36, wy=base-h*0.74;
      for(const wx of [x+w*0.13,x+w*0.70]){
        s+='<rect x="'+f(wx-1.5)+'" y="'+f(wy-1.5)+'" width="'+f(ww+3)+'" height="'+f(wh+3)+'" fill="#fffdf8"/><rect x="'+f(wx)+'" y="'+f(wy)+'" width="'+f(ww)+'" height="'+f(wh)+'" fill="'+pane+'"/>';
        s+='<path d="M'+f(wx-2)+' '+f(wy-1)+' L'+f(wx+ww+2)+' '+f(wy-1)+' L'+f(wx+ww+4)+' '+f(wy+wh*0.42)+' L'+f(wx-4)+' '+f(wy+wh*0.42)+' Z" fill="#1c8f8a"/>';
      }
      const dw=w*0.17, dx=x+w*0.415, dh=h*0.56;
      s+='<path d="M'+f(dx)+' '+base+' V'+f(base-dh+dw/2)+' A'+f(dw/2)+' '+f(dw/2)+' 0 0 1 '+f(dx+dw)+' '+f(base-dh+dw/2)+' V'+base+' Z" fill="#fffdf8"/><path d="M'+f(dx+2)+' '+base+' V'+f(base-dh+dw/2+1)+' A'+f(dw/2-2)+' '+f(dw/2-2)+' 0 0 1 '+f(dx+dw-2)+' '+f(base-dh+dw/2+1)+' V'+base+' Z" fill="#1c8f8a"/>';
      if(deco){const r=deco>1?1.9:1.3;
        // lights along the eave and up the two roof edges, and for the front row a wreath on the door
        s+=string(rx0+2,top+6,rx1-2,top+6,deco>1?7:6,r)+string(rx0+3,top-3,px0,ry+2,deco>1?8:7,r)+string(rx1-3,top-3,px1,ry+2,deco>1?8:7,r);
        if(deco>1){const wx=dx+dw/2, wy2=base-dh*0.6, wr=dw*0.4; s+='<circle cx="'+f(wx)+'" cy="'+f(wy2)+'" r="'+f(wr)+'" fill="none" stroke="#1d8a4a" stroke-width="'+f(wr*0.5)+'"/><circle cx="'+f(wx)+'" cy="'+f(wy2+wr)+'" r="'+f(wr*0.42)+'" fill="#ff3b5c"/>'}}
      return s;
    };
    const palm=(x,y,h,lean,sw,lit)=>{
      const tx=x+lean*h*0.22, ty=y-h;
      let p='<path d="M'+x+' '+y+' Q'+f(x+lean*h*0.02)+' '+f(y-h*0.55)+' '+f(tx)+' '+f(ty)+'" stroke="#1a0b3a" stroke-width="'+sw+'" fill="none" stroke-linecap="round"/>';
      // lights wound up the trunk: points along the same curve, a little to each side in turn
      if(lit){const cx1=x+lean*h*0.02, cy1=y-h*0.55; for(let i=1;i<=9;i++){const t=i/10.5, u=1-t; p+=bulb(u*u*x+2*u*t*cx1+t*t*tx+(i%2?1:-1)*sw*0.3,u*u*y+2*u*t*cy1+t*t*ty,1.8)}}
      for(const [dx,dy] of [[-.42,.06],[-.34,-.18],[-.1,-.3],[.2,-.26],[.42,-.04],[.36,.2],[-.3,.22]])
        p+='<path d="M'+f(tx)+' '+f(ty)+' Q'+f(tx+dx*h*0.5)+' '+f(ty+dy*h-h*0.14)+' '+f(tx+dx*h)+' '+f(ty+dy*h+h*0.1)+' Q'+f(tx+dx*h*0.55)+' '+f(ty+dy*h+h*0.02)+' '+f(tx)+' '+f(ty+4)+' Z" fill="#1a0b3a"/>';
      return p;
    };
    // sky: the big striped sun going down behind the houses, a moon at night, pink streaks in the rain
    let b='';
    if(mood==='sun'||mood==='cloud'){
      b+='<defs><linearGradient id="wsg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff27a"/><stop offset="1" stop-color="#ff4fa3"/></linearGradient><clipPath id="wsc"><circle cx="420" cy="210" r="92"/></clipPath></defs><g clip-path="url(#wsc)"'+(mood==='cloud'?' opacity=".55"':'')+'>';
      let y=118, band=38.6, gap=2;
      while(y<302){b+='<rect x="328" y="'+f(y)+'" width="184" height="'+f(band)+'" fill="url(#wsg)"/>';y+=band+gap;band=Math.max(4,band*0.78);gap+=1.5;}
      b+='</g>';
    }
    if(mood==='night')b+='<circle cx="600" cy="70" r="40" fill="#ff4fa3" opacity=".16"/><circle cx="600" cy="70" r="24" fill="#fdf3ff"/>';
    if(mood==='rain'){for(let i=0;i<30;i++){const rx=24+i*25, ry=20+((i*47)%130);b+='<line x1="'+rx+'" y1="'+ry+'" x2="'+(rx-8)+'" y2="'+(ry+20)+'" stroke="#ffb3e6" stroke-width="1.6" stroke-linecap="round" opacity=".55"/>';}}
    b+='<path d="M0 222 Q120 176 260 196 T520 186 T760 200 V300 H0 Z" fill="#4a1d7a"/>';
    for(const h of [[60,214,46,26,'#ffc7dd','#d79ab8'],[150,206,40,24,'#fff1b8','#d9c98a'],[246,210,44,26,'#b9f3e4','#8fcab9'],[560,204,42,24,'#c5e4ff','#98b9d9'],[650,212,46,26,'#ffc7dd','#d79ab8']])b+='<g opacity=".85">'+house(...h,xmasOn?1:0)+'</g>';
    b+='<path d="M0 252 Q90 214 200 232 T420 236 T640 226 T760 238 V300 H0 Z" fill="#2c1160"/>';
    for(const h of [[96,250,84,50,'#ff8fb5','#d9608c'],[236,254,74,46,'#ffe37a','#d9b84a'],[372,256,90,54,'#7ff0d8','#4fc1ab'],[520,252,78,48,'#ffb08a','#d98562'],[640,256,70,44,'#9fd3ff','#6fa6d9']])b+=house(...h,xmasOn?2:0);
    b+='<path d="M326 258 A20 21 0 1 1 356 258" fill="none" stroke="#e9dff2" stroke-width="7"/><path d="M326 258 A20 21 0 1 1 356 258" fill="none" stroke="#b9a8d6" stroke-width="7" stroke-dasharray="1.2 6"/>';
    for(let x=0;x<760;x+=38)b+='<ellipse cx="'+(x+14)+'" cy="262" rx="26" ry="10" fill="#1d6b57"/><circle cx="'+(x+6)+'" cy="258" r="2.6" fill="#ff4fa3"/><circle cx="'+(x+24)+'" cy="261" r="2.2" fill="#ff7ab8"/>';
    b+=palm(34,268,100,1,6)+palm(726,268,160,-1,7)+palm(470,262,96,1,5,xmasOn);
    const sea=dark?['#16b9c9','#12b0c4','#1b2a7a']:['#2af0d9','#2af0d9','#0b6fa8'];
    b+='<defs><linearGradient id="wse" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="'+sea[1]+'"/><stop offset="1" stop-color="'+sea[2]+'"/></linearGradient></defs><rect y="268" width="760" height="32" fill="url(#wse)"/>';
    let d='M0 266';for(let i=0;i<8;i++)d+=' q47.5 -4 95 0';
    b+='<path d="'+d+' V276 H0 Z" fill="'+sea[0]+'"/>';
    if(mood==='sun'||mood==='cloud')[[360,120],[340,160],[380,90],[350,130]].forEach((r,i)=>{b+='<rect x="'+r[0]+'" y="'+(276+i*6)+'" width="'+r[1]+'" height="2" fill="#fff27a" opacity="'+f(0.6-i*0.12)+'"/>'});
    b+='<rect y="298" width="760" height="2" fill="#ff4fa3"/>';
    return '<svg class="wscene" viewBox="0 0 760 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">'+b+'</svg>';
  }
  // ---- Derived readings for the extra cards: the model row for this hour, feels like, comfort, daytime outlook, seas.
  const cur=h[0]||{};
  const num=t=>{const m=String(t==null?'':t).match(/-?[0-9]+(?:[.][0-9]+)?/);return m?+m[0]:null};
  const tNow=cur.temp!=null?cur.temp:num(W.now&&W.now.temp), rhNow=cur.rh!=null?cur.rh:num(W.now&&W.now.rh);
  const obsKt=(()=>{const m=String((W.now&&W.now.wind)||'').match(/([0-9]+) ?KT/i);return m?+m[1]:null})();
  const ktNow=cur.wind!=null?cur.wind:obsKt;
  const vap=(tNow!=null&&rhNow!=null)?rhNow/100*6.105*Math.exp(17.27*tNow/(237.7+tNow)):null;
  const feels=cur.feels!=null?cur.feels:(vap!=null?tNow+0.33*vap-0.70*(ktNow||0)*0.5144-4:null);
  const dew=cur.dew!=null?cur.dew:(vap!=null?237.7*Math.log(vap/6.105)/(17.27-Math.log(vap/6.105)):null);
  const comfort=dew==null?'':dew<13?'crisp':dew<16?'comfortable':dew<19?'a little humid':dew<22?'sticky':dew<24?'muggy':'oppressive';
  const pts16=['N','NNE','NE','ENE','E','ESE','SE','SSE','S','SSW','SW','WSW','W','WNW','NW','NNW'];
  const t12h=t=>{const hh=+t.slice(0,2);return (hh%12||12)+':'+t.slice(3,5)+(hh<12?' am':' pm')};
  const hm=t=>(+t.slice(0,2))*60+(+t.slice(3,5));
  // daytime rows still to come today; after sunset, tomorrow's daytime
  const bdaDay=now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'});
  const late=!!(sun.sunset&&bdaNow>sun.sunset);
  const dayIso=late&&W.days&&W.days[1]?W.days[1].date:bdaDay;
  const dayRows=(W.hourly||[]).filter(r=>r.t.slice(0,10)===dayIso&&+r.t.slice(11,13)>=7&&+r.t.slice(11,13)<=18&&(late||r.t.slice(11,13)>=bdaNow.slice(0,2)));
  const mx=(k)=>dayRows.length?Math.max(...dayRows.map(r=>r[k]==null?0:r[k])):null;
  const dWind=mx('wind'), dRain=mx('rain'), dUv=mx('uv'), dTemp=mx('temp');
  const marineTxt=((W.marine&&W.marine.periods&&W.marine.periods[late?1:0])||{lines:[]}).lines.join(' ');
  const reef=w=>{const m=marineTxt.match(new RegExp(w+' the reef ([0-9]+)(?: to ([0-9]+))? ?ft','i'));return m?[+m[1],+(m[2]||m[1])]:null};
  const seaIn=reef('inside'), seaOut=reef('outside');
  const warned=(W.warnings||[]).some(w=>/small craft|gale|storm|hurricane/i.test(w.title||''));
  // 1. What the rain is doing over the coming hours, from the hourly model
  const rainLine=(()=>{
    if(!h.length||h[0].rain==null)return '';
    const p=h[0].rain, at=r=>hr(r.t).replace('am',' am').replace('pm',' pm');
    if(p>=55){const e=h.find(r=>r.rain<35);return 'Rain likely this hour ('+p+'%)'+(e?', easing around '+at(e)+'.':', and staying that way into tomorrow.');}
    if(p<35){const e=h.find(r=>r.rain>=55);return e?'Dry for now. Showers more likely from '+at(e)+'.':'Dry for now, and nothing much on the way in the next 24 hours.';}
    const e=h.find(r=>r.rain<35), u=h.find(r=>r.rain>=55);
    return 'A shower is possible this hour ('+p+'%)'+(u?', more likely from '+at(u)+'.':e?', clearing up around '+at(e)+'.':'.');
  })();
  // 7. Go, maybe or skip for five things people actually plan around
  const acts=(()=>{
    if(dWind==null)return [];
    const so=seaOut?seaOut[1]:null, si=seaIn?seaIn[1]:null, W_=Math.round(dWind), R_=Math.round(dRain||0);
    const v=(skip,maybe,why)=>({v:skip?'skip':maybe?'maybe':'go',why:why});
    return [
      ['Beach',v(R_>=60||W_>=22,R_>=35||W_>=15||(dTemp!=null&&dTemp<21),R_>=35?R_+'% chance of rain':W_>=15?'wind to '+W_+' kt':'light wind, mostly dry')],
      ['Boat',v(warned||W_>=20||(so!=null&&so>=8),W_>=13||(so!=null&&so>=5),warned?'warning in force':so!=null?so+' ft outside the reef, '+W_+' kt':'wind to '+W_+' kt')],
      ['Snorkel',v((si!=null&&si>=3)||W_>=18,(si!=null&&si>=2)||W_>=12,si!=null?si+' ft inside the reef':'wind to '+W_+' kt')],
      ['Run',v((feels!=null&&feels>=32)||R_>=70,R_>=40||(dew!=null&&dew>=22),R_>=40?R_+'% chance of rain':comfort?comfort+' air':'fine')],
      ['Laundry',v(R_>=50,R_>=30,R_+'% chance of rain')]];
  })();
  const word={go:'Go',maybe:'Maybe',skip:'Skip'};
  // 3. Boat day: the wind for the daylight hours, and the anchorages that sit in the lee of it. Each anchorage is
  // listed with the compass bearing its mouth faces and how wide that opening is; wind from inside that arc blows
  // straight in. This is a guide from the shape of the coast, not a chart.
  const COVES=[['Paradise Lakes','among the islands of the Great Sound',0,25],['Ely&#39;s Harbour','Sandys',270,45],['Mangrove Bay','Somerset',45,60],['Jew&#39;s Bay','Southampton',0,60],['Riddell&#39;s Bay','Warwick',340,60],
    ['Granaway Deep','the south side of Hamilton Harbour',10,50],['Somerset Long Bay','Sandys',315,80],['Shelly Bay','Hamilton Parish',350,80],['Bailey&#39;s Bay','Hamilton Parish',0,70],['Whalebone Bay','Ferry Reach',320,60],
    ['Convict Bay, St George&#39;s Harbour','under the town',180,50],['Tucker&#39;s Town Bay','Castle Harbour',30,70],['Grassy Bay','off Dockyard',60,70],['Horseshoe Bay','the south shore, inside the reef line',180,90]];
  const arc=(a,b)=>{const d=Math.abs(a-b)%360;return d>180?360-d:d};
  function boatFor(rows,label,marineIdx){
    if(!rows.length)return null;
    const sx=rows.reduce((t,r)=>t+Math.sin(r.dir*Math.PI/180),0), cx=rows.reduce((t,r)=>t+Math.cos(r.dir*Math.PI/180),0), dir=(Math.atan2(sx,cx)*180/Math.PI+360)%360;
    const lo=Math.round(Math.min(...rows.map(r=>r.wind))), hi=Math.round(Math.max(...rows.map(r=>r.wind))), rain=Math.max(...rows.map(r=>r.rain||0));
    const txt=((W.marine&&W.marine.periods&&W.marine.periods[marineIdx])||{lines:[]}).lines.join(' '), mo=txt.match(new RegExp('outside the reef ([0-9]+)(?: to ([0-9]+))? ?ft','i')), out=mo?+(mo[2]||mo[1]):null;
    const v=(warned&&marineIdx<2)||hi>=20||(out!=null&&out>=8)?'skip':hi>=13||(out!=null&&out>=5)?'maybe':'go';
    const lee=COVES.map(c=>({n:c[0],w:c[1],gap:arc(dir,c[2])-c[3]})).filter(c=>c.gap>=25).sort((a,b)=>b.gap-a.gap).slice(0,3);
    return {label:label,dir:dir,name:pts16[Math.round(dir/22.5)%16],lo:lo,hi:hi,rain:rain,out:out,v:v,lee:lee};
  }
  const dayHours=iso=>(W.hourly||[]).filter(r=>r.t.slice(0,10)===iso&&+r.t.slice(11,13)>=8&&+r.t.slice(11,13)<=18&&r.dir!=null);
  const boats=[boatFor(dayHours(bdaDay).filter(r=>r.t.slice(11,13)>=bdaNow.slice(0,2)),'Today',0),W.days&&W.days[1]?boatFor(dayHours(W.days[1].date),'Tomorrow',2):null].filter(Boolean);
  const boatLine=b=>'<div class="wboat '+b.v+'"><div class="hd"><b>'+b.label+'</b><span class="v">'+word[b.v]+'</span></div><p>Wind from the '+b.name+', '+(b.lo===b.hi?b.hi:b.lo+' to '+b.hi)+' kt'+(b.out!=null?', seas to '+b.out+' ft outside the reef':'')+(b.rain>=40?', '+b.rain+'% chance of rain':'')+'.</p>'+(b.lee.length?'<p><span class="lee">Out of the wind:</span> '+b.lee.map(c=>c.n+' ('+c.w+')').join(', ')+'.</p>':'<p>No anchorage on the list sits clearly in the lee of this wind.</p>')+'</div>';
  function boatCard(){
    return boats.length?'<div class="wcard sea wseac"><h3>Boat day</h3>'+boats.map(boatLine).join('')+'<p class="wsrc">Anchorages are picked from the shape of the coast and the forecast wind direction. It is a guide, not a chart: check depths, reefs, moorings and the marine forecast yourself.</p></div>':'';
  }
  // 3, 4, 6, 11. Four small dials: wind, sun, UV, moon
  function dials(){
    let o='';
    if(ktNow!=null){const d=cur.dir!=null?cur.dir:null, nm=d!=null?pts16[Math.round(d/22.5)%16]:String((W.now&&W.now.wind)||'').split(' ')[0];
      o+='<div class="wdial"><h3>Wind</h3><svg viewBox="0 0 120 120" role="img" aria-label="Wind from '+esc(nm)+' at '+Math.round(ktNow)+' knots"><circle cx="60" cy="60" r="50" fill="none" stroke="#4b2d8a" stroke-width="2"/>'+
        [['N',60,20],['E',104,64],['S',60,108],['W',16,64]].map(a=>'<text x="'+a[1]+'" y="'+a[2]+'" text-anchor="middle" font-size="11" font-weight="800" fill="#cdbbea">'+a[0]+'</text>').join('')+
        (d!=null?'<g transform="rotate('+(d+180)+' 60 60)"><path d="M60 96 V34" stroke="#2af0d9" stroke-width="4" stroke-linecap="round"/><path d="M60 18 L70 38 H50 Z" fill="#2af0d9"/></g>':'')+
        '<circle cx="60" cy="60" r="21" fill="#241552"/><text x="60" y="62" text-anchor="middle" font-size="19" font-weight="800" fill="#fff">'+Math.round(ktNow)+'</text><text x="60" y="74" text-anchor="middle" font-size="9" font-weight="700" fill="#cdbbea">kt</text></svg><p>From the '+esc(nm)+(cur.gust!=null?', gusts '+Math.round(cur.gust)+' kt':'')+'</p></div>';}
    if(sun.sunrise&&sun.sunset){const a=hm(sun.sunrise), b=hm(sun.sunset), n=hm(bdaNow), fr=Math.min(1,Math.max(0,(n-a)/(b-a))), ang=Math.PI*(1-fr), sx=60+48*Math.cos(ang), sy=84-48*Math.sin(ang), up=n>=a&&n<=b, left=b-n;
      o+='<div class="wdial"><h3>Sun</h3><svg viewBox="0 0 120 100" role="img" aria-label="Sunrise '+t12h(sun.sunrise)+', sunset '+t12h(sun.sunset)+'"><path d="M12 84 A48 48 0 0 1 108 84" fill="none" stroke="#4b2d8a" stroke-width="2" stroke-dasharray="3 5"/><path d="M4 84 H116" stroke="#ff4fa3" stroke-width="2"/>'+
        (up?'<circle cx="'+sx.toFixed(1)+'" cy="'+sy.toFixed(1)+'" r="15" fill="#ffb25e" opacity=".3"/><circle cx="'+sx.toFixed(1)+'" cy="'+sy.toFixed(1)+'" r="9" fill="#fff27a"/>':'<circle cx="60" cy="92" r="9" fill="#fff27a" opacity=".35"/>')+
        '<text x="12" y="98" text-anchor="middle" font-size="9" font-weight="700" fill="#cdbbea">'+t12h(sun.sunrise).replace(' am','')+'</text><text x="108" y="98" text-anchor="middle" font-size="9" font-weight="700" fill="#cdbbea">'+t12h(sun.sunset).replace(' pm','')+'</text></svg><p>'+
        (up?Math.floor(left/60)+' h '+(left%60)+' min of daylight left':n<a?'Sunrise at '+t12h(sun.sunrise):'Sun is down. Up again at '+t12h((W.days&&W.days[1]&&W.days[1].sunrise)||sun.sunrise))+'</p></div>';}
    const uvRows=(W.hourly||[]).filter(r=>r.t.slice(0,10)===bdaDay&&r.uv!=null), uvMax=uvRows.length?Math.max(...uvRows.map(r=>r.uv)):num(today.uv);
    if(uvMax!=null){const hot=uvRows.filter(r=>r.uv>=3), cat=uvMax<3?'Low':uvMax<6?'Moderate':uvMax<8?'High':uvMax<11?'Very high':'Extreme', px=10+100*Math.min(11,uvMax)/11;
      o+='<div class="wdial"><h3>UV</h3><svg viewBox="0 0 120 100" role="img" aria-label="UV index peaks at '+Math.round(uvMax)+', '+cat+'"><defs><linearGradient id="wuv" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2af0d9"/><stop offset=".35" stop-color="#fff27a"/><stop offset=".65" stop-color="#ffb25e"/><stop offset="1" stop-color="#ff4fa3"/></linearGradient></defs><text x="60" y="46" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">'+Math.round(uvMax)+'</text><text x="60" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#cdbbea">'+cat+'</text><rect x="10" y="76" width="100" height="8" rx="4" fill="url(#wuv)"/><circle cx="'+px.toFixed(1)+'" cy="80" r="7" fill="#fff" stroke="#241552" stroke-width="3"/></svg><p>'+
        (hot.length?'Sunscreen from '+hr(hot[0].t).replace('am',' am').replace('pm',' pm')+' to '+hr(String(hot[hot.length-1].t).slice(0,11)+pad(+hot[hot.length-1].t.slice(11,13)+1)+':00').replace('am',' am').replace('pm',' pm'):'No sunscreen needed today')+'</p></div>';}
    {const P=29.530588853, age=((Date.now()/86400000-10962.76)%P+P)%P, fr=age/P, lit=(1-Math.cos(2*Math.PI*fr))/2, R=30, rx=(R*Math.abs(Math.cos(2*Math.PI*fr))).toFixed(1);
      const name=fr<0.03||fr>0.97?'New moon':fr<0.22?'Waxing crescent':fr<0.28?'First quarter':fr<0.47?'Waxing gibbous':fr<0.53?'Full moon':fr<0.72?'Waning gibbous':fr<0.78?'Last quarter':'Waning crescent';
      const path=fr<0.5?'M60 20 A30 30 0 0 1 60 80 A'+rx+' 30 0 0 '+(fr<0.25?0:1)+' 60 20 Z':'M60 20 A30 30 0 0 0 60 80 A'+rx+' 30 0 0 '+(fr>0.75?1:0)+' 60 20 Z';
      const toFull=((P/2-age)%P+P)%P, toNew=P-age, nextIsFull=toFull<toNew, dd=new Date(Date.now()+(nextIsFull?toFull:toNew)*86400000);
      o+='<div class="wdial"><h3>Moon</h3><svg viewBox="0 0 120 100" role="img" aria-label="'+name+', '+Math.round(lit*100)+' percent lit"><circle cx="60" cy="50" r="38" fill="#ff4fa3" opacity=".12"/><circle cx="60" cy="50" r="30" fill="#3a2a6e"/><path d="'+path+'" fill="#fdf3ff"/></svg><p>'+name+', '+Math.round(lit*100)+'% lit. '+(nextIsFull?'Full':'New')+' moon '+dd.toLocaleDateString('en-GB',{timeZone:'Atlantic/Bermuda',weekday:'short',day:'numeric',month:'short'})+'</p></div>';}
    return o?'<div class="wdials">'+o+'</div>':'';
  }
  // 9. Sea state at a glance, from the BWS marine forecast
  function seaCard(){
    if(!seaIn&&!seaOut)return '';
    const bar=(lab,v)=>v?'<div class="wsea"><span>'+lab+'</span><div class="trk"><i style="width:'+Math.min(100,v[1]/12*100).toFixed(0)+'%"></i></div><b>'+(v[0]===v[1]?v[1]:v[0]+' to '+v[1])+' ft</b></div>':'';
    return '<div class="wcard sea wseac"><h3>Sea state '+(late?'tonight':'today')+'</h3>'+bar('Inside the reef',seaIn)+bar('Outside the reef',seaOut)+'<p>'+(W.climate&&W.climate.sea_surface?'Water '+esc(W.climate.sea_surface.split('/')[0].trim().replace(' C','°C'))+'. ':'')+(warned?'A marine warning is in force.':'No marine warnings.')+'</p></div>';
  }
  // 8. Rain for the tank. Figures are Bermuda's own: Imperial gallons, the Department of Health's yield (a 3,000 sq ft
  // catchment gives 86,580 gallons in an average 55.5 inch year, which is 0.52 gallons per square foot per inch) and
  // the Government's tank advice. The roof size typed in is kept on that device only.
  const rainMm=num(W.climate&&W.climate.rain_month), YIELD=0.52, YEAR_IN=55.5;
  // The storms Bermuda remembers: a hand kept list (events/data/hurricanes.json), folded by century.
  function stormCard(){
    let H={}; try{H=JSON.parse(document.getElementById('storms-data').textContent)}catch(e){}
    if(!(H.eras||[]).length)return '';
    return '<div class="wcard"><h3>Storms Bermuda remembers</h3><p class="wsyn">'+esc(H.lead||'')+'</p>'+H.eras.map((e,i)=>'<details class="bmore"'+(i===H.eras.length-1?' open':'')+'><summary>'+esc(e.name)+'</summary><ul>'+e.storms.map(x=>'<li><b>'+esc(x[0])+'</b>: '+esc(x[1])+'</li>').join('')+'</ul></details>').join('')+'<p class="wsrc">'+esc(H.credit||'')+(H.url?' <a href="'+esc(H.url)+'" target="_blank" rel="noopener">Read the full timeline</a>':'')+'</p></div>';
  }
  function tankCard(){
    if(rainMm==null)return '';
    const inch=rainMm/25.4, avg=YEAR_IN/12, mname=now.toLocaleDateString('en-GB',{timeZone:'Atlantic/Bermuda',month:'long'});
    return '<h2 class="w">Rain for the tank</h2><div class="wcard wtank"><div class="big">'+inch.toFixed(2)+' in</div><p>'+rainMm+' mm at the airport so far in '+mname+'. An average Bermuda month brings about '+avg.toFixed(1)+' inches ('+YEAR_IN+' inches a year).</p>'+
      '<div class="trk" role="img" aria-label="'+Math.round(inch/avg*100)+' percent of an average month"><i style="width:'+Math.min(100,inch/avg*100).toFixed(0)+'%"></i></div>'+
      '<label class="wroof">My roof is <input id="wroof" type="number" inputmode="numeric" min="100" max="20000" step="50" placeholder="1500"> square feet</label><p id="wroofout"></p>'+
      '<p class="wsrc">Tank size in Imperial gallons is length x width x depth in feet x 6.25. When you buy water, fill to about half so there is room for rain. Yield is the Department of Health figure of 0.52 gallons per square foot of roof per inch of rain.</p></div>';
  }
  function tankWire(){
    const inp=document.getElementById('wroof'), out=document.getElementById('wroofout'); if(!inp||!out)return;
    try{const v=localStorage.getItem('hub-roof-sqft');if(v)inp.value=v}catch(e){}
    const show=()=>{const a=+inp.value>0?+inp.value:1000, g=rainMm/25.4*a*YIELD, yr=YEAR_IN*a*YIELD;
      out.textContent=(+inp.value>0?'Your roof':'Every 1,000 square feet of roof')+' has caught about '+Math.round(g).toLocaleString('en-US')+' Imperial gallons this month. In an average year it catches about '+Math.round(yr).toLocaleString('en-US')+', or '+Math.round(yr/365)+' a day.';};
    inp.addEventListener('input',()=>{try{localStorage.setItem('hub-roof-sqft',inp.value)}catch(e){}show()});
    show();
  }
  // Tide graph: the rise and fall at St George's over today and tomorrow, drawn from the BWS high and low times
  // (a smooth curve between each high and low), with a line at the time now in Bermuda.
  function tideGraph(){
    const bdaDate=now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'});
    const dayNo=s=>Math.round(Date.UTC(+s.slice(0,4),+s.slice(5,7)-1,+s.slice(8,10))/86400000);
    const d0=dayNo(bdaDate), ev=[];
    for(const d of (W.tides||[]))for(const e of d.events){const m=(dayNo(d.date)-d0)*1440+(+e.time.slice(0,2))*60+(+e.time.slice(3,5));ev.push({m:m,ft:+e.ft,kind:e.kind,time:e.time});}
    ev.sort((a,b)=>a.m-b.m);
    const SPAN=2880, inwin=ev.filter(e=>e.m>=0&&e.m<=SPAN);
    if(ev.length<3||inwin.length<3)return '';
    const hAt=m=>{for(let i=0;i<ev.length-1;i++){const a=ev[i],b=ev[i+1];if(m>=a.m&&m<=b.m)return a.ft+(b.ft-a.ft)*(1-Math.cos(Math.PI*(m-a.m)/(b.m-a.m)))/2;}return null};
    const VW=720, VH=222, L=10, R=710, T=44, B=146;
    const lo=Math.min(...ev.map(e=>e.ft))-0.2, hi=Math.max(...ev.map(e=>e.ft))+0.2;
    const X=m=>L+(R-L)*m/SPAN, Y=ft=>B-(B-T)*(ft-lo)/(hi-lo);
    const t12=t=>{const hh=+t.slice(0,2);return (hh%12||12)+':'+t.slice(3,5)+(hh<12?' am':' pm')};
    let pts=[];
    for(let m=0;m<=SPAN;m+=10){const v=hAt(m);if(v!=null)pts.push([X(m),Y(v)]);}
    if(pts.length<2)return '';
    const line='M'+pts.map(p=>p[0].toFixed(1)+' '+p[1].toFixed(1)).join(' L');
    let s='<svg viewBox="0 0 '+VW+' '+VH+'" role="img" aria-label="Tide height at St George&#39;s over today and tomorrow">';
    s+='<defs><linearGradient id="wtg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2af0d9" stop-opacity=".55"/><stop offset="1" stop-color="#2af0d9" stop-opacity=".04"/></linearGradient></defs>';
    const names=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'], wd=new Date(bdaDate+'T12:00:00Z').getUTCDay();
    for(let k=0;k<=8;k++){const m=k*360, x=X(m), hh=(k*6)%24, lab=hh===0?(k===8?'':names[(wd+k/4)%7]):hh===6?'6 am':hh===12?'noon':'6 pm';
      s+='<path d="M'+x.toFixed(1)+' '+(T-14)+' V'+(B+8)+'" stroke="#fdf3ff" stroke-width="'+(hh===0?1.2:0.6)+'" opacity="'+(hh===0?0.45:0.18)+'"/>';
      if(lab)s+='<text x="'+(x+(hh===0?4:0)).toFixed(1)+'" y="'+(VH-10)+'" text-anchor="'+(hh===0?'start':'middle')+'" font-size="12" font-weight="'+(hh===0?800:600)+'" fill="'+(hh===0?'#fdf3ff':'#cdbbea')+'">'+lab+'</text>';}
    s+='<path d="'+line+' L'+pts[pts.length-1][0].toFixed(1)+' '+(B+8)+' L'+pts[0][0].toFixed(1)+' '+(B+8)+' Z" fill="url(#wtg)"/>';
    s+='<path d="'+line+'" fill="none" stroke="#2af0d9" stroke-width="7" opacity=".25" stroke-linecap="round"/><path d="'+line+'" fill="none" stroke="#2af0d9" stroke-width="2.6" stroke-linecap="round"/>';
    for(const e of inwin){const x=Math.min(R-34,Math.max(L+34,X(e.m))), y=Y(e.ft), up=e.kind==='High';
      s+='<circle cx="'+X(e.m).toFixed(1)+'" cy="'+y.toFixed(1)+'" r="4.5" fill="'+(up?'#fff27a':'#ff4fa3')+'"/>';
      s+='<text x="'+x.toFixed(1)+'" y="'+(up?y-22:y+19).toFixed(1)+'" text-anchor="middle" font-size="12" font-weight="800" fill="#fdf3ff">'+t12(e.time)+'</text>';
      s+='<text x="'+x.toFixed(1)+'" y="'+(up?y-9:y+32).toFixed(1)+'" text-anchor="middle" font-size="11" font-weight="600" fill="#cdbbea">'+(up?'High ':'Low ')+e.ft+' ft</text>';}
    const nm=(+bdaNow.slice(0,2))*60+(+bdaNow.slice(3,5)), nv=hAt(nm);
    let cap='';
    if(nv!=null){const later=hAt(nm+20), dir=later==null?'':later>nv?'rising':'falling', nx=X(nm);
      s+='<path d="M'+nx.toFixed(1)+' '+(T-14)+' V'+(B+8)+'" stroke="#ff4fa3" stroke-width="2"/><circle cx="'+nx.toFixed(1)+'" cy="'+Y(nv).toFixed(1)+'" r="6" fill="#ff4fa3" stroke="#fff" stroke-width="2"/>';
      s+='<text x="'+Math.min(R-20,Math.max(L+20,nx)).toFixed(1)+'" y="'+(T-20)+'" text-anchor="middle" font-size="12" font-weight="800" fill="#ff4fa3">Now</text>';
      const nxt=ev.find(e=>e.m>nm);
      cap='About '+nv.toFixed(1)+' ft and '+dir+' now'+(nxt?', '+nxt.kind.toLowerCase()+' tide at '+t12(nxt.time):'')+'.';}
    s+='</svg>';
    if(sun.sunrise&&sun.sunset){const a=hm(sun.sunrise), b=hm(sun.sunset), lowDay=ev.find(e=>e.kind==='Low'&&e.m>nm&&e.m<SPAN&&(e.m%1440)>=a&&(e.m%1440)<=b);
      if(lowDay)cap+=' Most sand showing at the beach: '+t12(lowDay.time)+(lowDay.m>=1440?' tomorrow':' today')+' ('+lowDay.ft+' ft).';}
    return '<div class="wtg"><div class="wtgs">'+s+'</div><p class="wsrc">'+cap+' Heights between the listed highs and lows are a smooth estimate, not a measurement.</p></div>';
  }
  let html='';
  for(const w of (W.warnings||[]).filter(w=>!boatOnly(w)))html+='<div class="wwarn">'+esc(w.title)+(w.valid?'<small>'+esc(w.valid)+'</small>':'')+'</div>';
  // The page is in three groups (class wxg) and the buttons at the top show one at a time. It always opens on Now.
  html+='<div class="xchips" id="wxch" role="group" aria-label="Which part of Weather">'+[['now','Now'],['week','The week'],['more','More']].map(c=>'<button type="button" data-wx="'+c[0]+'" aria-pressed="'+(c[0]==='now')+'">'+c[1]+'</button>').join('')+'</div><div class="wxg" data-g="now">';
  if(W.now&&W.now.temp){
    const bits=[];
    if(feels!=null)bits.push('Feels like '+Math.round(feels)+'°'+(comfort?' and '+comfort:''));
    bits.push('wind '+esc(W.now.wind),'humidity '+esc(W.now.rh));
    if(W.climate&&W.climate.sea_surface)bits.push('sea '+esc(W.climate.sea_surface.split('/')[0]));
    html+='<div class="whero '+mood+'"><div class="wnow"><span class="big">'+esc((W.now.temp.split('/')[0]||'').replace('°C','°'))+'</span><span class="sky">'+esc(W.now.sky)+'</span><span class="meta">'+bits.join(', ')+'<br>At the airport, '+esc(W.now.time)+'</span></div>'+scene()+'</div>';
  }
  if(W.headline)html+='<div class="whead">'+esc(W.headline)+'</div>';
  if(rainLine)html+='<p class="wnext">'+esc(rainLine)+'</p>';
  if(acts.length)html+='<div class="wacts" role="list" aria-label="'+(late?'Tomorrow':'Today')+' at a glance">'+acts.map(a=>'<div class="wact '+a[1].v+'" role="listitem"><b>'+a[0]+'</b><span class="v">'+word[a[1].v]+'</span><span class="y">'+esc(a[1].why)+'</span></div>').join('')+'</div>';
  html+='<div id="wradar"></div>';
  if(W.synopsis)html+='<p class="wsyn">'+esc(W.synopsis)+'</p>';
  html+='<div class="wcards">';
  for(const [p,cls] of [[today,'day'],[tonight,'eve']]){ if(!p.label)continue; html+='<div class="wcard '+cls+'"><h3>'+esc(p.label)+'</h3><div class="hl">'+esc(p.high?'High '+p.high:'')+esc(p.low?(p.high?', ':'')+'Low '+p.low:'')+(p.uv?', UV '+esc(p.uv):'')+'</div><p>'+esc((p.lines||[]).join(' '))+'</p></div>'; }
  html+='</div>';
  if(h.length){html+='<h2 class="w">Next 24 hours</h2><div class="wstrip">'+h.map((r,i)=>'<div class="whr'+(i===0?' now':'')+'"><div>'+hr(r.t)+'</div><div class="t">'+Math.round(r.temp)+'°</div><div class="r">'+(r.rain!=null?r.rain+'%':'')+'</div><div class="w">'+Math.round(r.wind)+' '+arrow((r.dir||0)+180)+'</div></div>').join('')+'</div><p class="wsrc">Rain chance and wind in knots from the Open-Meteo model. The words on this page are the Bermuda Weather Service, which is the one to trust when they disagree.</p>';}
  html+='</div><div class="wxg" data-g="week" hidden>';
  const week=W.forecast.slice(2);
  if(week.length){html+='<h2 class="w">The week</h2><div class="wweek">'+week.map(p=>'<div class="wday"><span class="d">'+esc(p.label)+'</span><span class="tx">'+esc((p.lines||[])[0]||'')+'</span><span class="hl">'+esc(p.high?p.high.split(' / ')[0]:'')+(p.low?' / '+esc(p.low.split(' / ')[0]):'')+'</span></div>').join('')+'</div>';}
  html+=dials();
  // The sea has its own tab (Ocean): ships first, then the boat day, sea state, marine forecast and tides.
  let ocean='<h2 class="xtitle">Ocean</h2><p class="xlead">Ships around the island, the boat day, the sea and the tides.</p>'
    +'<div class="xchips" id="occh" role="group" aria-label="Which part of Ocean">'+[['ships','Ships'],['boat','Boat day'],['water','On the water'],['beaches','Beaches'],['tides','Tides'],['science','Science'],['all','All']].map(c=>'<button type="button" data-oc="'+c[0]+'" aria-pressed="false">'+c[1]+'</button>').join('')+'</div>';
  for(const w of (W.warnings||[]))ocean+='<div class="wwarn">'+esc(w.title)+(w.valid?'<small>'+esc(w.valid)+'</small>':'')+'</div>';
  // Each part of the page sits in a group (class ocg) that the buttons at the top show or hide.
  ocean+='<div class="ocg" data-g="ships"><div id="oships"></div>';
  // Ships due this week, from the saved weekly schedule (ships-data). Cruise ships are marked.
  let SH={};try{SH=JSON.parse(document.getElementById('ships-data').textContent)}catch(e){}
  // Tap a ship: a panel under its day with what is known and links to see where it is now. Live positions are
  // not shown here because no free feed hears ships at Bermuda, so the links open VesselFinder and MarineTraffic.
  document.addEventListener('click',e=>{const b=e.target.closest('button.sbtn[data-ship]');if(!b)return;
    const x=(SH.ships||[])[+b.dataset.ship], row=b.closest('.sdue'), box=row&&row.querySelector('.sinfo');if(!x||!box)return;
    const was=b.getAttribute('aria-expanded')==='true';
    row.querySelectorAll('button.sbtn').forEach(o=>o.setAttribute('aria-expanded','false'));
    if(was){box.hidden=true;return}
    b.setAttribute('aria-expanded','true');
    const facts=[x.kind.charAt(0).toUpperCase()+x.kind.slice(1)].concat(x.built?['built '+x.built]:[],x.length_m?[x.length_m+' m long']:[]).join(', ');
    const said=(x.said_name||x.said_kind)?'<p class="wsrc" style="color:inherit;opacity:.75">The schedule called it '+esc(x.said_name||x.name)+(x.said_kind?', a '+esc(x.said_kind):'')+'.</p>':'';
    const vf=x.imo?'https://www.vesselfinder.com/vessels/details/'+x.imo:'https://www.vesselfinder.com/vessels?name='+encodeURIComponent(x.name);
    const mt='https://www.marinetraffic.com/en/ais/index/search/all?keyword='+encodeURIComponent(x.imo||x.name);
    box.innerHTML='<p><b>'+esc(x.name)+'</b></p><p>'+esc(facts)+'. Due '+esc(x.day)+'.</p>'+said
      +'<div class="wlinks"><a href="'+vf+'" target="_blank" rel="noopener">Where is it now: VesselFinder</a><a href="'+mt+'" target="_blank" rel="noopener">MarineTraffic</a></div>'
      +'<p class="wsrc" style="color:inherit;opacity:.75">'+(x.imo?'':'These links search by name, so pick the right ship from the list. ')+'The schedule gives the arrival day only.</p>';
    box.hidden=false;});
  if(SH&&SH.ships&&SH.ships.length){
    const bd=now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), days=[...new Set(SH.ships.map(x=>x.date))].sort();
    ocean+='<div class="wcard sea"><h3>Due in port this week</h3>'+days.map(d=>'<div class="sdue'+(d===bd?' now':d<bd?' past':'')+'"><b>'+esc(new Date(d+'T12:00:00Z').toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'short',timeZone:'UTC'}))+(d===bd?', today':'')+'</b>'+SH.ships.map((x,i)=>[x,i]).filter(a=>a[0].date===d).map(a=>'<button type="button" class="sbtn'+(a[0].kind==='cruise ship'?' cr':'')+'" data-ship="'+a[1]+'" aria-expanded="false">'+esc(a[0].name)+' <i>'+esc(a[0].kind)+'</i></button>').join('')+'<div class="sinfo" hidden></div></div>').join('')
      +'<p class="wsrc">Arrivals from the Department of Marine and Ports weekly schedule, as published by <a href="'+esc(SH.source)+'" target="_blank" rel="noopener" style="color:#2af0d9">Bernews</a>. The schedule changes, and it lists the day a ship arrives, not how long it stays.</p></div>';
  }
  ocean+='</div><div class="ocg" data-g="science"><div id="oae"></div><div id="obios"></div></div><div class="ocg" data-g="beaches">';
  // Best beaches. Wind blowing onto a beach makes chop and shore break; wind blowing off it leaves the water flat.
  // Each beach has the bearing it faces, so the part of the wind that blows onshore is wind speed times the cosine
  // of the angle between the two. A cove takes about half of that away. Swell is not in the saved data.
  let XB=[];try{XB=(JSON.parse(document.getElementById('explore-data').textContent).sites||[]).filter(s=>s.kind==='beach'&&s.faces!=null)}catch(e){}
  if(XB.length&&(W.hourly||[]).length){
    const hNow=+bdaNow.slice(0,2), dInfo=d=>(W.days||[]).find(x=>x.date===d)||{}, dn0=dInfo(bdaDay).sunset?+dInfo(bdaDay).sunset.slice(0,2):18;
    const useToday=hNow<dn0-1, bDay=useToday?bdaDay:((W.days||[])[1]||{}).date, dn=dInfo(bDay).sunset?+dInfo(bDay).sunset.slice(0,2):18;
    const rows=(W.hourly||[]).filter(r=>r.t.slice(0,10)===bDay&&r.wind!=null&&r.dir!=null&&+r.t.slice(11,13)>=(useToday?hNow:9)&&+r.t.slice(11,13)<dn);
    if(rows.length){
      const rad=Math.PI/180, sx=rows.reduce((t,r)=>t+r.wind*Math.sin(r.dir*rad),0)/rows.length, cx=rows.reduce((t,r)=>t+r.wind*Math.cos(r.dir*rad),0)/rows.length;
      const kt=Math.round(rows.reduce((t,r)=>t+r.wind,0)/rows.length), wd=(Math.atan2(sx,cx)/rad+360)%360;
      const scored=XB.map(s=>{const on=Math.max(0,sx*Math.sin(s.faces*rad)+cx*Math.cos(s.faces*rad))*(s.cove?0.5:1);return {s:s,on:on}}).sort((a,b)=>a.on-b.on||a.s.name.localeCompare(b.s.name));
      const word=on=>on<5?'flat water':on<10?'light chop':on<16?'choppy':'rough';
      const calm=scored.filter(x=>x.on<5), mid=scored.filter(x=>x.on>=5&&x.on<16), rough=scored.filter(x=>x.on>=16);
      const row=x=>'<button type="button" class="bbeach" data-site="'+esc(x.s.id)+'"><b>'+esc(x.s.name)+'</b><span>'+esc(x.s.parish)+(x.s.cove?', sheltered cove':'')+'</span><i class="'+(x.on<5?'c':x.on<16?'m':'r')+'">'+word(x.on)+'</i></button>';
      const wet=Math.max(...rows.map(r=>r.rain||0)), when=useToday?'the rest of today':'tomorrow, 9am to sunset';
      ocean+='<div class="wcard"><h3>Best beaches '+(useToday?'today':'tomorrow')+'</h3><p>Wind from the '+['north','north east','east','south east','south','south west','west','north west'][Math.round(wd/45)%8]+' at about '+kt+' kt for '+when+(wet>=60?', with rain likely':'')+'. '
        +(kt<8?'Light wind, so almost every beach should be calm.':calm.length?'These are in its lee, so the water should be flattest there.':'It is blowing onto every beach on the list, so these are only the least exposed.')+'</p>'
        +(calm.length?calm:scored).slice(0,6).map(row).join('')
        +(rough.length?'<p class="tmuted" style="margin-top:10px"><b>Taking the wind head on:</b> '+rough.slice(-6).reverse().map(x=>esc(x.s.name)).join(', ')+'.</p>':'')
        +(mid.length||calm.length>6?'<details class="bmore"><summary>All '+scored.length+' beaches, calmest first</summary>'+scored.map(row).join('')+'</details>':'')
        +'<p class="wsrc">Worked out from the wind forecast and the way each beach faces. It does not know about swell, which can wrap round onto a beach the wind is blowing off, or about rip currents. Look before you swim.</p></div>';
    }
  }
  ocean+='</div><div class="ocg" data-g="boat">';
  if(W.marine&&W.marine.periods&&W.marine.periods.length){ocean+='<h2 class="w">On the water</h2>'+(W.marine.synopsis?'<p class="wsyn">'+esc(W.marine.synopsis)+'</p>':'')+'<div class="wcards">'+boatCard()+seaCard()+W.marine.periods.slice(0,3).map(p=>'<div class="wcard sea"><h3>'+esc(p.label)+'</h3><p>'+esc((p.lines||[]).join(' '))+'</p></div>').join('')+'</div>';}
  ocean+='<div class="wcard"><h3>Kite, wing foil or windsurf?</h3><p>The wind hour by hour and the beaches that work in it are on the Sports tab.</p><div class="wlinks"><a href="#sports" id="ocsports">Open wind sports</a></div></div>';
  ocean+='</div><div class="ocg" data-g="tides">';
  if(tides.length){ocean+='<h2 class="w">Tides at St George&#39;s</h2>'+tideGraph()+'<div class="wtides">'+tides.map(d=>'<div class="wtide"><b>'+esc(d.day)+'</b>'+d.events.map(e=>'<div class="'+(e.kind==='High'?'hi':'')+'">'+esc(e.kind)+' '+esc(e.time)+' <span style="opacity:.6">'+esc(e.ft)+' ft</span></div>').join('')+'</div>').join('')+'</div>';}
  ocean+='</div>';
  // On the water: jet skis, parasailing, glass bottom boats, rentals and fishing charters. The cards are kept in
  // explore.json (kind onwater) and shown here in full, so nobody is sent to Explore to read them.
  (function(){let XO={};try{XO=JSON.parse(document.getElementById('explore-data').textContent)}catch(e){}
    const ow=(XO.sites||[]).filter(s=>s.kind==='onwater'); if(!ow.length)return;
    ocean+='<div class="ocg" data-g="water"><h2 class="w">On the water</h2>'+ow.map(s=>'<div class="wcard sea" style="margin-bottom:12px"><h3>'+esc(s.name)+'</h3>'+(s.era?'<p class="hl">'+esc(s.era)+'</p>':'')+'<p>'+esc(s.story||'')+'</p>'
      +(s.sections||[]).map(c=>'<p style="margin-top:8px"><b>'+esc(c[0])+'</b></p><ul style="margin:4px 0 0;padding-left:20px;font-size:14px;line-height:1.45">'+c[1].map(t=>'<li>'+esc(t)+'</li>').join('')+'</ul>').join('')
      +(s.kids?'<p style="margin-top:8px"><b>With children:</b> '+esc(s.kids)+'</p>':'')+(s.access?'<p style="margin-top:8px"><b>Booking:</b> '+esc(s.access)+'</p>':'')
      +((s.links||[]).length?'<p class="wsrc" style="margin-top:8px">'+s.links.map(l=>'<a href="'+esc(l[1])+'" target="_blank" rel="noopener">'+esc(l[0])+'</a>').join(' &middot; ')+'</p>':'')+'</div>').join('')
      +'<p class="wsrc">Operators and seasons were read in December 2026. Call ahead: prices change with the season.</p></div>';})();
  ocean+='<p class="wsrc">Marine forecast and tides from the Bermuda Weather Service, issued '+esc(W.issued)+'. Collected '+esc(W.asof)+'.</p>';
  const ocEl=document.getElementById('oc'); if(ocEl){ocEl.innerHTML=ocean;if(window.hubAE)window.hubAE();if(window.hubBIOS)window.hubBIOS();
    // the buttons at the top: one part at a time, the last pick kept on this phone, a button with nothing behind it hidden
    (function(){const ch=document.getElementById('occh'), gs=[...ocEl.querySelectorAll('.ocg')]; if(!ch||!gs.length)return;
      const has=g=>!!g&&(g.textContent.trim()!==''||!!g.querySelector('#oships,iframe,svg,img,canvas'));
      const bs=[...ch.querySelectorAll('button')]; bs.forEach(b=>{if(b.dataset.oc!=='all')b.hidden=!has(gs.find(g=>g.dataset.g===b.dataset.oc))});
      const pick=k=>{const ok=bs.find(b=>b.dataset.oc===k&&!b.hidden); if(!ok)k=(bs.find(b=>!b.hidden)||{dataset:{oc:'all'}}).dataset.oc;
        gs.forEach(g=>{g.hidden=k!=='all'&&g.dataset.g!==k}); bs.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.oc===k)));
        try{localStorage.setItem('hub-oc',k)}catch(e){} try{window.dispatchEvent(new Event('resize'))}catch(e){}};
      ch.addEventListener('click',e=>{const b=e.target.closest('button[data-oc]'); if(b)pick(b.dataset.oc)});
      window.hubOcean=pick; let k='ships'; try{k=localStorage.getItem('hub-oc')||'ships'}catch(e){} pick(k)})();
    ocEl.addEventListener('click',e=>{const b=e.target.closest('button[data-site]');if(b)document.dispatchEvent(new CustomEvent('hub-open',{detail:b.dataset.site}))});const os=document.getElementById('ocsports');if(os)os.addEventListener('click',e=>{e.preventDefault();go('sports')});}
  html+='</div><div class="wxg" data-g="more" hidden>';
  html+='<div class="wcard sea"><h3>Heading out on the water?</h3>'+(W.warnings||[]).filter(boatOnly).map(w=>'<p><b>'+esc(w.title)+(w.valid?': '+esc(w.valid):'')+'.</b></p>').join('')+'<p>Ships, the boat day, the sea state, the marine forecast and the tides now live on the Ocean tab.</p><div class="wlinks"><a href="#ocean" id="wxocean">Open Ocean</a></div></div>';
  html+=tankCard()+'<div id="wtropics"></div>'+stormCard();
  const CAMS=[['Hamilton Harbour, RHADC','https://www.webcamtaxi.com/en/bermuda/paget-parish/rhadc-hamilton-harbor-cam.html'],['St George&#39;s Harbour','https://www.skylinewebcams.com/webcam/bermuda/st-george-s-parish/st-george-s-parish/st-george-s-harbour.html'],['King&#39;s Square, St George&#39;s','https://www.skylinewebcams.com/webcam/bermuda/st-george-s-parish/st-george-s-parish/st-george-s-town-square-bermuda.html']];
  html+='<h2 class="w">Live cameras</h2><div class="wlinks">'+CAMS.map(c=>'<a href="'+c[1]+'" target="_blank" rel="noopener">'+c[0]+' ↗</a>').join('')+'</div>';
  if(W.radar&&W.radar.links)html+='<h2 class="w">More from the weather service</h2><div class="wlinks">'+W.radar.links.map(l=>'<a href="'+esc(l.url)+'" target="_blank" rel="noopener">'+esc(l.name)+' ↗</a>').join('')+'</div>';
  html+='</div>';
  html+='<p class="wsrc">Bermuda Weather Service forecast issued '+esc(W.issued)+(W.next_update?', next update '+esc(W.next_update):'')+'. Collected '+esc(W.asof)+'.</p>';
  el.innerHTML=html;
  (function(){const ch=document.getElementById('wxch'); if(!ch)return; const gs=[...el.querySelectorAll('.wxg')], bs=[...ch.querySelectorAll('button')];
    ch.addEventListener('click',e=>{const b=e.target.closest('button[data-wx]'); if(!b)return; const k=b.dataset.wx;
      gs.forEach(g=>{g.hidden=g.dataset.g!==k}); bs.forEach(x=>x.setAttribute('aria-pressed',String(x===b))); window.scrollTo(0,0); try{window.dispatchEvent(new Event('resize'))}catch(z){}})})();
  {const wo=document.getElementById('wxocean');if(wo)wo.addEventListener('click',e=>{e.preventDefault();go('ocean')});}
  tankWire();
  // Today tab: the weather in a few lines, and the boat verdict
  {const c=document.getElementById('td-wx'), nx=(()=>{const hmNow=bdaNow;const t=(W.tides||[]).find(d=>d.date===bdaDay);const e=t&&t.events.find(x=>x.time>hmNow);return e?e.kind+' tide '+t12h(e.time):''})();
    if(c&&W.now&&W.now.temp)c.innerHTML='<h3>Weather</h3><p class="tbig">'+esc((W.now.temp.split('/')[0]||'').replace('°C','°'))+' <span>'+esc(W.now.sky)+(feels!=null?', feels like '+Math.round(feels)+'°':'')+'</span></p>'+(W.headline?'<p><b>'+esc(W.headline)+'</b></p>':'')+(rainLine?'<p>'+esc(rainLine)+'</p>':'')+'<p class="tmuted">'+[nx,sun.sunset?'sunset '+t12h(sun.sunset):''].filter(Boolean).join(', ')+'</p>'+(acts.length?'<div class="tacts">'+acts.map(a=>'<span class="'+a[1].v+'">'+a[0]+': '+word[a[1].v]+'</span>').join('')+'</div>':'')+'<button type="button" data-go="weather">Full weather and radar</button>';
    const bc=document.getElementById('td-boat'); if(bc&&boats.length){bc.hidden=false;bc.innerHTML='<h3>On the water</h3>'+boats.map(boatLine).join('')+'<button type="button" data-go="ocean">Ships, marine forecast and tides</button>';}
    document.body.dataset.mood=mood; if(window.hubSuggest)window.hubSuggest(mood);}
  // ---- Ships around Bermuda, on the Ocean tab. GitHub Pages copy only (the artifact viewer blocks outside frames).
  // Two free live maps. MarineTraffic is a plain frame and has its own satellite layer button; VesselFinder's embed is a
  // script that writes its own frame, so it runs inside a small frame of ours. The map loads the first time the tab opens.
  (function(){
    const sb=document.getElementById('oships'), host=location.hostname; if(!sb)return;
    if(!(host.endsWith('github.io')||host==='localhost'||host==='127.0.0.1'||location.protocol==='file:')){
      sb.innerHTML='<div class="wcard sea"><h3>Ships around Bermuda</h3><p>The live ship map cannot load in this copy of De Rock. It works on the website: <a href="https://mkatzsch.github.io/bermuda-hub/#ocean" target="_blank" rel="noopener" style="color:#2af0d9">mkatzsch.github.io/bermuda-hub</a></p></div>';return}
    const keep=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}}, recall=k=>{try{return localStorage.getItem(k)}catch(e){return null}};
    let shipZoom=recall('hub-ship-zoom')==='7'?'7':'10', shipSrc=recall('hub-ship-src')==='vf'?'vf':'mt';
    sb.innerHTML='<div class="wmap"><h2 class="w" style="margin:0 0 10px">Ships around Bermuda</h2><div class="wrseg" role="group" aria-label="Ship map range" style="margin-bottom:10px"><button type="button" data-z="10">Around the island</button><button type="button" data-z="7">Ships on the way</button><button type="button" data-p="mt">MarineTraffic</button><button type="button" data-p="vf">VesselFinder</button></div><iframe class="wwf" id="wsf" title="Live map of ships around Bermuda"></iframe><p class="wsrc" id="osnote"></p></div>';
    function paint(force){
      sb.querySelectorAll('button[data-z]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.z===shipZoom?'true':'false'));
      sb.querySelectorAll('button[data-p]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.p===shipSrc?'true':'false'));
      const f=document.getElementById('wsf'), want=shipSrc+shipZoom;
      if(force||f.dataset.on!==want){
        f.dataset.on=want; f.removeAttribute('srcdoc'); f.removeAttribute('src');
        if(shipSrc==='mt')f.src='https://www.marinetraffic.com/en/ais/embed/zoom:'+(shipZoom==='7'?'8':'11')+'/centery:32.31/centerx:-64.76/maptype:1/shownames:true/mmsi:0/shipid:0/fleet:/fleet_id:/vtypes:/showmenu:/remember:false';
        else f.srcdoc='<body style="margin:0;background:#0b1820"><scr'+'ipt>var width="100%";var height="460";var latitude="32.31";var longitude="-64.76";var zoom="'+shipZoom+'";var names=true;</scr'+'ipt><scr'+'ipt src="https://www.vesselfinder.com/aismap.js"></scr'+'ipt></body>';
      }
      document.getElementById('osnote').textContent='Live ship positions from '+(shipSrc==='mt'?'MarineTraffic. Use the layers button on the map for the satellite picture.':'VesselFinder.')+' Tap a ship for its name, type and destination. Only boats that broadcast their position appear, so most small boats in the marinas will not.';
    }
    sb.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.z){shipZoom=b.dataset.z;keep('hub-ship-zoom',shipZoom)}else if(b.dataset.p){shipSrc=b.dataset.p;keep('hub-ship-src',shipSrc)}else return;paint(true)});
    const wait=setInterval(()=>{if(ocSec.hidden)return;clearInterval(wait);paint()},400);
  })();
  // ---- Live map panel, GitHub Pages copy only (the artifact viewer blocks outside pictures and frames, so that copy
  // keeps the links). One panel, two modes: Radar (Bermuda Weather Service pictures) and Windy (forecast map). Ships are on the Ocean tab.
  // BWS names each radar frame by its UTC time and drops old ones, so the page works out the recent names itself
  // and keeps the ones that load. Plus zooms in toward the parishes, minus zooms out to 500 km.
  const box=document.getElementById('wradar'), host=location.hostname;
  if(box&&(host.endsWith('github.io')||host==='localhost'||host==='127.0.0.1'||location.protocol==='file:')){
    const BASE='https://weather.bm/images/';
    const VIEWS=[
      {k:'parish',label:'Parishes',dir:'Radar/RadarParish/',suf:'_ParishRadar.png',step:6,ph:1,note:'Rainfall radar over the parishes'},
      {k:'sat',label:'Satellite',dir:'Satellite/LocalVisIRRadarSferic/',suf:'_SAT004.jpeg',step:5,ph:0,note:'Satellite cloud with radar and lightning'},
      {k:'r100',label:'100 km',dir:'Radar/CurrentRadarAnimation_100km_sri/',suf:'_100km_sri.png',step:6,ph:1,note:'Rainfall radar, 100 km'},
      {k:'r250',label:'250 km',dir:'Radar/CurrentRadarAnimation_250km_sri/',suf:'_250km_sri.png',step:6,ph:1,note:'Rainfall radar, 250 km'},
      {k:'r500',label:'500 km',dir:'Radar/CurrentRadarAnimation_500km_dBZ_0deg/',suf:'_500km_dBz_0deg.png',step:6,ph:0,note:'Radar reflectivity, 500 km'}];
    const LAYERS=[['wind','Wind'],['gust','Gusts'],['rain','Rain'],['waves','Waves']];
    const windySrc=o=>'https://embed.windy.com/embed.html?type=map&location=coordinates&metricRain=default&metricTemp=default&metricWind=kt&zoom=8&overlay='+o+'&product=ecmwf&level=surface&lat=32.31&lon=-64.76&message=true';
    const stampAt=d=>{const s=d.toISOString();return s.slice(0,10)+'-'+s.slice(11,13)+s.slice(14,16)};
    const probe=u=>new Promise(res=>{const im=new Image();im.onload=()=>res(im.naturalWidth>1?u:null);im.onerror=()=>res(null);im.src=u});
    const clock=u=>{const n=u.slice(u.lastIndexOf('/')+1);const d=new Date(n.slice(0,10)+'T'+n.slice(11,13)+':'+n.slice(13,15)+':00Z');
      return d.toLocaleTimeString('en-US',{timeZone:'Atlantic/Bermuda',hour:'numeric',minute:'2-digit'}).toLowerCase()};
    const keep=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}}, recall=k=>{try{return localStorage.getItem(k)}catch(e){return null}};
    const $=id=>document.getElementById(id);
    let vi=Math.max(0,VIEWS.findIndex(v=>v.k===recall('hub-radar-view')));
    let mode=recall('hub-map-mode')==='windy'?'windy':'radar';
    let layer=LAYERS.some(l=>l[0]===recall('hub-windy-layer'))?recall('hub-windy-layer'):'wind';
    let frames=[], i=0, playing=true, timer=null, started=false, token=0;
    async function find(v){
      const all=[];for(let k=0;k<75;k++){const d=new Date(Date.now()-k*60000);all.push({u:BASE+v.dir+stampAt(d)+v.suf,m:d.getUTCMinutes()});}
      let hits=(await Promise.all(all.filter(x=>x.m%v.step===v.ph).map(x=>probe(x.u)))).filter(Boolean);
      if(hits.length<2)hits=(await Promise.all(all.map(x=>probe(x.u)))).filter(Boolean);
      return Array.from(new Set(hits)).sort().slice(-10);
    }
    function show(){
      $('wrimg').src=frames[i];
      $('wrtime').textContent=clock(frames[i]);
      $('wrn').textContent=(i+1)+' of '+frames.length;
    }
    function tick(){
      clearTimeout(timer); if(!playing||mode!=='radar'||frames.length<2)return;
      i=(i+1)%frames.length; show();
      timer=setTimeout(tick,i===frames.length-1?1800:500);
    }
    function shell(){
      box.innerHTML='<div class="wmap"><div class="wmtog" role="group" aria-label="Map"><button type="button" data-m="radar">Radar</button><button type="button" data-m="windy">Windy</button></div>'+
        '<div id="wmradar"><div class="wradar"><img id="wrimg" alt=""><span class="wrview" id="wrview"></span><div class="wrzoom"><button type="button" id="wrin" aria-label="Zoom in" title="Zoom in">+</button><button type="button" id="wrout" aria-label="Zoom out" title="Zoom out">−</button></div></div>'+
        '<div class="wrbar" style="margin-top:10px"><button id="wrplay" type="button">Pause</button><span class="t" id="wrtime"></span><span class="n" id="wrn"></span></div></div>'+
        '<div id="wmwindy" hidden><div class="wrseg" role="group" aria-label="Windy layer" style="margin-bottom:10px">'+LAYERS.map(l=>'<button type="button" data-o="'+l[0]+'">'+l[1]+'</button>').join('')+'</div><iframe class="wwf" id="wwf" title="Windy forecast map for Bermuda"></iframe></div>'+
        '<p class="wsrc" id="wrnote"></p></div>';
      box.querySelector('.wmtog').addEventListener('click',e=>{const b=e.target.closest('button[data-m]');if(!b)return;mode=b.dataset.m;keep('hub-map-mode',mode);paint()});
      $('wrin').addEventListener('click',()=>{if(vi>0){vi--;keep('hub-radar-view',VIEWS[vi].k);load()}});
      $('wrout').addEventListener('click',()=>{if(vi<VIEWS.length-1){vi++;keep('hub-radar-view',VIEWS[vi].k);load()}});
      $('wrplay').addEventListener('click',e=>{playing=!playing;e.target.textContent=playing?'Pause':'Play';if(playing)tick();else clearTimeout(timer)});
      $('wmwindy').addEventListener('click',e=>{const b=e.target.closest('button[data-o]');if(!b)return;layer=b.dataset.o;keep('hub-windy-layer',layer);paint(true)});
    }
    function paint(force){
      if(!$('wrimg'))shell();
      box.querySelectorAll('.wmtog button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===mode?'true':'false'));
      $('wmradar').hidden=mode!=='radar'; $('wmwindy').hidden=mode!=='windy';
      if(mode==='windy'){
        clearTimeout(timer);
        box.querySelectorAll('#wmwindy button[data-o]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.o===layer?'true':'false'));
        const f=$('wwf'); if(force||!f.getAttribute('src'))f.src=windySrc(layer);
        $('wrnote').textContent='Forecast model map from Windy.com. Press play on the map to run the days ahead. For rain falling right now, switch to Radar.';
      }else load();
    }
    async function load(){
      const v=VIEWS[vi], mine=++token;
      $('wrview').textContent=v.label; $('wrin').disabled=vi===0; $('wrout').disabled=vi===VIEWS.length-1;
      $('wrnote').textContent='Loading '+v.label+'...';
      const got=await find(v);
      if(mine!==token||mode!=='radar')return;
      clearTimeout(timer);
      if(!got.length){$('wrnote').textContent='No '+v.label+' pictures from the Bermuda Weather Service in the last hour. Zoom in or out, or use the links at the bottom of the page.';return;}
      frames=got; i=frames.length-1; show();
      $('wrimg').alt=v.note+', Bermuda Weather Service';
      $('wrnote').textContent=v.note+' from the Bermuda Weather Service, last hour, newest picture held longest. Plus zooms in, minus zooms out.';
      if(playing)timer=setTimeout(tick,1800);
    }
    function tropics(){
      const tb=$('wtropics'), mth=+now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}).slice(5,7); if(!tb)return;
      if(mth<6||mth>11){tb.innerHTML='<h2 class="w">Tropics</h2><p class="wsyn">Hurricane season runs from 1 June to 30 November. Nothing to track right now.</p>';return;}
      tb.innerHTML='<h2 class="w">Tropics</h2><a class="wtrop" href="https://www.nhc.noaa.gov/gtwo.php?basin=atlc&amp;fdays=7" target="_blank" rel="noopener"><img alt="National Hurricane Center seven day tropical weather outlook for the Atlantic" loading="lazy" src="https://www.nhc.noaa.gov/xgtwo/two_atl_7d0.png?h='+Math.floor(Date.now()/3600000)+'"></a><p class="wsrc">Seven day outlook from the US National Hurricane Center, updated about every six hours in season. Tap the map for the full discussion.</p>';
    }
    const wait=setInterval(()=>{
      if(wxSec.hidden||started)return;
      started=true; clearInterval(wait); paint(); tropics();
      setInterval(()=>{if(!document.hidden&&!wxSec.hidden&&mode==='radar')load()},6*60000);
    },400);
  }
})();

// ---- Grocery list. In the Claude artifact it is the shared list (artifact db capability): it works for anyone
// invited who can write, and is read only otherwise. On the website there is nowhere shared to keep it, so each
// phone keeps its own private list in the browser. Either way, an item that matches one of this week's grocery
// specials shows the best price and the store under it.
(function(){
  const status=document.getElementById('lstatus'), items=document.getElementById('litems'), bestEl=document.getElementById('lbest');
  const BEST=(()=>{try{return JSON.parse(document.getElementById('best-buys').textContent.replace(/<\\\\\\//g,'</'))}catch(e){return {asof:'',items:[]}}})();
  document.getElementById('lbestnote').textContent=BEST.items.length?('From the deals page'+(BEST.asof?' ('+BEST.asof+')':'')+'. Tap + to add one to the list.'):'No best buys in this build yet.';
  let db=null, canWrite=false, rows=[], local=false;
  const LKEY='hub-mylist';
  const saveLocal=()=>{try{localStorage.setItem(LKEY,JSON.stringify(rows))}catch(e){}};
  // this week&#39;s specials, cut out of the deals page text the same way the search does
  const SP=(()=>{try{const tx=document.getElementById('page-deals').textContent, mark='id="data" type="application/json">', i=tx.indexOf(mark), j=tx.indexOf('<'+String.fromCharCode(92)+'/script',i);
    return (i>0&&j>i)?(JSON.parse(tx.slice(i+mark.length,j)).all||[]):[]}catch(e){return []}})();
  const SNAME={mp:'MarketPlace',ld:'Lindo'+String.fromCharCode(39)+'s',sm:'Supermart',prc:'Price Rite'};
  const onSpecial=name=>{const w=String(name).toLowerCase().split(' ').filter(x=>x.length>2); if(!w.length)return null; let best=null;
    SP.forEach(r=>{const t=String(r[2]).toLowerCase(); if(w.every(x=>t.indexOf(x)>-1||(x.slice(-1)==='s'&&t.indexOf(x.slice(0,-1))>-1))&&(!best||r[5]<best[5]))best=r}); return best};
  const esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  function renderBest(){
    bestEl.innerHTML=BEST.items.map((b,i)=>'<div class="bcard"><div class="b"><div class="t">'+esc(b.name)+'</div><div class="s">'+esc(b.store)+' $'+esc(b.price)+' '+esc(b.unit)+'</div><div class="w">'+esc(b.why)+'</div></div><button type="button" data-i="'+i+'" aria-label="Add to list"'+(canWrite?'':' disabled')+'>+</button></div>').join('');
  }
  function render(){
    if(!rows.length){items.innerHTML='<p class="lnote">Nothing on the list.</p>';return}
    const groups={};
    for(const r of rows){(groups[r.store||'Any store']=groups[r.store||'Any store']||[]).push(r)}
    items.innerHTML=Object.keys(groups).sort().map(g=>'<div class="lgroup"><h3>'+esc(g)+'</h3>'+groups[g].map(r=>'<div class="litem'+(r.done?' done':'')+'" data-id="'+esc(r.id)+'"><input type="checkbox"'+(r.done?' checked':'')+(canWrite?'':' disabled')+' aria-label="Done"><span class="n">'+esc(r.name)+'</span>'+(r.note?'<span class="p">'+esc(r.note)+'</span>':'')+(()=>{const sp=r.done?null:onSpecial(r.name);return sp?'<span class="p" style="color:#2af0d9">Possible special: '+esc(String(sp[2]).slice(0,44))+', $'+Number(sp[5]).toFixed(2)+' at '+esc(SNAME[sp[0]]||sp[0])+'</span>':''})()+(canWrite?'<button class="x" type="button" aria-label="Remove">&times;</button>':'')+'</div>').join('')+'</div>').join('');
  }
  renderBest(); render();
  async function start(){
    if(!window.claude||typeof claude.use!=='function'){
      local=true; canWrite=true; try{rows=JSON.parse(localStorage.getItem(LKEY)||'[]')||[]}catch(e){rows=[]}
      status.textContent='Your own list, kept on this phone only. Nobody else sees it.'; renderBest(); render(); return}
    db=await claude.use('db');
    if(!db){status.textContent='Sign in to the De Rock link to see the shared list.';return}
    const user=await claude.use('user');
    const cw=user?await user.can('data.write'):null;
    canWrite=cw!==false;  // null: not told, keep the inputs and let a refused write decide
    if(!canWrite)status.textContent='You can see the list but not change it (ask Matt to share De Rock with you as an Editor).';
    renderBest(); render();
    let timer=setTimeout(()=>{status.textContent='The list cannot be reached yet; it may be out of date.'},10000);
    db.collection('list').orderBy('ts').limit(300).onSnapshot(snap=>{
      rows=snap.docs.map(d=>Object.assign({id:d.id},d.data()));
      if(!snap.metadata.fromCache){clearTimeout(timer);status.textContent=canWrite?'Shared with everyone who has De Rock. Tick things off as you shop.':status.textContent}
      render();
    },e=>{clearTimeout(timer);status.textContent='The shared list is unavailable right now.';});
  }
  async function add(name,store,note){
    if(!name)return;
    if(local){rows.push({id:'l'+Date.now()+Math.floor(Math.random()*1000),name:name.slice(0,80),store:store||'',note:note||'',done:false,ts:Date.now()});saveLocal();render();return}
    if(!db)return;
    try{await db.collection('list').add({name:name.slice(0,80),store:store||'',note:note||'',done:false,ts:Date.now()})}
    catch(e){if(e&&e.code==='invalid_argument'){canWrite=false;status.textContent='You can see the list but not change it (ask Matt to share De Rock with you as an Editor).';renderBest();render()}else status.textContent='Could not add that just now.'}
  }
  document.getElementById('ladd').addEventListener('submit',async e=>{e.preventDefault();const n=document.getElementById('lname');const v=n.value.trim();if(!v)return;n.value='';await add(v,document.getElementById('lstore').value,'')});
  bestEl.addEventListener('click',async e=>{const b=e.target.closest('button[data-i]');if(!b)return;const it=BEST.items[+b.dataset.i];b.disabled=true;await add(it.name,it.store,'$'+it.price+' '+it.unit);b.disabled=!canWrite});
  items.addEventListener('change',async e=>{const cb=e.target;if(cb.type!=='checkbox')return;const id=cb.closest('.litem').dataset.id;if(local){const r=rows.find(x=>x.id===id);if(r){r.done=cb.checked;saveLocal();render()}return}if(!db)return;try{await db.doc('list/'+id).update({done:cb.checked})}catch(x){}});
  items.addEventListener('click',async e=>{const x=e.target.closest('.x');if(!x)return;const id=x.closest('.litem').dataset.id;if(local){rows=rows.filter(r=>r.id!==id);saveLocal();render();return}if(!db)return;try{await db.doc('list/'+id).delete()}catch(y){}});
  document.getElementById('lclear').addEventListener('click',async()=>{if(local){rows=rows.filter(r=>!r.done);saveLocal();render();return}if(!db)return;for(const r of rows.filter(r=>r.done)){try{await db.doc('list/'+r.id).delete()}catch(e){}}});
  document.getElementById('lclearall').addEventListener('click',async e=>{if((!db&&!local)||!rows.length)return;const b=e.currentTarget;if(b.dataset.sure!=='1'){b.dataset.sure='1';b.textContent='Tap again to clear all';setTimeout(()=>{b.dataset.sure='';b.textContent='Clear all'},4000);return}b.dataset.sure='';b.textContent='Clear all';if(local){rows=[];saveLocal();render();return}for(const r of rows){try{await db.doc('list/'+r.id).delete()}catch(e){}}});
  start();
})();
// ---- Today tab, "Right now in Bermuda": a living picture. The sea is drawn at the present tide height, the sun
// (or moon) where it is on its path, and a ferry crosses while the Blue Route is running. Redrawn each minute.
// Depends on: weather-data (tides and days with sunrise and sunset), ferry-data (routes, holidays) and ae-data
// (the research ship's schedule), plus window.hubGo and window.hubCount. Any part with no data is left out.
(function(){
  const el=document.getElementById('tlive'); if(!el)return;
  const read=id=>{try{return JSON.parse(document.getElementById(id).textContent)||{}}catch(e){return {}}};
  const W=read('weather-data'), F=read('ferry-data'), A=read('ae-data');
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const hm=t=>+t.slice(0,2)*60+ +t.slice(3,5);
  const t12=m=>{m=((m%1440)+1440)%1440;const h=Math.floor(m/60),mm=m%60;return ((h%12)||12)+(mm?':'+String(mm).padStart(2,'0'):'')+(h<12?' am':' pm')};
  const dur=m=>m<60?m+' min':Math.floor(m/60)+' h'+(m%60?' '+(m%60)+' min':'');
  const wave=(y,a)=>{let d='M-60 '+y+' q15 '+(-a)+' 30 0';for(let i=0;i<17;i++)d+=' t30 0';return d+' V460 H-60 Z'};
  let built=false;
  function draw(){
    const now=new Date(), day=now.toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), n=hm(now.toLocaleTimeString('en-GB',{timeZone:'Atlantic/Bermuda',hour:'2-digit',minute:'2-digit'}));
    const off=d=>Math.round((Date.parse(d+'T12:00:00Z')-Date.parse(day+'T12:00:00Z'))/86400000)*1440;
    // Tide: the turn before now and the turn after, with the height between them on a smooth curve.
    const ev=[];(W.tides||[]).forEach(d=>(d.events||[]).forEach(e=>{if(e.time&&e.m!=null)ev.push({m:off(d.date)+hm(e.time),h:+e.m,k:e.kind})}));ev.sort((a,b)=>a.m-b.m);
    const prev=ev.filter(e=>e.m<=n).pop(), next=ev.find(e=>e.m>n);
    if(!prev||!next||next.m-prev.m>600){el.hidden=true;return}
    const fr=(n-prev.m)/(next.m-prev.m), lvl=prev.h+(next.h-prev.h)*(1-Math.cos(Math.PI*fr))/2, hi=Math.max(prev.h,next.h), lo=Math.min(prev.h,next.h), p=hi>lo?(lvl-lo)/(hi-lo):.5;
    const rising=next.k==='High', left=next.m-n, since=n-prev.m;
    const head=since<=20?prev.k+' tide now':left<=20?(rising?'High':'Low')+' tide now':rising?'The tide is coming in':'The tide is going out';
    const sub=(since<=20?(rising?'High':'Low')+' water at '+t12(next.m):(rising?'High':'Low')+' water at '+t12(next.m)+', in '+dur(left))+'.';
    // Sun: where it is between sunrise and sunset. After dark, a moon.
    const sd=(W.days||[]).find(d=>d.date===day)||{}, sd2=(W.days||[]).find(d=>off(d.date)===1440)||{};
    const up=sd.sunrise?hm(sd.sunrise):null, dn=sd.sunset?hm(sd.sunset):null, isDay=up!=null&&dn!=null&&n>=up&&n<=dn;
    const sf=isDay?(n-up)/(dn-up):.3, ang=Math.PI*(1-sf), sx=183+165*Math.cos(ang), sy=276-130*Math.sin(ang);
    const sky=((W.now&&W.now.sky)||'').toLowerCase(), fresh=W.asof&&String(W.asof).slice(0,10)===day;
    const mood=up==null?'':!isDay?'night':(n-up<40||dn-n<40)?'dusk':(fresh&&/rain|shower|overcast|thunder/.test(sky))?'grey':'';
    const sunB=up==null?null:isDay?[dur(dn-n),'of daylight left']:n<up?[t12(up),'sunrise']:[sd2.sunrise?t12(hm(sd2.sunrise)):'Sun is down','sunrise tomorrow'];
    if(sunB&&!isDay&&n>dn&&!sd2.sunrise)sunB[1]='for today';
    // Ferry: the next Blue Route boat from Hamilton today, and whether boats are running now.
    const wd=new Date(day+'T12:00:00Z').getUTCDay(), kind=(wd===0||wd===6||(F.holidays||[]).includes(day))?'weekend':'weekday';
    const blue=(F.routes||[]).find(r=>/blue/i.test(r.name||'')), tab=blue?(blue.tables||[]).find(t=>t.days===kind):null;
    const deps=tab?tab.rows.map(x=>x[0]).filter(Boolean).map(hm).sort((a,b)=>a-b):[], nf=deps.find(m=>m>=n);
    const lastIn=tab?Math.max.apply(null,tab.rows.map(x=>x[x.length-1]).filter(Boolean).map(hm).concat([0])):0, running=deps.length&&n>=deps[0]&&n<=lastIn;
    const ferB=!blue||F.stale?null:nf!=null?[t12(nf),'next ferry to Dockyard']:deps.length?['No more today','ferries to Dockyard']:['None today','ferries to Dockyard'];
    // Research ship: what the BIOS schedule says for today. A plan, so the word is "scheduled".
    const cur=(A.spans||[]).find(x=>x.a<=day&&day<=x.b), shipB=!cur||(A.upto&&day>A.upto)?null:cur.k==='away'?['At sea','research ship, scheduled']:cur.k==='yard'?null:['In port','research ship, scheduled'];
    const night=mood==='night';
    // Voice: the most pressing thing leads. The last ferry, then the sun, otherwise the tide.
    let H=head, S=sub; const tideS=(rising?'High':'Low')+' water at '+t12(next.m)+'.';
    if(ferB&&nf!=null&&nf===deps[deps.length-1]&&nf-n<=30){H=nf-n<=1?'Last ferry leaving now':'Last ferry in '+dur(nf-n);S='Leaves Hamilton for Dockyard at '+t12(nf)+'.'}
    else if(isDay&&dn-n<=30){H=dn-n<=1?'Sunset now':'Sunset in '+dur(dn-n);S=tideS}
    else if(up!=null&&n<up&&up-n<=30){H='Sunrise in '+dur(up-n);S=tideS}
    if(!built){
      let stars='';for(let i=0;i<26;i++)stars+='<circle cx="'+((i*97)%366)+'" cy="'+(8+(i*53)%150)+'" r="'+(i%3?1:1.6)+'" fill="#fff" opacity="'+(.35+(i%4)*.15)+'"/>';
      el.innerHTML='<div class="lvscene" id="lvscene"><svg viewBox="0 0 366 340" preserveAspectRatio="xMidYMax slice" role="img" id="lvsvg">'
        +'<g id="lvstars">'+stars+'</g><path id="lvarc" d="M18 276 A165 130 0 0 1 348 276" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="2 8" stroke-linecap="round"/>'
        +'<g id="lvsun"><circle class="lvhalo" r="22" fill="#fff27a" opacity=".35"/><circle id="lvdisc" r="15" fill="#ffd84a"/></g>'
        +'<g class="lvsea" id="lvsea"><g class="lvferry" id="lvferry"><g><path d="M0 236 h64 l-8 14 h-48 z" fill="#170f3a"/><rect x="14" y="224" width="34" height="12" rx="2" fill="#fff"/><rect x="26" y="216" width="12" height="8" rx="1" fill="#ff4fa3"/></g></g>'
        +'<path class="lvw2" d="'+wave(244,7)+'" fill="#39cfc4"/></g>'
        +'<path d="M262 340 V270 q22 -40 54 -42 h50 v112 z" fill="#2b1d5e"/><path d="M308 229 V192 h40 v37 z" fill="#f7a8c4"/><path d="M302 192 l26 -20 l26 20 z" fill="#fff"/><rect x="321" y="202" width="14" height="16" rx="2" fill="#170f3a" id="lvwin"/>'
        +'<g class="lvsea" id="lvsea2"><path class="lvw1" d="'+wave(256,6)+'" fill="#12a9b5"/></g>'
        +'<rect x="40" y="226" width="7" height="114" fill="#170f3a"/><path d="M47 256 h14 M47 316 h14" stroke="#170f3a" stroke-width="2"/>'
        +'<rect x="62" y="246" width="100" height="20" rx="10" fill="#170f3a"/><text x="71" y="260" font-size="12" font-weight="700" fill="#fff" id="lvhi"></text><rect x="62" y="306" width="100" height="20" rx="10" fill="#170f3a"/><text x="71" y="320" font-size="12" font-weight="700" fill="#fff" id="lvlo"></text>'
        +'</svg><div class="lvhead"><b id="lvh"></b><span id="lvs"></span></div></div><div class="lvrow" id="lvrow"></div>';
      el.addEventListener('click',e=>{const b=e.target.closest('button[data-lv]');if(!b)return;try{if(window.hubCount)window.hubCount('live',b.dataset.lv)}catch(z){}if(window.hubGo)window.hubGo(b.dataset.to)});
      built=true;
    }
    const $=id=>document.getElementById(id);
    $('lvscene').className='lvscene'+(mood?' '+mood:'');
    $('lvsvg').setAttribute('aria-label','The sea at its present tide height. '+H+'. '+S);
    $('lvh').textContent=H; $('lvs').textContent=S;
    const dy=((1-p)*60).toFixed(1); $('lvsea').style.transform='translateY('+dy+'px)'; $('lvsea2').style.transform='translateY('+dy+'px)';
    $('lvstars').style.display=night?'':'none'; $('lvarc').style.display=isDay?'':'none'; $('lvsun').style.display=up==null?'none':'';
    $('lvsun').setAttribute('transform',isDay?'translate('+sx.toFixed(1)+' '+sy.toFixed(1)+')':'translate(64 186)');
    $('lvdisc').setAttribute('fill',isDay?'#ffd84a':'#f4f0ff'); $('lvsun').firstChild.setAttribute('fill',isDay?'#fff27a':'#cdbbea');
    $('lvwin').setAttribute('fill',night?'#ffd84a':'#170f3a'); $('lvferry').style.display=running?'':'none';
    const hiE=prev.k==='High'?prev:next, loE=prev.k==='Low'?prev:next;
    $('lvhi').textContent='High '+t12(hiE.m); $('lvlo').textContent='Low '+t12(loE.m);
    const btn=(k,to,b)=>b?'<button type="button" data-lv="'+k+'" data-to="'+to+'"><b>'+esc(b[0])+'</b><span>'+esc(b[1])+'</span></button>':'';
    const rows=btn('sun','weather',sunB)+btn('ferry','transit',ferB)+btn('ship','ocean',shipB);
    $('lvrow').innerHTML=rows; $('lvrow').style.display=rows?'':'none'; $('lvrow').style.gridTemplateColumns='repeat('+((sunB?1:0)+(ferB?1:0)+(shipB?1:0)||1)+',minmax(0,1fr))';
    el.hidden=false;
  }
  try{draw()}catch(e){el.hidden=true}
  setInterval(()=>{if(!document.hidden)try{draw()}catch(e){}},60000);
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)try{draw()}catch(e){}});
})();

// ---- Today tab as a home screen: search, a short brief whose phrases are links, nine tiles, and "What is near
// me". It runs last, so it can read what the cards above have already drawn. Depends on: the Today cards
// (td-wx, td-on), notices-data, island-data and explore-data, and window.hubGo and window.hubOpenPlace.
// Three cards stay in view (see KEEP below) and the rest are folded into "More for today".
(function(){
  const home=document.getElementById('thome'), grid=document.querySelector('#today .tgrid'); if(!home||!grid)return;
  const esc=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const read=id=>{try{return JSON.parse(document.getElementById(id).textContent)||{}}catch(e){return {}}};
  const today=new Date().toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'});
  const N=read('notices-data'), I=read('island-data'), X=read('explore-data');
  const bits=[], say=(t,to)=>bits.push('<button type="button" data-to="'+to+'">'+esc(t)+'</button>');
  const big=document.querySelector('#td-wx .tbig'); if(big)say(big.textContent.replace(/ +/g,' ').trim(),'go:weather');
  const R=(N.roads||[]).filter(r=>(new Date(today+'T12:00:00Z')-new Date(r.date+'T12:00:00Z'))/86400000<=3);
  if(R.length)say(R.length+(R.length===1?' road notice':' road notices')+' this week','card:td-roads');
  if(N.power&&N.power.total)say(N.power.total+' without power','card:td-power');
  const on=document.querySelectorAll('#td-on ul.tlist')[0], nOn=on?on.children.length:0;
  if(nOn)say((nOn>=5?'5 or more things':nOn+(nOn===1?' thing':' things'))+' on today','go:planner');
  const hol=(I.holidays||[]).find(h=>h.date>=today), hd=hol?Math.round((new Date(hol.date+'T12:00:00Z')-new Date(today+'T12:00:00Z'))/86400000):99;
  if(hol&&hd<=7)say(hol.name+(hd===0?' is today':hd===1?' is tomorrow':' in '+hd+' days'),'card:td-hol');
  // Drawn line icons for the tiles, by tile key. A tile with no icon here falls back to its emoji.
  const TI={planner:'<path d="M4 8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-2a2 2 0 0 0 0-4z"/><path d="M14 7v10" stroke-dasharray="2 2.4"/>',
    deals:'<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.4"/>',
    weather:'<circle cx="8" cy="8" r="3"/><path d="M8 2v1M2 8h1M3.8 3.8l.7.7M12.2 3.8l-.7.7"/><path d="M9.5 20h7.5a4 4 0 0 0 0-8 5 5 0 0 0-9.5 1.6A3.3 3.3 0 0 0 9.5 20z"/>',
    ocean:'<path d="M2 8c2-2 4-2 6 0s4 2 6 0 4-2 6 0M2 13c2-2 4-2 6 0s4 2 6 0 4-2 6 0M2 18c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/>',
    sports:'<circle cx="12" cy="12" r="9"/><path d="M12 3c-3.5 3-3.5 15 0 18M12 3c3.5 3 3.5 15 0 18M3 12h18"/>',
    transit:'<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M8 17v3M16 17v3M8.5 14h.01M15.5 14h.01"/>',
    explore:'<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    guide:'<path d="M5 19C5 10 10 5 20 5c0 10-5 15-14 15"/><path d="M5 19c3-5 6-8 10-10"/>',
    'card:td-help':'<path d="M20 14A8 8 0 1 1 10 4a6.5 6.5 0 0 0 10 10z"/>'};
  const tiles=[['planner','&#127903;','What&#39;s on'],['deals','&#127991;','Deals'],['weather','&#9925;','Weather'],['ocean','&#127754;','Ocean'],['sports','&#127939;','Sports'],['transit','&#128652;','Bus and ferry'],['explore','&#128205;','Explore'],['guide','&#129422;','Field guide'],['card:td-help','&#128138;','Open late']];
  // On this day: a dated event that falls today, or failing that the nearest one within a week either side
  (function(){const O=read('otd-data'), c=document.getElementById('td-otd'), ev=O.events||[]; if(!c||!ev.length)return;
    const yr=+today.slice(0,4), T=new Date(today+'T12:00:00Z'), gap=e=>Math.round((new Date(yr+'-'+e.d+'T12:00:00Z')-T)/86400000);
    // "r" is the rating, 1 to 5, 5 the best (3 when an entry has none). The best of the day leads and the rest fold away.
    // Equal ratings: the one that opens a card goes first, then the more recent.
    const rate=e=>+e.r||3, key=e=>e.d+' '+e.y, cnt=(g,id)=>{try{if(window.hubCount)window.hubCount(g,id)}catch(z){}};
    const hit=ev.filter(e=>gap(e)===0).sort((a,b)=>rate(b)-rate(a)||(b.id?1:0)-(a.id?1:0)||b.y-a.y), near=ev.filter(e=>Math.abs(gap(e))<=7&&gap(e)!==0).sort((a,b)=>rate(b)-rate(a)||Math.abs(gap(a))-Math.abs(gap(b)));
    const show=hit.length?hit:near.slice(0,1); if(!show.length)return;
    const when=e=>new Date(yr+'-'+e.d+'T12:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'long',timeZone:'UTC'})+' '+e.y;
    const liveP=location.hostname.endsWith('github.io')||location.hostname==='localhost'||location.hostname==='127.0.0.1'||location.protocol==='file:';
    const pic=e=>{const s=e.id&&liveP?(X.sites||[]).find(z=>z.id===e.id):null, o=s&&s.own&&!s.webfirst?s.own[0]:null, ph=s&&s.photo; return o?'<figure class="tph"><img loading="lazy" alt="" src="'+esc(o.u)+'"><figcaption>Photo: De Rock</figcaption></figure>':ph&&ph.u?'<figure class="tph"><img loading="lazy" alt="" src="'+esc(ph.u)+'"><figcaption>Photo: '+esc(ph.by||'')+', '+esc(ph.lic||'')+', Wikimedia Commons</figcaption></figure>':''};
    const one=e=>(e.h?'<p class="toh">'+esc(e.h)+'</p>':'')+'<p><b>'+esc(when(e))+'</b>, '+(yr-e.y)+(yr-e.y===1?' year ago':' years ago')+'</p><p>'+esc(e.t)+'</p>'+(e.id?'<button type="button" class="tsb" data-otd="'+esc(e.id)+'" data-k="'+esc(key(e))+'">Read the story</button>':'');
    c.hidden=false; c.innerHTML='<h3>'+(hit.length?'On this day':'This week in Bermuda history')+'</h3>'+pic(show[0])+one(show[0])+(show.length>1?'<button type="button" class="tsb alt" id="totm" aria-expanded="false">More from this day ('+(show.length-1)+')</button><div id="totmore" hidden>'+show.slice(1).map(one).join('')+'</div>':'')+'<button type="button" id="totl">See the whole timeline</button>';
    {let seenLead=false; const sawLead=()=>{if(!seenLead){seenLead=true;cnt('otd-lead',key(show[0]))}}; if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>{if(es.some(x=>x.isIntersecting&&x.intersectionRatio>=.5)){sawLead();io.disconnect()}},{threshold:.5});io.observe(c)}else window.addEventListener('load',sawLead);}
    const story=id=>{window.hubGo('explore'); if(window.hubOpenPlace)window.hubOpenPlace(id)};
    // the timeline: every dated event, oldest first, with a button per century
    const dlg=document.getElementById('tldlg'), body=document.getElementById('tlbody'), all=ev.slice().sort((a,b)=>a.y-b.y||(a.d<b.d?-1:a.d>b.d?1:0)), cent=e=>Math.floor(e.y/100)*100;
    const dm=e=>new Date('2000-'+e.d+'T12:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'long',timeZone:'UTC'});
    function tl(cn){const cs=all.map(cent).filter((v,i,a)=>a.indexOf(v)===i), list=cn==null?all:all.filter(e=>cent(e)===cn);
      body.innerHTML='<h2>Bermuda timeline</h2><p class="tmuted">'+all.length+' dated events, oldest first. Pick a century.</p><div class="tlc"><button type="button" data-c="" aria-pressed="'+(cn==null)+'">All</button>'+cs.map(x=>'<button type="button" data-c="'+x+'" aria-pressed="'+(cn===x)+'">'+x+'s</button>').join('')+'</div><ol class="tll">'+list.map(e=>'<li><b>'+e.y+'</b><span>'+esc(dm(e))+'</span><p>'+esc(e.t)+'</p>'+(e.id?'<button type="button" data-otd="'+esc(e.id)+'">Read the story</button>':'')+'</li>').join('')+'</ol>'; dlg.scrollTop=0}
    if(dlg&&body){document.getElementById('tlx').addEventListener('click',()=>dlg.close());
      body.addEventListener('click',x=>{const b=x.target.closest('button'); if(!b)return; if(b.dataset.otd){dlg.close(); story(b.dataset.otd); return} if(b.dataset.c!=null)tl(b.dataset.c===''?null:+b.dataset.c)})}
    c.addEventListener('click',x=>{const b=x.target.closest('button'); if(!b)return; if(b.dataset.otd){cnt('otd-story',b.dataset.k||b.dataset.otd); story(b.dataset.otd); return}
      if(b.id==='totm'){const m=document.getElementById('totmore'); if(m){m.hidden=!m.hidden; b.setAttribute('aria-expanded',String(!m.hidden)); if(!m.hidden)cnt('otd-more',show[0].d)} return}
      if(b.id==='totl'&&dlg&&body){cnt('otd-timeline','open'); tl(null); try{dlg.showModal()}catch(z){dlg.setAttribute('open','')}}});
  })();
  // Daily quiz: one question a day from quiz.json, taken in order, with an easier list for children. The mode, the
  // answers and the runs of days are kept on this phone (key hub-quiz2): {m: 'a' or 'k', a: {d, p, n}, k: {d, p, n}}.
  (function(){const D=read('quiz-data'), QA=D.questions||[], QK=D.kids||[], c=document.getElementById('td-quiz'); if(!c||!QA.length)return;
    const noon=d=>new Date(d+'T12:00:00Z'), n=Math.floor((noon(today)-noon('2026-01-01'))/86400000), at=Q=>Q[((n%Q.length)+Q.length)%Q.length];
    const yest=new Date(noon(today)-86400000).toISOString().slice(0,10);
    const get=()=>{try{return JSON.parse(localStorage.getItem('hub-quiz2')||'{}')||{}}catch(e){return {}}}, put=s=>{try{localStorage.setItem('hub-quiz2',JSON.stringify(s))}catch(e){}};
    const mode=s=>(s.m==='k'&&QK.length)?'k':'a';
    function paint(){const s=get(), m=mode(s), q=at(m==='k'?QK:QA), st=s[m]||{}, done=st.d===today, pick=done?st.p:-1;
      c.hidden=false; c.innerHTML='<h3>Daily quiz'+(m==='k'?' for kids':'')+'</h3><p><b>'+esc(q.q)+'</b></p><div class="tqz">'+q.a.map((o,i)=>'<button type="button" class="tqo'+(done?(i===q.c?' ok':(i===pick?' no':'')):'')+'" data-qa="'+i+'"'+(done?' disabled':'')+'>'+esc(o)+'</button>').join('')+'</div>'
        +(done?'<p>'+(pick===q.c?'Right. ':'Not this time. ')+esc(q.why||'')+'</p>'+(q.id?'<button type="button" class="tsb" data-otd="'+esc(q.id)+'">Read the story</button>':'')+'<p class="tmuted">'+(st.n>1?st.n+' days in a row. ':'')+'A new question tomorrow.</p>':'<p class="tmuted">One question a day. Your answers stay on this phone.</p>')
        +(QK.length?'<button type="button" class="tqm" data-qm="'+(m==='k'?'a':'k')+'">'+(m==='k'?'Switch to the grown up question':'Switch to the kids question')+'</button>':'')}
    c.addEventListener('click',e=>{const b=e.target.closest('button'); if(!b)return;
      if(b.dataset.otd){window.hubGo('explore'); if(window.hubOpenPlace)window.hubOpenPlace(b.dataset.otd); return}
      const s=get(), m=mode(s);
      if(b.dataset.qm){s.m=b.dataset.qm; put(s); paint(); return}
      if(b.dataset.qa!=null&&window.hubBuzz)window.hubBuzz(12);
      if(b.dataset.qa==null)return; const st=s[m]||{}; if(st.d===today)return;
      const q=at(m==='k'?QK:QA); st.n=(st.d===yest?(st.n||0):0)+1; st.d=today; st.p=+b.dataset.qa; st.r=(st.r||0)+(st.p===q.c?1:0); s[m]=st; put(s); paint()});
    paint();
  })();
  // Street game: five streets a day in one parish. A street is named, you tap where it is on a map with no
  // names, and the nearer the tap the more points (100 a street). The parish changes every day, west to east.
  // After a round there is also a coast round: five named bays, points, islands and rocks in the same view.
  // Depends on: streets-data (the parish order), streets/<parish>.json beside the page (written by the build from
  // events/data/streets.json), the td-street card, the stdlg pop up and window.hubShare. Scores, the run of days
  // and the streets missed are kept on this phone (key hub-street). The card stays hidden when the parish file
  // cannot be loaded, and until streets.json is marked checked (or with ?streets=1 on the address).
  (function(){const S=read('streets-data'), c=document.getElementById('td-street'), dlg=document.getElementById('stdlg'); if(!c||!dlg||!S.order||!S.order.length)return;
    if(!S.checked&&!/[?&]streets=1/.test(location.search))return;
    const noon=d=>new Date(d+'T12:00:00Z'), n=Math.floor((noon(today)-noon('2026-01-01'))/86400000), at=i=>S.order[((i%S.order.length)+S.order.length)%S.order.length];
    const key=at(n), pname=(S.names||{})[key]||key, tomorrow=(S.names||{})[at(n+1)]||'';
    const yest=new Date(noon(today)-86400000).toISOString().slice(0,10);
    const get=()=>{try{return JSON.parse(localStorage.getItem('hub-street')||'{}')||{}}catch(e){return {}}}, put=s=>{try{localStorage.setItem('hub-street',JSON.stringify(s))}catch(e){}};
    const sq=p=>p>=90?'🟩':p>=60?'🟨':p>=25?'🟧':'🟥';
    let P=null, G=null;
    // the same five streets for everyone: a shuffle that depends only on the date
    function rng(seed){let a=seed>>>0; return function(){a=(a+0x6D2B79F5)>>>0; let t=a; t=Math.imul(t^(t>>>15),t|1); t^=t+Math.imul(t^(t>>>7),t|61); return ((t^(t>>>14))>>>0)/4294967296}}
    function mix(list,r){const a=list.slice(); for(let i=a.length-1;i>0;i--){const j=Math.floor(r()*(i+1)), x=a[i]; a[i]=a[j]; a[j]=x} return a}
    function pick(practice,coast){if(coast)return mix(P.coast||[],Math.random).slice(0,5).map(x=>({n:x.n,k:x.k,t:1,pt:1,p:[[x.x,x.y,x.x,x.y]]}));
      const ok=P.roads.filter(x=>x.q), r=practice?Math.random:rng(+today.replace(/[^0-9]/g,'')), out=[];
      const tier=t=>mix(ok.filter(x=>x.t===t),r), T=[tier(1),tier(2),tier(3)];
      if(practice){const st=get(), miss=(st.miss||{})[key]||{}; mix(ok.filter(x=>miss[x.n]),r).slice(0,3).forEach(x=>out.push(x))}
      [[0,2],[1,2],[2,1]].forEach(w=>{let k=0; T[w[0]].forEach(x=>{if(k<w[1]&&out.length<5&&out.indexOf(x)<0){out.push(x);k++}})});
      mix(ok,r).forEach(x=>{if(out.length<5&&out.indexOf(x)<0)out.push(x)});
      return out.slice(0,5).sort((a,b)=>a.t-b.t)}
    function card(){const st=get(), done=st.d===today&&st.k===key&&(st.sc||[]).length;
      c.hidden=false;
      c.innerHTML='<h3>Street game</h3>'+(done
        ?'<p><b>'+esc(pname)+': '+st.sc.reduce((a,b)=>a+b,0)+' out of '+(st.sc.length*100)+'</b> '+st.sc.map(sq).join('')+'</p><p class="tmuted">'+(st.n>1?st.n+' days in a row. ':'')+(tomorrow?'Tomorrow: '+esc(tomorrow)+'.':'')+'</p><button type="button" data-st="practice">Practice five more</button><button type="button" data-st="share">Share</button>'
        :'<p><b>Today: '+esc(pname)+'.</b> Five streets. Tap where each one is on the map.</p><button type="button" data-st="play">Play</button><p class="tmuted">A new parish every day. Your scores stay on this phone.</p>')}
    function shareIt(btn){const st=get(); if(!window.hubShare||!st.sc)return; window.hubShare(btn,'De Rock street game','De Rock street game, '+pname+': '+st.sc.reduce((a,b)=>a+b,0)+' out of '+(st.sc.length*100)+' '+st.sc.map(sq).join('')+' Can you beat it?','https://mkatzsch.github.io/bermuda-hub/')}
    c.addEventListener('click',e=>{const b=e.target.closest('button[data-st]'); if(!b||!P)return; if(b.dataset.st==='share'){shareIt(b);return} start(b.dataset.st==='practice')});
    // the map: positions are whole metres east and north, drawn north up and fitted to the parish
    const cv=dlg.querySelector('canvas'), ctx=cv.getContext('2d'), head=dlg.querySelector('.sthead'), ask=dlg.querySelector('.stask'), foot=dlg.querySelector('.stfoot');
    let V={s:1,ox:0,oy:0,w:0,h:0};
    function fit(){const box=cv.parentNode.getBoundingClientRect(), dpr=Math.min(window.devicePixelRatio||1,3), w=Math.max(200,Math.floor(box.width)), h=Math.max(200,Math.floor(box.height));
      cv.width=w*dpr; cv.height=h*dpr; cv.style.width=w+'px'; cv.style.height=h+'px'; ctx.setTransform(dpr,0,0,dpr,0,0);
      const b=P.bb, s=Math.min(w/(b[2]-b[0]),h/(b[3]-b[1]));
      V={s:s,ox:(w-(b[2]-b[0])*s)/2-b[0]*s,oy:(h+(b[3]-b[1])*s)/2+b[1]*s,w:w,h:h}}
    const px=(x,y)=>[V.ox+x*V.s,V.oy-y*V.s];
    function trace(l,close){for(let i=0;i<l.length;i+=2){const q=px(l[i],l[i+1]); if(i)ctx.lineTo(q[0],q[1]); else ctx.moveTo(q[0],q[1])} if(close)ctx.closePath()}
    function draw(){if(!P)return; ctx.clearRect(0,0,V.w,V.h); ctx.fillStyle='#150d38'; ctx.fillRect(0,0,V.w,V.h);
      ctx.beginPath(); P.land.forEach(l=>trace(l,true)); ctx.fillStyle='#2a1a5e'; ctx.fill();
      ctx.save(); ctx.beginPath(); P.edge.forEach(l=>trace(l,true)); ctx.clip(); ctx.beginPath(); P.land.forEach(l=>trace(l,true)); ctx.fillStyle='#43308f'; ctx.fill(); ctx.restore();
      ctx.lineCap='round'; ctx.lineJoin='round';
      ctx.beginPath(); (P.other||[]).forEach(l=>trace(l)); ctx.strokeStyle='#8f7dd0'; ctx.lineWidth=1.3; ctx.stroke();
      [[3,'#e3dafa',2],[2,'#f1ebff',2.4],[1,'#ffffff',3.2]].forEach(k=>{ctx.beginPath(); P.roads.forEach(r=>{if(r.t===k[0])r.p.forEach(l=>trace(l))}); ctx.strokeStyle=k[1]; ctx.lineWidth=k[2]; ctx.stroke()});
      if(G&&G.show&&G.show.pt){const q=px(G.show.p[0][0],G.show.p[0][1]); ctx.beginPath(); ctx.arc(q[0],q[1],15,0,6.2832); ctx.fillStyle='rgba(42,240,217,.3)'; ctx.fill(); ctx.strokeStyle='#2af0d9'; ctx.lineWidth=3.5; ctx.stroke()}
      else if(G&&G.show){const r=G.show; ctx.beginPath(); r.p.forEach(l=>trace(l)); ctx.strokeStyle='rgba(42,240,217,.35)'; ctx.lineWidth=11; ctx.stroke(); ctx.strokeStyle='#2af0d9'; ctx.lineWidth=4.5; ctx.stroke()}
      if(G&&G.tap){const t=px(G.tap[0],G.tap[1]); if(G.near){const q=px(G.near[0],G.near[1]); ctx.beginPath(); ctx.setLineDash([5,5]); ctx.moveTo(t[0],t[1]); ctx.lineTo(q[0],q[1]); ctx.strokeStyle='#ff8fc0'; ctx.lineWidth=2; ctx.stroke(); ctx.setLineDash([])}
        ctx.beginPath(); ctx.arc(t[0],t[1],9,0,6.2832); ctx.fillStyle='rgba(255,79,163,.3)'; ctx.fill(); ctx.strokeStyle='#ff4fa3'; ctx.lineWidth=2.5; ctx.stroke(); ctx.beginPath(); ctx.arc(t[0],t[1],2.5,0,6.2832); ctx.fillStyle='#ff4fa3'; ctx.fill()}}
    // how far a tap is from a street, in metres, and the nearest point on it
    function nearest(r,x,y){let best=1e12, at=null; r.p.forEach(l=>{for(let i=0;i+3<l.length;i+=2){const ax=l[i], ay=l[i+1], dx=l[i+2]-ax, dy=l[i+3]-ay, den=dx*dx+dy*dy, t=den?Math.max(0,Math.min(1,((x-ax)*dx+(y-ay)*dy)/den)):0, qx=ax+t*dx, qy=ay+t*dy, d=(x-qx)*(x-qx)+(y-qy)*(y-qy); if(d<best){best=d; at=[qx,qy]}}}); return {d:Math.sqrt(best),at:at}}
    const far=d=>d>=950?(d/1000).toFixed(1)+' km':(Math.round(d/10)*10)+' m';
    function paint(){if(!G)return; const i=G.i, r=G.list[i], last=i>=G.list.length;
      head.innerHTML='<b>'+esc(pname)+'</b> '+(G.coast?'coast names':G.practice?'practice':'street game')+(last?'':' · '+(i+1)+' of '+G.list.length)+' <span>'+G.sc.map(sq).join('')+'</span>';
      if(last){const tot=G.sc.reduce((a,b)=>a+b,0), st=get();
        ask.innerHTML='<b>'+tot+' out of '+(G.sc.length*100)+'</b>';
        foot.innerHTML='<p class="stsay">'+(G.coast?'Coast round.':G.practice?'Practice round.':(st.n>1?st.n+' days in a row. ':'')+(tomorrow?'Tomorrow: '+esc(tomorrow)+'.':''))+' Tap a name to see it again.</p><div class="stlist">'+G.list.map((x,j)=>'<button type="button" data-sj="'+j+'">'+sq(G.sc[j])+' '+esc(x.n)+' <i>'+G.sc[j]+'</i></button>').join('')+'</div><div class="strow"><button type="button" class="stgo" data-sa="again">Practice five more</button>'+((P.coast||[]).length>=5?'<button type="button" class="stgo alt" data-sa="coast">Coast names</button>':'')+(G.practice?'':'<button type="button" class="stgo alt" data-sa="share">Share</button>')+'</div><p class="stsrc">Map data from OpenStreetMap contributors.</p>';
        return}
      ask.innerHTML=(G.done?'':'Tap where this '+(r.pt&&r.k?esc(r.k)+' ':'')+'is: ')+'<b>'+esc(r.n)+'</b>';
      foot.innerHTML=G.done?'<p class="stsay"><b>'+(G.pts>=95?'Spot on.':G.pts>=60?'Close.':G.pts>=25?'Not far off.':'That one is lit up for you.')+'</b> '+(G.pts>=95?'':far(G.dist)+' away. ')+G.pts+' points.</p><div class="strow"><button type="button" class="stgo" data-sa="next">'+(i+1<G.list.length?'Next street':'See my score')+'</button></div>':'<p class="stsay">Tap the map once. The nearer you are, the more points.</p>'}
    function start(practice,coast){G={list:pick(practice,coast),i:0,sc:[],practice:practice||!!coast,coast:!!coast,done:false,show:null,tap:null,near:null}; if(!G.list.length)return;
      if(!dlg.open){if(dlg.showModal)dlg.showModal(); else dlg.setAttribute('open','')} paint(); fit(); draw()}
    function finish(){if(G.practice)return; const st=get(); if(st.d===today&&st.k===key)return; st.n=(st.d===yest?(st.n||0):0)+1; st.d=today; st.k=key; st.sc=G.sc.slice(); put(st); card()}
    cv.addEventListener('click',e=>{if(!G||G.done||G.i>=G.list.length)return; const b=cv.getBoundingClientRect(), x=(e.clientX-b.left-V.ox)/V.s, y=(V.oy-(e.clientY-b.top))/V.s, r=G.list[G.i], hit=nearest(r,x,y);
      const free=Math.max(r.pt?150:40,14/V.s), over=Math.max(0,hit.d-free), pts=Math.max(0,Math.round(100*Math.exp(-over/400)));
      G.done=true; G.tap=[x,y]; G.near=hit.at; G.show=r; G.dist=hit.d; G.pts=pts<3?0:pts; G.sc.push(G.pts);
      const st=get(), M=st.miss||{}, mine=M[key]||{}; if(!r.pt){if(G.pts<60)mine[r.n]=1; else delete mine[r.n]; M[key]=mine; st.miss=M; put(st)}
      paint(); draw()});
    dlg.addEventListener('click',e=>{const b=e.target.closest('button'); if(!b)return;
      if(b.dataset.sx){dlg.close();return}
      if(b.dataset.sj!=null){G.show=G.list[+b.dataset.sj]; G.tap=null; G.near=null; draw(); return}
      if(b.dataset.sa==='share'){shareIt(b);return}
      if(b.dataset.sa==='again'){start(true);return}
      if(b.dataset.sa==='coast'){start(true,true);return}
      if(b.dataset.sa==='next'){G.i+=1; G.done=false; G.show=null; G.tap=null; G.near=null; if(G.i>=G.list.length)finish(); paint(); fit(); draw()}});
    window.addEventListener('resize',()=>{if(dlg.open&&P){fit();draw()}});
    fetch('streets/'+key+'.json').then(r=>r.ok?r.json():null).then(d=>{if(!d||!d.roads||d.roads.filter(x=>x.q).length<5)return; P=d; card()}).catch(()=>{});
  })();
  // what this phone opens most: counted here, kept on the phone only
  const useGet=()=>{try{return JSON.parse(localStorage.getItem('hub-use')||'{}')||{}}catch(e){return {}}};
  window.hubUsed=function(k,id,label){if(!id||id==='today')return; const U=useGet(), key=k+':'+id, u=U[key]||{k:k,id:id,l:label,n:0}; u.n+=1; u.t=Date.now(); u.l=label||u.l; U[key]=u; try{localStorage.setItem('hub-use',JSON.stringify(U))}catch(e){} paintUse()};
  function paintUse(){const el=document.getElementById('tuse'); if(!el)return; const U=useGet(), top=Object.keys(U).map(x=>U[x]).sort((a,b)=>b.n-a.n||b.t-a.t).slice(0,6);
    el.hidden=!top.length; el.innerHTML=top.length?'<h3>Your shortcuts</h3><div class="xchips">'+top.map(u=>'<button type="button" data-uk="'+esc(u.k)+'" data-uid="'+esc(u.id)+'">'+esc(u.l)+'</button>').join('')+'<button type="button" id="tuclr" style="opacity:.6">Clear</button></div>':''}
  let lastPage='today';
  document.addEventListener('click',()=>setTimeout(()=>{const b=document.querySelector('.seg button[aria-pressed=true]'), pg=b?b.dataset.p:''; if(pg&&pg!==lastPage){lastPage=pg; if(pg!=='today')window.hubUsed('page',pg,b.textContent)}},60));
  home.innerHTML='<button type="button" class="thq" id="thq">Search all of De Rock</button>'
    +(bits.length?'<p class="tbrief">'+bits.map(b=>'<span class="tbw">'+b+'.</span>').join(' ')+'</p>':'')
    +'<div class="tnear" id="tuse" hidden></div>'
    +'<div class="ttiles">'+tiles.map(t=>'<button type="button" data-to="'+(t[0].indexOf('card:')===0?t[0]:'go:'+t[0])+'">'+(TI[t[0]]?'<svg viewBox="0 0 24 24" aria-hidden="true">'+TI[t[0]]+'</svg>':'<span aria-hidden="true">'+t[1]+'</span>')+t[2]+'</button>').join('')+'</div>';
  // In view: On today, one history card and the quiz, plus any card that matters today (a power cut, a road
  // notice dated today, a public holiday today or tomorrow). The weather is in the brief and on its own tab.
  const otdEl=document.getElementById('td-otd'), otdHit=!!(otdEl&&!otdEl.hidden&&/^On this day/.test((otdEl.querySelector('h3')||{}).textContent||'')), stEl=document.getElementById('td-story');
  const KEEP=['td-on'];
  if(N.power&&N.power.total)KEEP.push('td-power');
  if((N.roads||[]).some(r=>r.date===today))KEEP.push('td-roads');
  if(hol&&hd<=1)KEEP.push('td-hol');
  KEEP.push((otdHit||!stEl||stEl.hidden)?'td-otd':'td-story','td-quiz','td-street');
  const more=document.createElement('details'), inner=document.createElement('div');
  more.className='tmore'; inner.className='tgrid'; more.innerHTML='<summary>More for today: weather, roads, somewhere to go, boats, buses, trash days and more</summary>'; more.appendChild(inner);
  Array.from(grid.children).forEach(c=>{if(KEEP.indexOf(c.id)<0)inner.appendChild(c)});
  KEEP.forEach(id=>{const c=document.getElementById(id); if(c&&c.parentNode===grid)grid.appendChild(c)});
  grid.parentNode.insertBefore(more,grid.nextSibling);
  // The day's history card sits straight under the living picture, where it is seen without a long scroll.
  {const lead=document.getElementById(KEEP.indexOf('td-otd')>-1?'td-otd':'td-story'), lv=document.getElementById('tlive'); if(lead&&lv&&!lead.hidden)lv.parentNode.insertBefore(lead,lv.nextSibling);}
  function to(t){
    if(t.indexOf('go:')===0){window.hubGo(t.slice(3));window.scrollTo(0,0);return}
    if(t==='card:td-help'&&window.hubHelp){window.hubHelp();return}
    const c=document.getElementById(t.slice(5)); if(!c)return;
    if(more.contains(c))more.open=true;
    const d=c.querySelector('details'); if(d&&t==='card:td-help')d.open=true;
    c.scrollIntoView({behavior:'smooth',block:'start'});
  }
  // one search on Today: the bar above is the search, so the header button rests while this tab is open
  (function(){const sec=document.getElementById('today'), f=document.getElementById('hfind'); if(!sec||!f||!window.MutationObserver)return;
    const set=()=>{f.hidden=!sec.hidden}; new MutationObserver(set).observe(sec,{attributes:true,attributeFilter:['hidden']}); set()})();
  // The same handler serves the home screen and the near me box, which lives at the top of Explore, Places.
  const nearBox=document.getElementById('xnearbox');
  const onTap=e=>{
    const b=e.target.closest('button'); if(!b)return;
    if(b.id==='tuclr'){try{localStorage.removeItem('hub-use')}catch(x){} paintUse(); return}
    if(b.dataset.uk){const k=b.dataset.uk, id=b.dataset.uid; if(k==='page')window.hubGo(id); else if(k==='sport'){window.hubGo('sports'); if(window.hubShowSport)window.hubShowSport(id,true)} else {window.hubGo('explore'); if(window.hubOpenPlace)window.hubOpenPlace(id)} window.scrollTo(0,0); return}
    if(b.id==='thq'){const f=document.getElementById('hfind'); if(f)f.click(); return}
    if(b.dataset.to){to(b.dataset.to);return}
    if(b.dataset.id){window.hubGo('explore'); if(window.hubOpenPlace)window.hubOpenPlace(b.dataset.id); return}
    if(b.id==='thb'){const out=document.getElementById('tnl'); b.textContent='Finding you...';
      // History near me: the forts, ruins, houses, cemeteries, kilns and monuments within a kilometre, nearest first
      navigator.geolocation.getCurrentPosition(p=>{
        const la=p.coords.latitude, lo=p.coords.longitude, rad=Math.PI/180, HK=['fort','ruin','house','grave','kiln','landmark'];
        const km=s=>{const dy=(s.lat-la)*111.2, dx=(s.lon-lo)*111.2*Math.cos(la*rad);return Math.sqrt(dx*dx+dy*dy)};
        const near=(X.sites||[]).filter(s=>s.lat&&s.lon&&s.pin!==false&&(HK.indexOf(s.kind)>-1||String(s.id).indexOf('sight-')===0)).map(s=>({s:s,d:km(s)})).sort((a,b)=>a.d-b.d);
        b.textContent='History near me';
        if(!near.length||near[0].d>60){out.innerHTML='<p class="tmuted">You do not seem to be in Bermuda, so there is nothing close by to show.</p>';return}
        const close=near.filter(x=>x.d<=1), show=(close.length?close:near).slice(0,8), far=d=>d<1?Math.round(d*100)*10+' m':d.toFixed(1)+' km';
        const line=s=>{const t=String(s.story||''), i=t.indexOf('. '); return i>0&&i<170?t.slice(0,i+1):t.slice(0,150)};
        out.innerHTML='<p class="tmuted">'+(close.length?close.length+(close.length===1?' historic place':' historic places')+' within a kilometre of you.':'Nothing historic within a kilometre. The nearest are:')+'</p><ul>'+show.map(x=>'<li><button type="button" data-id="'+esc(x.s.id)+'">'+esc(x.s.name)+'<small>'+far(x.d)+' away. '+esc(line(x.s))+'</small></button></li>').join('')+'</ul><p class="tmuted">Distances are in a straight line. Your location stays on this phone.</p>';
      },()=>{b.textContent='History near me';out.innerHTML='<p class="tmuted">De Rock could not get your location. Allow location for this site in your browser settings, then try again.</p>'},{enableHighAccuracy:true,timeout:15000,maximumAge:60000});
      return}
    if(b.id==='tnb'){const out=document.getElementById('tnl'); b.textContent='Finding you...';
      navigator.geolocation.getCurrentPosition(p=>{
        const la=p.coords.latitude, lo=p.coords.longitude, rad=Math.PI/180;
        const km=s=>{const dy=(s.lat-la)*111.2, dx=(s.lon-lo)*111.2*Math.cos(la*rad);return Math.sqrt(dx*dx+dy*dy)};
        const near=(X.sites||[]).filter(s=>s.lat&&s.lon&&s.pin!==false).map(s=>({s:s,d:km(s)})).sort((a,b)=>a.d-b.d).slice(0,8);
        b.textContent='Look again';
        if(!near.length||near[0].d>60){out.innerHTML='<p class="tmuted">You do not seem to be in Bermuda, so there is nothing close by to show.</p>';return}
        const far=d=>d<1?Math.round(d*100)*10+' m':d.toFixed(1)+' km';
        out.innerHTML='<ul>'+near.map(n=>'<li><button type="button" data-id="'+esc(n.s.id)+'">'+esc(n.s.name)+'<small>'+far(n.d)+' away, '+esc((X.kinds||{})[n.s.kind]||n.s.parish||'')+'</small></button></li>').join('')+'</ul><p class="tmuted">Distances are in a straight line. Your location stays on this phone.</p>';
      },()=>{b.textContent='What is near me?';out.innerHTML='<p class="tmuted">De Rock could not get your location. Allow location for this site in your browser settings, then try again.</p>'},{enableHighAccuracy:true,timeout:15000,maximumAge:60000});
    }
  };
  home.addEventListener('click',onTap); if(nearBox)nearBox.addEventListener('click',onTap);
  paintUse();
  if('serviceWorker' in navigator&&location.hostname.endsWith('github.io')){try{navigator.serviceWorker.register('sw.js')}catch(e){}}
})();
</script>
<script>
// Occasions (Christmas, whale season). Reads season-data, built from events/data/seasons.json. While an occasion
// is on, by Bermuda date, the header gets its look, an emblem button sits beside the name and Today gets a card.
// Both open the full list. Add ?season=xmas, whales or off to the address to try one.
(function(){try{
  var D={};try{D=JSON.parse(document.getElementById('season-data').textContent)||{}}catch(e){}
  var L=D.occasions||[]; if(!L.length)return;
  var q=(location.search.match(/[?&]season=([a-z]+)/)||[])[1]; if(q==='off')return;
  var bd=new Date().toLocaleDateString('en-CA',{timeZone:'Atlantic/Bermuda'}), y=+bd.slice(0,4), md=bd.slice(5);
  var on=function(o){return o.from<=o.to?(md>=o.from&&md<=o.to):(md>=o.from||md<=o.to)};
  var O=q?L.filter(function(o){return o.id===q})[0]:L.filter(on)[0]; if(!O)return;
  var esc=function(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
  // the year of a month and day: an occasion that runs over New Year puts its January days in the next year
  var yr=function(d){var wrap=O.from>O.to; return wrap&&md>=O.from&&d<O.from?y+1:(wrap&&md<=O.to&&d>=O.from?y-1:y)};
  var stamp=function(d){return yr(d)+'-'+d}, today=y+'-'+md;
  var nice=function(d){return new Date(Date.UTC(yr(d),+d.slice(0,2)-1,+d.slice(3),12)).toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long',timeZone:'UTC'})};
  var live=function(x){return !x.d||q||stamp(x.d)>=today};
  // an event that runs on several days keeps the days still to come, and sits at the next one
  var items=(O.items||[]).filter(live), evs=(O.events||[]).map(function(e){if(!e.days)return e;
      var ds=e.days.filter(function(d){return q||stamp(d)>=today}); if(!ds.length)return null;
      var c={}; for(var k in e)c[k]=e[k]; c.days=ds; c.d=ds[0]; return c})
    .filter(function(e){return e&&live(e)}).sort(function(a,b){return stamp(a.d)<stamp(b.d)?-1:stamp(a.d)>stamp(b.d)?1:0});
  document.documentElement.dataset.season=O.look||'';
  var mark=''; try{mark=String.fromCodePoint(parseInt(O.mark,16))}catch(e){}
  var brief=function(d){return new Date(Date.UTC(yr(d),+d.slice(0,2)-1,+d.slice(3),12)).toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short',timeZone:'UTC'})};
  var whenOf=function(e){var n=e.days?e.days.length:0;
    return [n>3?n+' days, '+brief(e.days[0])+' to '+brief(e.days[n-1]):n>1?e.days.map(brief).join(', '):nice(e.d),e.t,e.venue].filter(Boolean).join(', ')};
  var extra=function(x){return (x.note?'<p>'+esc(x.note)+'</p>':'')+(x.link?'<span>Source: <a href="'+esc(x.link[1])+'" target="_blank" rel="noopener">'+esc(x.link[0])+'</a></span>':'')+(x.place?'<button type="button" data-place="'+esc(x.place)+'">Open the place</button>':'')};
  var item=function(x,full){return '<li><b>'+esc(x.name)+'</b><span>'+esc([x.when,x.where].filter(Boolean).join(', '))+'</span>'+(full?extra(x):'')+'</li>'};
  // one folding group for each week (Monday to Sunday, Bermuda time), the first one open. Main dates sit in their week and open for the note.
  var T=Date.UTC(y,+md.slice(0,2)-1,+md.slice(3),12), mon=T-((new Date(T).getUTCDay()+6)%7)*864e5;
  var group=function(d){return Math.max(0,Math.floor((Date.UTC(yr(d),+d.slice(0,2)-1,+d.slice(3),12)-mon)/6048e5))};
  var dm=function(t){return new Date(t).toLocaleDateString('en-GB',{day:'numeric',month:'short',timeZone:'UTC'})};
  var loose=items.filter(function(x){return !x.d}), rows=items.filter(function(x){return x.d}).map(function(x){return {d:x.d,main:x}}).concat(evs.map(function(e){return {d:e.d,ev:e}}));
  rows.sort(function(a,b){return stamp(a.d)<stamp(b.d)?-1:stamp(a.d)>stamp(b.d)?1:a.main?-1:b.main?1:0});
  var G=[]; rows.forEach(function(r){var g=group(r.d); if(!G[g])G[g]={t:g===0?'This week':g===1?'Next week':dm(mon+g*6048e5)+' to '+dm(mon+g*6048e5+6*864e5),r:[]}; G[g].r.push(r)});
  var line=function(r){if(r.ev)return '<li><b>'+esc(r.ev.name)+'</b><span>'+esc(whenOf(r.ev))+'</span></li>';
    var x=r.main; return '<li class="ssmain"><details><summary><b>'+esc(x.name)+'</b><span>'+esc([x.when,x.where].filter(Boolean).join(', '))+'</span></summary>'+extra(x)+'</details></li>'};
  var opened=false;
  var dlg=document.createElement('dialog'); dlg.id='ssdlg';
  dlg.innerHTML='<button type="button" class="hubx" data-x="1" aria-label="Close">Close</button><h2>'+esc(O.title)+(mark?' '+mark:'')+'</h2><p>'+esc(O.intro)+'</p>'+(loose.length?'<ul>'+loose.map(function(x){return item(x,true)}).join('')+'</ul>':'')
    +G.map(function(g){if(!g||!g.r.length)return ''; var o=opened?'':' open'; opened=true;
      return '<details class="ssgrp"'+o+'><summary>'+g.t+'<i>'+g.r.length+'</i></summary><ul>'+g.r.map(line).join('')+'</ul></details>'}).join('');
  document.body.appendChild(dlg);
  dlg.addEventListener('click',function(e){var b=e.target.closest('button'); if(!b)return;
    dlg.close(); if(b.dataset.place&&window.hubGo&&window.hubOpenPlace){window.hubGo('explore'); window.hubOpenPlace(b.dataset.place)}});
  var show=function(){if(dlg.showModal)dlg.showModal()};
  var h=document.querySelector('header h1');
  if(h&&mark){var b=document.createElement('button'); b.type='button'; b.id='hseason'; b.textContent=mark; b.setAttribute('aria-label',O.title); b.title=O.title; b.onclick=show; h.after(b)}
  var grid=document.querySelector('#today .tgrid');
  if(grid&&items.length+evs.length){var c=document.createElement('div'); c.className='tcard'; c.id='td-season';
    var all=items.map(function(x){return {d:x.d,name:x.name,when:x.when,where:x.where}}).concat(evs.map(function(e){return {d:e.d,name:e.name,when:[nice(e.d),e.t].filter(Boolean).join(', ')+(e.days&&e.days.length>1?' and '+(e.days.length-1)+' more day'+(e.days.length>2?'s':''):''),where:e.venue}}));
    all.sort(function(a,b){var x=a.d?stamp(a.d):'',z=b.d?stamp(b.d):''; return x<z?-1:x>z?1:0});
    var top=all.slice(0,1);
    var n=items.length+evs.length;
    c.innerHTML='<h3>'+esc(O.title)+'</h3>'+(top.length?'<ul>'+top.map(function(x){return item(x,false)}).join('')+'</ul>':'<p class="tmuted">'+esc(O.intro)+'</p>')+'<button type="button">'+(n>top.length?'See all '+n:'More')+'</button>';
    c.querySelector('button').onclick=show; (document.getElementById('thome')||grid).before(c)}
}catch(e){}})();
</script></div></body></html>
"""


def main(argv: list[str]) -> int:
    os.makedirs(SITE, exist_ok=True)
    build_only = "--build" in argv
    want_deals = "--deals" in argv or "--all" in argv or not any(a in argv for a in ("--events",))
    want_events = "--events" in argv or "--all" in argv or (dt.date.today().weekday() in EVENT_DAYS and "--deals" not in argv)
    log("=== hub run %s ===" % " ".join(argv))
    if want_deals:
        deals(collect=not build_only)
    if want_events:
        events(collect=not build_only)
    elif not build_only:
        # not a planner day: still refresh the weather and re-render (today's date, cinema board unchanged)
        db = os.path.join(EVENTS, "data", "tidewatch.sqlite")
        if os.path.exists(db):
            run(["-m", "tidewatch", "weather"], EVENTS, "weather")
            run(["-m", "tidewatch", "render"], EVENTS, "events render")
        else:
            events(collect=False)
    elif not os.path.exists(os.path.join(SITE, "planner.html")):
        events(collect=False)
    if "--guide" in argv or not build_only:
        fieldguide_collect(force="--guide" in argv)
    if "--photos" in argv or not build_only:
        try:  # once every 30 days at most
            photos_collect(force="--photos" in argv)
        except Exception as e:  # never let the photo search stop a build
            log("photos: skipped (%s)" % str(e)[:120])
    try:  # once a week at most
        transit_collect(force="--transit" in argv)
    except Exception as e:  # never let the timetables stop a build
        log("transit: skipped (%s)" % str(e)[:120])
    try:  # one small page, once a day at most, so it also runs on a plain rebuild
        ships_collect(force="--ships" in argv)
    except Exception as e:  # never let the ship list stop a build
        log("ships: skipped (%s)" % str(e)[:120])
    try:  # three small feeds and two pages, at most every half hour
        notices_collect(force="--notices" in argv)
    except Exception as e:  # never let the notices stop a build
        log("notices: skipped (%s)" % str(e)[:120])
    try:  # one feed and one page, once a day at most
        bios_collect(force="--bios" in argv)
    except Exception as e:  # never let the science news stop a build
        log("bios: skipped (%s)" % str(e)[:120])
    try:  # one page and one PDF, once a day at most
        ae_collect(force="--ae" in argv)
    except Exception as e:  # never let the research ship stop a build
        log("atlantic explorer: skipped (%s)" % str(e)[:120])
    try:
        yoga_collect(force="--yoga" in argv)
    except Exception as e:  # never let the yoga timetables stop a build
        log("yoga: skipped (%s)" % str(e)[:120])
    try:  # the street game's map: read once, then every 90 days
        streets_collect(force="--streets" in argv)
    except Exception as e:  # never let the street map stop a build
        log("streets: skipped (%s)" % str(e)[:120])
    if "--usage" in argv or not build_only:
        try:  # one small read of our own counts, once a day at most
            usage_collect(force="--usage" in argv)
        except Exception as e:  # never let the usage report stop a build
            log("usage: skipped (%s)" % str(e)[:120])
    retire()
    front_door()
    try:
        share_pages()
    except Exception as e:  # never let the share pages stop a build
        log("share: skipped (%s)" % str(e)[:120])
    backup()
    publish_github()
    log("hub done")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
