# Where's my friggin' streetcar

Full-screen sonar for iPhone. You are the centre; tap it to ping. The **5 nearest real TTC streetcars and subway/LRT trains** appear as dots with direction arrows: solid = coming toward you, hollow = moving away, dashed amber ring + ↩ = short turn (hollow if it turns back before your stop). Tap a dot for route (with TTC's branch letter when the trip has one: 504A, 504B), direction, ETA at your nearest stop, distance, car number, and the stop (or station) on its route nearest you: which pole exactly, how far the vehicle is from it along the track, how far you are from it, and whether TTC's own data says the car will stop there. Tapping another dot swaps the card; tapping empty space closes it. A tap goes to the nearest dot within 28 px, so a nearer vehicle's label can't swallow it. Replacement buses are ignored.

The radar turns with your phone: up is the way you're facing, so the dots line up with the real streetcars. iOS asks for **Motion & Orientation** access on your first tap (Safari remembers it until it's quit). Tap the compass button for north-up. Heading is corrected for Toronto's ~10° W magnetic declination.

**When the compass is wrong** (a magnet in the case, a streetcar, rails), the radar doesn't take it at its word:
- **iOS says it's unsure** (beyond ±40°, or no reading, for 1.5 s): north goes up, and the hint asks for a figure 8. It turns with you again once iOS is sure to ±30°.
- **It disagrees with the way you walk.** GPS shows your real direction once you've walked straight for 20 s or more, at least three times as far as GPS is unsure of, on foot by the motion sensor. If the compass is over 55° off that for 10 s, that way is used instead, and the phone's gyro, which magnets don't touch, carries it through your turns for up to 5 minutes. It takes you to be holding the phone the way you're going. In simulated walks that takes about 30 s to put a wrong compass right with decent GPS, longer or not at all among towers, and a right one is left alone.
- ⓘ says how sure the compass is, or what it's going by instead. Tapping the compass button always gives north up.

