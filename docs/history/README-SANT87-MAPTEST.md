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
