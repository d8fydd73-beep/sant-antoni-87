# Sant Antoni '87 - map test 5: finding your way

Two discs, the same game on each map: SANT87-MAPTEST5 (the simplified town,
as test 4) and SANT87-MAPTEST5-TRACED (the trace, as test 3). Your latest
edits are on both.

## New
- M: the town map. The game stops and the whole town is drawn: roads white,
  sea blue, green, sand and rock; the places are cyan dots, where you're going
  is a flashing yellow cross, you are a flashing red one. M again to go on
  (it takes about a second to draw).
- The panel shows how far: after the place name, P or D, then the distance
  in 100s of metres (05 = 500 m), then the arrow and the seconds left.
- The panel names a fare's real destination (it always said DOCKS before);
  FARE while you look for one, PATIENT on an ambulance call.
- Every place is a real one, moved to the nearest kerb a car can reach from
  the harbour: never inside a building, never cut off, never in a restricted
  area. DOCKS the ferry terminal, WAREHSE the harbour crane, MARKET the Mercat
  Pages, STATION the bus station, OFFICES the Ajuntament, CHURCH the
  Esglesia, HOSPITAL the Centre de Salut, CASINO Cafe del Mar, PIER the
  breakwater, HOTEL the Portmany, BANK Santander, SCHOOL Cervantes, JEWELLER
  the West End, PRISON the Policia Local (busted: you're let out there),
  MANSION up the hill, FACTORY by Lidl, SCRAPYRD out past S'Arenal.
- Taxi fares wait on real kerbs 100-400 m away (before, they could only be
  in one corner of the map), 40 seconds to reach them; they want to go
  200 m-1 km, with 15 seconds plus 5 for every 80 m.
- Job times are worked out from the distance by road.

----

# Sant Antoni '87 - map test 4: the simplified town

The same town and the same edits as test 3, but the trace is tidied by a
simplifier before your edits go on:
- roads: one kind of street; notches filled; 1-tile slivers and stray bits
  gone, except where they join roads or run a long way (the pier)
- clutter: single odd tiles take the look of their neighbours
- city blocks: each block between roads becomes road, pavement kerb, then
  solid building; thin old-town blocks keep their houses on the street

The street network is the real one, so it should still read as Sant Antoni.
Compare with test 3 and say which drives better.

----

# Sant Antoni '87 - map test 3: Dafydd's first edits

The town map (10 m a tile, as test 2) with the edits from the map editor
painted over the OpenStreetMap trace:
- palm trees along the harbour-front pedestrian area (walk past them; a car stops)
- shop fronts on the street side of blocks (glass, striped awning, sign)
- the lighthouse at the end of the long pier
- the beach and rocks at the north-west reworked, a pedestrian path along the shore
- small fixes to buildings, roads and paving

New tiles: palm, lighthouse and shop front. One-way arrows, restricted areas
(the private harbour) and place names (Lidl, Mercadona, the Egg roundabout,
the car park) are saved with the edits but not used by the game yet: they
come with traffic, missions and jobs.

Load as before: six banks of sideways RAM (A, B, C, M, N, O); SHIFT-BREAK on
the .ssd, or the .uef.

----

# Sant Antoni '87 - map test 2: the town at 10 m a tile

Test 1 was 17 m a tile: a car as wide as a street, crashes all the time.
Test 2 is the town only, re-traced at 10 m a tile: every street at least two
tiles wide (a car and room either side), main roads three, footpaths and
car-park aisles left out. The north (the finca and Cala Salada) becomes its
own mission level later. Also: dirt tracks pale dust with red ruts (not
black like a road), and a knock under speed 40 does no damage.

Six banks of sideways RAM now (A, B, C and three for the map: VICE87M, N, O).
The map is 169 x 147 tiles.

----

# (from test 1)

The first test of Vice87 on the real map of Sant Antoni de Portmany, traced
from OpenStreetMap (map data (c) OpenStreetMap contributors, ODbL). It is
Vice87 0.20.1's engine and game, driving a 159 x 246 tile map (17 m a tile)
from Cala Salada down to the harbour and s'Arenal.

## What you need
Seven free banks of sideways RAM (your SideAid has them): bank A, B and C of
the game, plus four for the map (VICE87M, N, O, P). The disc is the way to
load it: SHIFT-BREAK on the .ssd (MMFS), then *VICE87. The tape works too
but it's long (about 130K: the four map banks are 16K each).

## What's in this test
- You start on foot on the harbour front, as if off the ferry.
- The whole map: the harbour and its pontoons, the town's one-tile streets,
  the West End, the church and the old town, s'Arenal, the main roads, the
  woods and fincas up the Cami de Cala Salada, the family finca (a motorbike
  and a car parked by it), and the two coves.
- Parked: a taxi on the harbour front, cars round the town, the ambulance by
  the health centre, two motorbikes, a car up the north road.
- Tiles: whitewashed buildings, black streets, pavements, fields, pine
  woods, red dirt tracks, red rock along the shore, sand, the sea.
- P pauses, as before.

## Not yet
- No traffic, no pedestrians, and no phone jobs (the old city's phone boxes,
  garages and cash machines are switched off). The police only appear if
  you get stars.
- The one-tile streets are two-way for now; one-way arrows come with the
  traffic.
- Getting WASTED puts you out at the health centre; BUSTED at the Policía
  Local.

Built and checked in the emulator: the map is drawn correctly everywhere
(including crossing the point 124 tiles down where the camera needs a
second byte), the loader puts all seven banks in place, and the frame rate
holds at 25 a second. Not tried on a real Beeb yet.