## Streets
Dotted lines show the streets the vehicles are on, each with its name, so you can tell which dot is on Queen and which is on King.
- **The vehicles' streets first**: one that a vehicle shown is on right now (for a train, the street above it), so never more than five. A car on diversion brings up the street it's really on. A replacement bus doesn't count.
- **Then a few to find your way by**, fainter (every second spot): the main streets nearest you that cross a good part of the view, two each way, or three the same way if nothing crosses nearby (one each way when a card is open and the radar is short). None that would crowd another. Each ping picks them afresh; in between they stay put as you walk.
- **Rails**, as dots in pairs so they don't pass for streets: a subway or LRT line where its train isn't under a street (trains are placed along the real track, not on a straight line between stations), a GO, UP, VIA or Northlander line through a station that's on the radar and, out of town, the ones near you. There, the line through the station offered is the bright one. Where lines share track it's drawn once. All 15 lines are in `web/tracks.js`, the whole way: Windsor, Sarnia, Niagara, Ottawa, Cochrane (14 KB on the wire).
- **The CN Tower**, because you can see it from nearly anywhere: its name, engraved like a street's, by one spot where it stands or, when that's off the screen, by three spots running off the edge on its true bearing. Shown within 50 km, wherever there's room.
- **Drawn the way a 1950s set would have to.** Those had one beam, and a map went through the same tube as the echoes ([video map generators](https://collection.sciencemuseumgroup.org.uk/objects/co36193/solartron-video-map-generator-for-air-traffic-control-ppi-radar-displays-c-1960) mixed one into the picture). So streets are the rings' green, in the beam's own spot repeated at an even pace; the rings are solid, which is what tells them apart. The spot is the same size at any scale, so a wide view gets no heavier. Names are capitals drawn in single strokes, always level (`LETTERS` in `web/index.html`).
- **Painted by the line.** After a ping, each stretch flares as the radar line passes it and settles over a second, as phosphor does; the last ping's streets stay until the line reaches them. They're part of the page (10 KB on the wire), so there's nothing to wait for, and a redraw changes nothing you can see.
- **On the radar's own scale.** Streets go through the same rule as the rings and dots, so a dot sits on its street and the rings stay exact. That's why a straight street bends round the PING button, which stands for the single spot you're on; there, where a few metres of GPS decide which side of you a street is, it stops.
- **Which street.** A streetcar's is the one within 25 m of it that it's pointing along. Of 126 streetcars checked live, 110 were, most of them within 5 m; the other 16 were all in loops at stations or the ends of lines, and those get no street. A train's is within 130 m, or its own track is drawn instead: Line 2 mostly runs beside Bloor and Danforth, not under them.
- **Out of the way.** A street breaks for each vehicle. Names take whatever room is left after dots, labels and rings, and go without if there's none.

Contains information licensed under the [Open Government Licence – Toronto](https://open.toronto.ca/open-data-license/) (the City's [Toronto Centreline](https://open.toronto.ca/dataset/toronto-centreline-tcl/)).

## How "no replacement buses" works
- **Streetcars** (UmoIQ/NextBus live GPS): TTC runs replacement buses under streetcar route numbers (501, 504, 506…). Every vehicle has a fleet number; only TTC's streetcar fleet (#4400–4699, Flexity) is shown. The status line says how many buses were ignored.
- **Subway & LRT** (Lines 1, 2, 4, 5, 6): TTC publishes no train GPS, so positions are estimated from TTC's Next Train Arrival System (`ntas.ttc.ca`) "next train in N min" at the platforms near you, walked back along the scheduled run times (`rail-lines.js`). Shuttle buses never appear in NTAS.
- **Direction when TTC sends none.** During a disruption, cars on a diversion or held in a queue often come with no trip and no heading. The iPhone app reads their bearing from TTC's GTFS-realtime feed (`bustime.ttc.ca`), which a web page can't (no CORS). The app and the website both work it out from how far a car has moved since an earlier ping (sightings kept 5 min). Otherwise the card says "Direction unknown" and why.

Static page, no server, no API keys. Both feeds allow browser access (CORS).

## Going somewhere
Tap the filter at the top, then tap roughly where on the map, or search for it. Until Clear (or 3 hours pass), only what takes you there is shown.
- **The map.** A tap lights the cell under your finger and the two rings round it: 19 cells of 420 m, the same ground as a 15 min walk in every direction. Tap somewhere else to move it. The line at the top names the spot and says what goes there from where you are. What's lit is what's set, however the map is closed. Clear, the quiet one of the two, only puts the light out; the main button takes you back to the radar, with "Only what goes there" or, once cleared, "Show everything". Pinch out as far as all of Ontario; it opens 11 km across, or wide enough to take in Toronto if you're out of town. Lines you can ride from where you are, without a transfer, are bright and the rest are dim; once you've tapped, only the ride that gets you there is bright, from your stop to where you get off.
- **Search**, for somewhere far or exact. Stations, stops, towns and neighbourhoods come up as you type, from what's already on the phone. The Search button asks Natural Resources Canada's [Geolocator](https://geolocator.api.geo.ca/) for addresses and places, and sends it only the words typed; it's partly OpenStreetMap's data, credited under the results. The place itself is what's set, and the map goes there and lights the cells round it.
- **The rule.** A streetcar or train stays if it has yet to pass your stop, its own trip goes on to a stop within a 15 min walk of the destination (960 m in a straight line, the pace every walking time here uses), and the ride saves you walking. So the other direction, cars that have gone by, short turns that end too soon and branches that go elsewhere all disappear. The card says where to get off.
- **No transfers.** Each has to go there itself.
- **Your stop** counts too: a ride whose stop is over 3 km from you, or both beyond a 15 min walk and 1½ times as far as another's, isn't shown.
- **At the end of a line** the ride you want is still coming in, so those count, and the card says they turn round first.
- **GO, UP, VIA and the Northlander:** a station stays only if a train from there calls near the destination, with just those trains, and beside a streetcar or subway that goes there too, only if one leaves within two hours and the station is no further than you'd walk for a streetcar. The timetable files say where each train calls, so an express that skips it doesn't count.
- **What can't be told.** A car TTC has on no trip could be going anywhere: it's left out and the status line counts it. It all goes by TTC's published route for the trip, so the card's diversion warnings still matter.
- **Where the map comes from.** `web/map.json` (150 KB on the wire, fetched when the map is first opened), drawn by the page itself: no map service, so nobody learns where you are or what you tap (a Search is the one thing that's sent). It has Ontario's water, main streets within 8 km of a station, highways, and names. `tools/build_map.py` packs it from open government files (Natural Resources Canada's CanVec and geographical names, the Ontario Hydro Network, and Natural Earth for the far shores of the Great Lakes); it needs `shapely` and is run by hand. The TTC's lines on it are the same live route layouts the radar uses.

## The stop on the card
Every card names the stop nearest you on that vehicle's own trip pattern (for a train, the station and platform), and gives two distances:
- **the vehicle's**, measured along the route from stop to stop, not in a straight line: a Line 1 train at Osgoode bound for Finch is 640 m from Queen station but 1.7 km of track away, round by Union. It reads "from the stop" while the vehicle has yet to reach it, "past the stop" after, "at the stop" within 25 m (a train: when it's due now). When the track is much the longer way the card says "along the route".
- **yours**, in a straight line. Within 150 m it's to the metre with GPS's own accuracy beside it ("44 m W · ±5 m"); farther, an arrow that turns with the phone, the walking time and a Maps link.

## Last hour at the stop
A card also says about how many have come to that stop, that way, in the last hour, how often, and the longest gap. It isn't the timetable, and it's an estimate: TTC publishes where every car is now, not where it was.
- **How.** Whatever passed the stop is somewhere further along now, so where each car is says how long ago it came by. The time from the stop to there is taken from TTC's live predictions (streetcars) or the line's run times (trains), on to the end of the line and back round.
- **Both are optimistic.** In two recordings, streetcars took 1.15 times as long as predicted, on nearly every route, and a train listed as "m min" left after about 1.25 × (m + ½), on Line 2 1.15 ×. The estimate corrects for that.
- **How good.** Against what really passed on 22 December 2026. Corrected on 10:00–12:00: streetcars within one of the true count 82% of the time and within two 95% (790 checks, 7 an hour on average); Line 1 and 2 trains within two 90% (50 checks, 15 an hour). Then on 20:20–21:35, which the streetcar correction had never seen: streetcars 83% and 95% (176 checks); trains within two in 7 of 10. Rush hour and Lines 4, 5 and 6 haven't been checked.
- **What it misses.** A car or train that passed and has since gone out of service isn't out there to be counted, so it reads low while service is being cut back (Line 2 at Broadview at 21:30: 9 to 11, really 15).
- **When it can't be told** it says so: more than a third of the route's cars on no trip, or a car seen off the route by that stop and none on it.
- **Something better** needs the feed recorded all day.

## GO, UP Express, VIA Rail and the Northlander (timetables, not live)
Every train you could board in Toronto that isn't the TTC's: GO, UP Express, VIA (including the Maple Leaf to New York, run with Amtrak, and the Canadian to Vancouver) and Ontario Northland's Northlander. Stations close enough to be in view are squares on the radar (GO green, VIA yellow, ONR blue); tap one for the next trains on each line. A strip at the bottom names a station and its next train only when that's what you're after: you've set a destination one of these trains goes to, or you're out of town (over 15 km from any streetcar or subway). Stations of two railways within 500 m of each other are one.
- **Out of town.** A station up to about an hour's drive away is offered. Further than you'd walk, only trains you could get there in time for are listed. The strip gives the station and train that get you *to* Toronto soonest (a minute for each km from there), a minute's drive counting for as much as 5 minutes later: from Grimsby, which sees one train a day each way, that's usually GO down the road. The drive is estimated on the phone (9 min plus 1 min per straight-line km, going round Lake Ontario and Lake Simcoe), so your location isn't sent anywhere. Against 86 real routes it's off by 8 min on average; it's too long along the 401 east of Oshawa.
- **Not live.** Metrolinx's live feed needs a key; VIA offers none. Until then these are the published timetables, marked as such, and none of these trains is drawn on the radar or counted in the 5 nearest: nothing says where one really is. Delays, cancellations and last-minute buses don't show.
- **The last word.** Each card links to the railway's own live page: GO's departures for that station (platform, status, trains and buses listed apart), UP Express's departures, and VIA's train tracker, which goes by train number, so VIA's trains are listed with theirs. The Northlander has no live page: the card links to Ontario Northland's service updates and gives the number to call.
- **Trains only.** In GO's data a train's trips and a bus's are on different routes, so a bus is never listed as a train. Swaps planned ahead are in the timetable. VIA's airport coach is left out, and so are Ontario Northland's coaches.
- **GO lines on buses** are called out in amber: "No trains today", the buses running where the next train is over an hour off, and "Mostly buses today" when at least twice as many buses as trains leave Union. Which bus route does which line's job isn't in the data; it's worked out from the stations each one stops beside.
- **The Northlander's file** calls every route a bus; the two named Northlander are the train (same stops, days and times as the timetable Ontario Northland posts). It has northbound trains to 31 December 2026 only and southbound ones for a year. The posted timetable has no end date, so northbound trains are carried on with the same days of the week until the file has them.
- **Data.** `tools/build_times.py` packs each railway's schedule file into one of `web/go-times.json`, `via-times.json` and `northlander-times.json` (27 KB on the wire together, 70 days). The pipeline does it before every deploy and once a day; the copies in the repository are the fallback, each railway on its own. A timetable that hasn't been fetched for 3 weeks, has run out or didn't load says so. GitHub stops daily runs in a public repository after 60 days without activity: re-enable it in the Actions tab.
- GO and UP Express: Data used in this product or service is provided with the permission of Metrolinx. Metrolinx makes no representations or warranties of any kind, express or implied, with respect to the Data and assumes no responsibility for the accuracy or currency of the data used in this product or service.
- VIA Rail ([schedule file](https://www.viarail.ca/en/developer-resources)): Contains information licensed under the [Open Government Licence – Canada](https://open.canada.ca/en/open-government-licence-canada).
- Northlander: Ontario Northland's [schedule file](https://ontarionorthland.tmix.se/gtfs/gtfs.zip), published for trip planners without stated terms.

## Is this the right stop?
Stops move when routes change, and the signs don't always keep up. The card stacks up what can be known:
- **Which pole.** The stop's number (`stopId`, printed on the pole's sign) and its corner: "north side of King, past the intersection". TTC names a stop for its street, the cross street and the side of the cross street it's on; with the way cars pass it (from the stops before and after on that trip) that says whether they stop before or past the intersection. All 36 opposite-side pairs in the streetcar network's stop list agree with that reading of the names.
- **A sketch, true to scale**, when the stop is within 150 m: you in the middle (the disc is GPS's accuracy), the pole, the route with arrowheads the way cars run, a dashed ring labelled with its distance. It turns with the radar. The route line runs straight from stop to stop, so it cuts corners.
- **"✓ at the stop" means within 12 m of the pole**, not 25: the stop across the intersection is 30 m or more away. With GPS worse than ±15 m it says "about at the stop".
- **Poles this trip doesn't use.** Any stop of the same route and direction, on another trip pattern, within 150 m of the right one or 80 m of you: replacement buses' stops, another branch's, a diversion's. Listed with its number and what does stop there, drawn as an amber ✕, and if you're nearer to it than to the right pole the card says so first.
- **TTC's own arrivals.** The page already asks TTC when the car reaches that stop. If the car is on that stop's arrivals list: "✓ TTC expects this car at this stop." If the list has room (TTC gives 5 per direction) or runs past when the car could arrive, and the car isn't on it: a warning. Sampled live, a streetcar was on the list of the stops just ahead of it 133 times in 134.
- **Cars off the route.** A car more than 120 m from its own pattern (allowing for corners between stops) is called out on its card, and on the cards of other cars on that route and direction within 1.5 km of your stop: a diversion you can see happening. Over 1,060 live streetcar positions none in service was more than 105 m out.
- **Fresh patterns.** Route layouts are kept 6 hours, but a car on a pattern the saved copy doesn't have makes the page fetch it again.

Not covered: TTC's service alerts (the alerts feeds send no CORS header, so a web page can't read them), and a diversion that TTC's vehicle feed shows no sign of yet.

A car that turns back before reaching you is measured to your stop on the usual trip, and the card says it "turns back before it".

## How short turns are spotted

UmoIQ's `routeConfig&verbose` lists every trip pattern on a route, including the ones TTC hides from its own maps ("501 Queen Short Turn towards Roncesvalles", "510 Spadina towards Queens Quay"). A car is a short turn when its pattern ends partway along the route's *usual* pattern: the longest one whose end at least 30% of that route's cars (in that direction) are heading to right now, so a route currently running to Humber doesn't mark every car as short of Long Branch. Ad-hoc short turns show up as soon as dispatch puts the car on the short pattern, often only a few stops ahead; nothing in the feed reveals them sooner.

## On board: which car are you on?
Leave it open (or open it) while riding. Once you've moved at vehicle speed (16 km/h, steadily, over 10 s) it works out which TTC vehicle you're on and a strip at the bottom says so; tap it for the card.
- **How.** TTC's feed updates every vehicle's position at once, every 30 s. For each vehicle near you, each report counts for or against: was it where you were, going your way, at your speed? That adds up to how likely each is. One on another route or going the other way may be beside you once, but not time after time. A stray report counts against, without undoing the rest.
- **Late positions.** By the cars' own GPS clocks (in TTC's other feed), a reported position is typically 6 s older than its time stamp, over 15 s for a quarter and nearly 30 s for one in twenty (28 December 2026, 1,484 reports), so each is held against where you were over the last 32 s.
- **A guess first.** "Maybe" or "Probably" with the next two likeliest, from the first look. The card says how likely each is, and in the replay below that was about right: of those it gave 60–70%, some 70% were right; of those over 90%, 99%. "You're on" waits for 90%, two reports and 120 m together. Two cars nose to tail on the same trip are named together ("4501 or 4502"). A guess doesn't buzz. Buses are recognized as well.
- **A glance is enough.** What it saw still counts when you next open it, for 5 minutes.
- **How well.** Riders replayed on real streetcars, 14 minutes of 28 December 2026: their path from one TTC feed, what the app sees from the other, GPS at ±15 to ±30 m. Left open, it had the right car 95% of the time after a minute, was sure of it 81–83% of the time, and was sure of a wrong one about 1%. In 25 s glances a minute apart, it was right 94–100% of the time at the first glance and sure of it 91–96% of the time by the fifth. (The method before this one: about half after a minute, and never in glances that short.) Cars missing from TTC's feed can't be named.
- **What it warns of**, in amber (and with a buzz in the app), each as soon as the feed shows it: the car's trip ends early (where, and how many stops from here); it has left its route, and which street it's on instead; it's now on another route or going somewhere else; TTC has dropped its trip; a car ahead of you on the same route has gone off it. In the app, TTC's own detour notices for your direction too, unless that detour is behind you (they come from the GTFS-realtime alerts feed, which a web page can't read).
- **The streets still to come** ("King → Spadina → Queen → Roncesvalles") tell one variation of a route from another.
- **When TTC's published route is wrong.** On 22 December 2026 TTC had the 504 on Queen between Spadina and Shaw. All 14 cars that passed in a recorded hour ran on King, each dropped from its trip while there. So a car off its route is judged by what the route's other cars do on that stretch: if others go the same way and none is where TTC has them, the strip says so without alarm ("Running on King, not Queen as TTC's route has it. So are 2 other 504s"), and before you get there ("504s are running on King… Expect yours to as well"). It's a warning when yours is the only one, or others are on the route. Cars seen off a route are remembered on the phone for two days.
- **Limits.** Only while the page or app is open on screen. TTC publishes no train positions, so subway and LRT rides aren't recognized. A short turn shows up when dispatch puts it in the system, not before.

## Distance and your location
- **Ring labels are exact.** One rule turns a distance into a radius on screen, for rings and vehicles alike, so a ring's label is exactly how far away anything on it is. The ring round the PING button is you: **0 m**. Labels are never rounded (1250 m reads "1.25 km").
- **Mostly to scale.** The radar is true to scale unless that would press a vehicle 40 m or more away against the 0 m ring (the five nearest are spread too far apart). Then the scale tightens with distance: the outer rings bunch up, the labels stay true.
- **What's in range.** Streetcars and subways up to 15 km away (in Toronto only the far northeast corner is that far from a line); beyond that they'd be long gone before you got there. The scale fits what's shown, and rings stop at 60 km. Only the 5 nearest are drawn. More than 3 km off, ones that would land on top of each other share a marker: "507 4.4 km +2".
- **Distance beats direction when there's no room.** A marker whose true direction is off-screen or under an open card moves round its own ring, never off it. Every marker's label also gives its distance.
- **GPS only.** A phone's first answer to "where am I" is often a Wi-Fi/cell guess, ±35 m at best and sometimes a kilometre out. A ping waits up to 5 s for a GPS-grade fix (±20 m or better) and the status line shows what it got ("you ±5 m"). If it has to go ahead without one it says "rough location", draws a dashed amber circle of that size, and redoes the radar by itself when GPS arrives. After a ping the radar re-centres as the fix sharpens or you walk. A rougher reading of the same spot never replaces a sharper one.
- **Real-Earth distances.** Metres are computed on the WGS84 ellipsoid (what GPS reports on), not a round Earth, which reads 0.3% short east–west in Toronto.
- **Limits.** Phone GPS is good to about ±5 m in the open and ±10–30 m between tall buildings; it is not metre-accurate. A streetcar's own position is a GPS report about 10 s old (±10–20 m stopped, more when moving), so a car right beside you can read anywhere from "<10 m" to a few tens of metres.
- **Check it.** ⓘ shows the exact coordinates the radar is centred on, their accuracy and source, with a link to open that spot in Maps. An accuracy of several km means Precise Location is off for Safari Websites (or for the app).

## What a ping waits for
The time is all network: drawing the radar takes a couple of milliseconds. So a ping asks for as much as it can before it knows where you are, and never asks twice.
- **Streetcar positions** don't depend on where you are, so every route is requested the moment you ping, while location settles. The route numbers are built in (`ROUTES` in `web/index.html`) so this doesn't wait for TTC's route list; the list is still fetched (kept for a day) to pick up new routes, and a test fails when the two differ.
- **Head start.** While waiting for GPS, a fix already good to ±150 m is used to fetch trains, route layouts and arrival times for that spot. GPS usually lands on the same stops and stations, so those answers are reused and the radar appears as GPS locks. Nothing from the rough spot is ever drawn.
- **Arrival times come after the picture.** The radar is drawn as soon as positions and route layouts are in; TTC's stop predictions fill in when they answer (about half a second later). A car the predictions put at your stop can turn from hollow to solid at that point.
- The page is one request: the build puts the rail and street data inside it.

## One codebase, two places
| | What | Updates |
|---|---|---|
| `web/` | **Everything shared**: the radar, data, feeds, UI. This is the website *and* what the app shows. | Push to `main` → tested → live on Pages → the app picks it up on next launch |
| `ios/` | Native shell only (~200 lines): full-screen web view + Core Location for position and compass + the Taptic Engine | Push → compiled in CI; reinstall (or TestFlight) only when this changes |

The page detects the app (`window.RAIL_NATIVE`) and takes location/heading from it instead of asking the browser, and asks it to play haptics (which Safari can't); otherwise the two are identical.

## Deploy pipeline (GitHub Actions)
- **`.github/workflows/web.yml`**: on every push/PR touching `web/`, `tests/` or the build: builds `_site/` (stamps the commit + date, shown at the bottom of the ⓘ panel, and puts `rail-lines.js` and `streets.js` inside the page) and runs the end-to-end tests on an emulated iPhone, with TTC feeds replayed from `tests/fixtures/` so results don't depend on live traffic. On `main`, a green run deploys `_site/` to GitHub Pages. A red run deploys nothing.
- **`.github/workflows/ios.yml`**: on changes to `ios/`: generates the Xcode project and compiles the app on a macOS runner. Optional TestFlight upload once set up (see [ios/README.md](ios/README.md)).

Pages is set to **Settings → Pages → Source: GitHub Actions** (if it's ever switched back to a branch, the pipeline still tests but skips the deploy with a warning).

Locally: `npm test` (needs `npm ci && npx playwright install chromium` once), `npm run serve` to try `_site/` in a browser, `npm run record` to re-record the feed fixtures after changing what the page requests.

## iPhone app (personal, no prompts)
`ios/` gets location and compass from iOS directly, so nothing asks for permission after the first run and private browsing doesn't matter. It also has haptics: each marker taps as the radar line reaches it (crisp = coming toward you, soft = moving away, harder = nearer), and the vehicle right beside you gets iOS's "success" taps if it's a real streetcar, "warning" taps if it's a replacement bus. Setup and the full list: [ios/README.md](ios/README.md).

## Install on iPhone (web)
1. Open https://joe-rayment.github.io/wheres-my-friggin-streetcar/ in **Safari** → Share → **Add to Home Screen**. Allow location. (On some iOS versions a page opened from its icon can't draw in a strip along the bottom, [WebKit bug 313800](https://bugs.webkit.org/show_bug.cgi?id=313800); it's coloured to match.)
2. Optional: Shortcuts app → new shortcut → *Open URLs* (the Pages URL) → assign to the Action Button / Lock Screen / Control Center.

### No location prompts: launch from a Shortcut
iOS can re-ask for location in home-screen web apps. To avoid that, let the Shortcuts app get your location (permission granted once) and pass it in:
1. Shortcuts → **+** → add **Get Current Location** (expand it and set **Precision** to **Best**).
2. Add **Open URLs** with `https://joe-rayment.github.io/wheres-my-friggin-streetcar/?lat=`[Current Location → Latitude]`&lon=`[Current Location → Longitude].
3. Add the shortcut to the Home Screen or the Action Button. On first run choose **Always Allow**.

A position passed in this way comes with no accuracy, so the page uses the phone's own GPS instead whenever Safari already allows it without asking. Otherwise it uses the launch position, and after 45 seconds says how old it is.

Test any location: `?lat=43.6455&lon=-79.3953&fixed`.

## Updating streets
`web/streets.js` has the 46 streets with streetcar tracks (diversion tracks too) or a subway or LRT line along them, and 58 other main streets to find your way by. When track is added, put the street in the table at the top of `tools/build_streets.py`, download "Centreline - Version 2 - 4326.csv" from the City's [Toronto Centreline](https://open.toronto.ca/dataset/toronto-centreline-tcl/) and run (needs `pip install shapely`):
```
python3 tools/build_streets.py centreline.csv
```

## Updating tracks
`web/tracks.js` comes from the shapes in the schedules TTC, Metrolinx, VIA and Ontario Northland publish. When a line opens or is extended, download TTC's file (below) and the four that `.github/workflows/web.yml` fetches, and run (needs `pip install shapely`):
```
python3 tools/build_tracks.py ttc.zip go.zip up.zip via.zip onr.zip
```

## Updating station data
Subway/LRT platform order and run times come from TTC GTFS (`rail-lines.js`). When stations change:
```
curl -L -o gtfs.zip https://ckan0.cf.opendata.inter.prod-toronto.ca/dataset/7795b45e-e65a-4465-81fc-c36b9dfff169/resource/cfb6b2b8-6191-41e3-bda1-b175c51148cb/download/opendata_ttc_schedules.zip
unzip gtfs.zip -d gtfs && python3 tools/build_rail_lines.py gtfs > web/rail-lines.js
```
Streetcar stops and trip patterns are fetched live and cached (6 h). The streetcar route numbers are built in (`ROUTES` in `web/index.html`); `npm run record` followed by `npm test` says if TTC's list has changed.
