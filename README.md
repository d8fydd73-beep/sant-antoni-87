# Sant Antoni '87

A top-down, GTA-style crime game for the **BBC Micro Model B**, written as if
it had come out in 1987. It's set in Sant Antoni de Portmany, Ibiza, in the
summer of '87.

You step off the ferry with nothing. You steal cars, take jobs from the phone
boxes, and stay ahead of the Guardia. Along the way you work your way up with
the town's gangs: Mariano at his bar in the West End, Neus and the harbour
family on the pier, Pepita and the okupas, and Xavi from Es Paraiso. In the
end you buy Glory's, the biggest club in town, and pull off one last night
before you sail away from Cala Salada at dawn.

- A smooth-scrolling town of about 105 × 189 squares, with the West End, the
  harbour, the bay, S'Arenal and the countryside up to Cala Salada.
- Cars, motorbikes, boats, a taxi and an ambulance. There's also a tow
  truck at the scrapyard and a lorry at the warehouses, each with its own
  jobs over the radio.
- Police with wanted stars, roadblocks and a bent cop you can pay off.
- Phone-box jobs: deliveries, taxi fares, car thefts, heists with a crew, and
  jail breaks.
- A story told through missions for four gangs, with trust that rises and
  falls. You can bank your money at the ATMs, and a status page shows how far
  you've got.
- An f7 satnav, an arrow and a distance on the panel, and a flashing marker on
  the spot.
- Joystick support.

## What you need

**The game needs 128K of sideways RAM: eight free 16K banks.** It was
developed on a Model B with a **TwoMeg** sideways RAM board and the 1770 DFS.
Any board or emulator that gives eight free sideways RAM banks, and supports
`*SRLOAD`-style loading into them, should work.

- **Real hardware:** a BBC Model B with a sideways RAM board as above, and a
  disc drive (or a Gotek, MMFS and so on).
- **Emulators:** tested in **b2**, set up as a Model B with sideways RAM in
  the spare banks.

A standard unexpanded BBC Micro won't run it.

## Playing

1. Download `SANT87-v1.0.zip` from **Releases** (on the right of this page).
2. Put `SANT87.ssd` in drive 0 and press **SHIFT+BREAK**.
3. The loader puts the eight ROM images into free sideways RAM banks and says
   which bank each went to.
4. Type `*VICE87` and press RETURN. The title screen comes up: press SPACE
   to play.

The release also has the eight ROM images (A–E for the game, M–O for the
map), if you'd rather load them another way (on the disc they're VICEROM,
VICEROB–E and VMAPM–O). There's also a printable
function key strip (`SANT87-key-strip.pdf`) to cut out and lay above the
function keys.

### Controls

| Key | |
|---|---|
| Z / X | steer left / right |
| : | accelerate (on foot: walk) |
| / | brake, then reverse |
| RETURN | get in or out of a car, bike or boat (a police car too, once its officer's out - five stars) |
| T | tow truck: hook or let go. Lorry: hitch or unhitch the trailer |
| SPACE | on foot: punch. At a lock or safe: hit the mark |
| f0 | status page; press again for the story so far, and again for the job you're on and what to do (at a bent cop: pay him) |
| f1–f6 | your six pockets: show or use what's in it; an empty one picks something up |
| f7 | satnav: choose who to go to (not during a phone job) |
| P | pause |
| Joystick | press fire to switch to it: fire 1 drives, fire 2 is RETURN |

**Hearts and lives:** the four hearts on the panel empty as you're hurt, and
come back one every 15 seconds. Lose them all and you're WASTED: a life
gone (the number beside the hearts), 100 pesetas for the hospital, and you're out
on foot outside the Centre de Salut. You earn a life more with each
promotion, each story mission you finish, and every five patients the
ambulance gets to the Centre de Salut (up to 9). Lose the last life and it's
GAME OVER: the story starts again, off the ferry.

The panel's arrow points to where you're going. The number beside it is the
distance in tens of squares, and a flashing yellow square marks the spot.

## How to play

### Getting started

You come off the ferry on the quay with 100 pesetas and a bag of
something to sell in pocket 1. There's a car on the quay, unlocked and
facing up the road into town. Your first stop is Mariano's bar in the West
End. Sell him the bag and you're in. From then on the arrow on the panel,
the f7 satnav and the f0 pages tell you where to go and what to do.

### The panel

- **Top row:** your money (in pesetas), a red **!** if you're carrying
  contraband, your rank or your wanted stars, your hearts and your lives.
- **Bottom row:** messages, or where you're heading, with an arrow and the
  distance in tens of squares. A flashing yellow square marks the spot when
  you're close.

### Getting about

- **On foot:** walk anywhere off the water. Walk up to a car, bike or boat
  and press RETURN to get in. Some parked cars are locked: press RETURN to
  pick the lock, then SPACE each time the marker reaches a mark. Three
  misses sets the alarm off, but the door still opens.
- **Cars** are quickest on the roads. Fields, tracks and sand slow you
  down. You can cut across a pavement, but drive along one for long and
  you're held back.
- **Motorbikes** go almost anywhere, pavements and footpaths included, but
  they're twitchy on rough ground.
- **Boats** go on the water only.
- Pull a driver out of their car by walking up to it and pressing RETURN.
  Run into the traffic and the other driver may come after you in a road
  rage.

### The police and your stars

Steal cars, hit people or drive like a maniac and the police notice:
- **Stars:** one star is easy to lose; four or five and they come at you
  with everything. Hit one person and you may get away with it; two in
  quick succession, or one in front of the police, and it's a star.
- **Losing them:** stars fade if you keep away from the police for a while.
  A garage respray (100 pesetas) clears them. So does hiding in a lock-up,
  or lying low at Pepe's finca up the north track.
- **BUSTED:** let a police car box you in and you're arrested. Carrying
  contraband (drugs, stolen goods, the crowbar), you lose it and all your
  cash. Clean, it's a fine of half your cash.
- **Bent cops:** about one police officer in four is bent. When he stops
  you, press f0 quickly to pay him off (200 pesetas a star).
- Steal a police car once its officer's got out and you have all five stars
  at once.

### Money and rank

- **Cash machines:** money paid in at a cash machine is safe if you're
  busted; money in your pocket isn't.
- **Rank:** jobs earn you credibility as well as cash, and your rank
  climbs from ROOKIE through DRIVER, HOOD, FIXER and BIGSHOT to BOSS. Some
  phone jobs need a higher rank.
- **Lives:** each promotion gives you a life (up to 9).

### Jobs

- **Phone boxes:** stand on one to take its next job. Each box has five,
  in order. They include delivering narcotics, stealing cars, hot cars (steal
  one, get it resprayed, deliver it), picking up a crew, and heists.
- **The story:** missions for Mariano's bars, the harbour family (Neus and
  Tío Vicent), the okupas at Pepe's finca (Pepita's old bus) and Xavi at Es
  Paraiso. Finish them all, take over Glory's in one long night, and sail
  away from Cala Salada at dawn. Each story mission you finish earns you a
  life.
- **Vehicles with jobs of their own:**
  - **Taxi:** carries fares.
  - **Ambulance:** takes the hurt to the Centre de Salut. Every five
    patients earns a life.
  - **Tow truck** (at the scrapyard): press T to hook a car or an old
    wreck and take it to the crusher. Pepe and the gang pay extra for
    clearing wrecks off their land.
  - **Lorry** (at the warehouses): press T to hitch or unhitch the trailer.

### Pages

- **f0:** your status. Press again for the story so far, and again for the
  job you're on and what to do next.
- **f7:** the satnav. Choose who to go to (not during a phone job).

### After the end

When you've sailed off from Cala Salada, THE END comes up. Press f0 to go
back to the town and carry on: the phones, the taxi and ambulance work,
your money and your rank all carry on.

## Building it yourself

Everything is built with Python 3 (no other packages are needed for the
game). The assembler, the disc and tape image writers and a BBC Micro
emulator for the tests are all in `game/tools`.

```
cd game
SAMAP=../tiles_design.json python3 build87.py
```

This writes everything to `game/out/`:

- the ROM images `VICE87.rom` (bank A) and `VICE87B`–`E.rom`;
- the map banks `VICE87M`–`O.rom`;
- the disc `VICE87.ssd`;
- a tape image, `VICE87-dev.uef`.

**Always set `SAMAP`.** Without it the build uses an older traced map.

### The tests

The tests drive the game inside the emulator in `game/tools/beeb.py`:

```
cd game
SAMAP=../tiles_design.json python3 tsa27.py
for t in tsa[0-9]*.py tlongsa.py tldrsa.py; do SAMAP=../tiles_design.json python3 $t > /tmp/$t.txt 2>&1 || echo FAIL $t; done
```

Most print `FAILS: 0` when they pass. A full run takes about a quarter of an hour.
The older `tgame`, `tcrew` and `ttear` tests are from the game's predecessor
and are expected to fail.

### How it fits together

| Bank | Source | What's in it |
|---|---|---|
| A | `gta87.6502` | the engine: scrolling, sprites, physics, the panel |
| B | `bankb.6502` | the game: police, phone jobs, the panel text, sound |
| C | `bankc.6502` | the town, the story, gangs, locks, the map page, the joystick |
| D | `bankd.6502` | Mariano's and the harbour missions, Pepita's bus, the satnav |
| E | `banke.6502` | Xavi's club missions, the ending, the status and story pages |
| M, N, O | made by `mkmap.py` | the map |

Calls between banks go through small stub routines. Banks A to D are full,
or very nearly; bank E has about 4K free.

`SA87RELEASE=1` builds the release: the same game without the SHIFT+f9
test keys, which the tests use to skip missions.

### The f0 job page

`game/mkjobpage.py` holds the text for the f0 page that describes the job
you're on, one entry per mission step. The build turns it into
`game/jobtext87.6502`.

### The map

- `tiles_design.json` is the designed town, and `design.py` builds it.
- `map_edits.txt`, `north_edits.txt` and the `edits/` folder are the
  hand edits on top of it.
- `editor/` is the map editor.
- `map-tracing/` has the scripts that made the first trace of Sant Antoni.
  It needs OpenStreetMap extracts of the town (not included).

### Other bits

- `keystrip/strip.py` makes the printable function key strip (it needs
  `reportlab`).
- `docs/history/` has the notes from every test build, from the first map
  test to the finished game.

## Credits

Written by **D8fydd-Beep**, 2026.

The street plan of Sant Antoni was first traced from
[OpenStreetMap](https://www.openstreetmap.org/copyright) data,
© OpenStreetMap contributors, under the Open Database Licence (ODbL).

## Licence

MIT: see [LICENSE](LICENSE).
