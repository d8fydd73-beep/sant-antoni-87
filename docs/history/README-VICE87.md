# VICE87 — development build 0.20.1

Vice87 (formerly GTA87): GTA reimagined as if it had been made in 1987, as a
sideways ROM for the BBC Micro Model B. (C)2026 D8fydd-Beep.

## What's new in 0.20.1 — pause, a heavier lorry, longer hauls

- **P pauses** the game: "PAUSED: P TO GO ON". Everything stops - traffic,
  police, the job clock, the sound - until you press P again.
- **The lorry pulls away slowly:** a third of a car's acceleration, cab on
  its own or with a trailer.
- **Longer hauls:** the docks to the station, the warehouse to the pier,
  the factory to the mansion, the market to the hospital, the station to
  the warehouse - right across the map now (59-91 squares). Pay £570-£820.

## What was new in 0.20 — the lorry

- **An articulated lorry.** Its cab (blue, black chassis) is parked on the
  quayside at the docks. On its own it drives like a car.
- **Haulage jobs.** Sit in the cab with nothing on and no police after you
  and the radio gives you one: "TRAILER AT <place>". A long red trailer is
  waiting there. Back the cab up to the front of it and press T to hitch up
  ("HOOKED"), then "HAUL IT TO <place>". The trailer swings round behind
  the cab on the bends - mind the corners. Top speed is lower with it on.
  Stop on the square to deliver: £250 for the short run up to £840 for the
  long one, and cred.
- T lets the trailer go anywhere; it waits there for you to come back for
  it. Get out of the cab and it's left too. A trailer can't be driven, and
  the tow truck can't hook one (nor will the crusher take it).
- The five runs: docks to the factory, the warehouse to the market, the
  factory to the station, the docks to the warehouse, the station to the
  hotel.
- (Behind the scenes: the pictures kept in the second and third ROMs are now
  cached for anything parked, not just for you, which keeps the screen
  steady when a lorry or ambulance is in view.)

## What was new in 0.19.3 — no room on the bike

- Turn up for a crew job on a motorbike and, if there's more than one of
  them, they won't get on: "TOO MANY FOR A BIKE". Fetch a car. A getaway
  pickup or the jail break (one passenger) still rides pillion.

## What was new in 0.19.2 — steadier when fast

- A motorbike steers every frame (twitchy, nimble) below about two-thirds
  of full speed; above that it steadies and turns like a car.

## What was new in 0.19.1 — gentler on the bike

- Only a crash at (or very near) full speed throws you off a motorbike and
  sends you to hospital. Anything slower just does damage - still twice
  what the same crash does to a car.

## What was new in 0.19 — motorbikes

- **Two motorbikes** are parked round the city (in the bays where an
  ordinary car used to be: north of the middle, and down in the south).
  Red tank, the rider's cyan helmet, white handlebars, a yellow headlamp;
  drawn from the third ROM like the ambulance. They're never locked.
- **Handling:** they pull away much quicker (about two-thirds more
  acceleration) and steer twice as fast - every frame, like a car with the
  handbrake on. Same top speed. The engine note is an octave higher.
- **Crashes hurt more:** twice the damage of a car for the same crash.
- **A hard crash throws you off:** hit something flat out (since 0.19.1)
  and you're WASTED - a life gone and out of the hospital (£100 bill).
  A bike that's written off by damage just loses you a heart. Either way
  there's nothing left of it (no burnt-out wreck); it turns up again where
  it was parked, like any car you lose.
- The police and the traffic drive as before whatever you're on.

## What was new in 0.18 — the ambulance

- **An ambulance** waits beside the hospital (white, a red cross on the
  roof, a flashing blue light bar). Its pictures are the first kept in the
  third ROM (VICE87C).
- **Calls.** Drive it with no other job on and no police after you and,
  after a few seconds, "EMERGENCY! GET THERE": someone is lying hurt on a
  street corner a few blocks away, marked like any job, with 30 seconds to
  reach them. The siren goes while you're on a call.
- **Pick them up** by stopping beside them, then "TO HOSPITAL! QUICK!".
  Stop on the hospital square: £50 a patient plus £2 for every second to
  spare, and 3 cred a patient. Get out on the way and the patient's lost.
- **Anyone you run down hard is left lying in the road** now (they used to
  vanish). In the ambulance, stop beside them and they're taken aboard
  too - up to three at once, including on the way to a call. Leave them
  and they're cleared away once you're far off.
- (Bank A had to shrink one message to fit: without a BASIC ROM the loader
  just says "No BASIC".)

## What was new in 0.17 — fists

- **Knocked down, not always killed.** Hit someone at a steady speed (under
  about half speed) and they go flat on the ground instead. Hit them fast
  and they're killed, as before (2 cred). Knocking someone down in front of
  the police is bad driving: a star.
- **They get up.** After a second on the ground about half of them get up
  and come after you, the rest run off. On foot they punch you (a heart
  each time). If you're stopped in a car they drag you out ("DRAGGED OUT!
  FIGHT!") and keep fighting; your car stays where it was.
- **SPACE punches on foot** (one punch per press, about two a second at
  most). Anyone walking goes down with one punch and will want a fight
  when they get up. Someone already fighting takes two, and after that
  they've had enough and run off when they get up. Punching a policeman
  is a star. At a locked car or a safe, SPACE still picks the lock.
- **The lock and the safe are a touch slower** (the marker moves every
  5, 4, 3 frames instead of 4, 3, 2).

## What was new in 0.16 — safes, shifts and bad driving

- **The police see bad driving.** Crash into the traffic, drive along the
  pavement or across the grass, or knock someone down while a police car
  can see you, and you get a star. (Once you're on two stars they've
  already got your number, so it doesn't stack further.)
- **Killing pedestrians costs cred**, seen or not: 2 cred each time.
- **Taxi shifts.** Five fares and the shift's over ("SHIFT OVER!"). The
  taxi shows "OFF DUTY: DO A JOB" until you've done another job, then you
  can take fares again.
- **Cracking the safe.** On the bank, casino and payroll heists, once the
  crew are inside, the message line becomes the safe: "SAFE: SPACE
  CRACKS". It works like the lock: three pins, SPACE on the mark. You have
  as long as the crew are inside.
  - Crack it: "SAFE OPEN! QUIET JOB". The crew come out sooner, and the
    police start two stars lower (one at least).
  - Fumble it three times, or run out of time: "FUMBLED IT: ALARM!" and
    the crew run out to full heat, as before.

## What was new in 0.15.1 — a clock for the lock

- **20 seconds to pick a lock**, shown in yellow on the lock line (between
  the pins and the track). On a job car the job's clock is set to 20
  seconds when you start; run out and the job's lost as usual. On any
  other locked car you just get "TOO SLOW: TRY AGAIN" and it stays locked.
- **Then time to deliver it.** Once a job car's open, the job clock starts
  again with 20 seconds plus one for every two squares to the drop-off.
- The track is a little shorter (14 cells) to make room for the seconds.

## What was new in 0.15 — picking locks

- **Locked cars.** The job car on a car-theft or hot-car job is locked, and
  so are three of the parked cars round the city (never the tow truck or
  the taxi). Cars in the traffic aren't: you can always pull a driver out
  instead. A car you've driven and left isn't locked any more.
- **Picking the lock.** Walk up to a locked car and press RETURN:
  "LOCKED: SPACE PICKS". Then the message line becomes the lock: three
  pins on the left, and a track with a yellow mark and a white marker
  sweeping back and forth. Press SPACE as the marker passes over the mark
  (it turns green) to set a pin. Each pin has its own mark, and each is
  quicker than the last. All three set: "UNLOCKED: GET IN!", then RETURN
  as usual.
- **Fumbling it.** A miss drops the pins and you start again. Three misses
  and the alarm goes off ("ALARM! SMASHED IT"): one star, but the door's
  open. Walk away and you've given up (the car stays locked).

## What was new in 0.14.2 — drivers fight back

- **Time after a respray.** On a car job, once the car's resprayed the
  clock goes up to at least 20 seconds plus a second for every two squares
  to the drop-off, so you can deliver it carefully.
- **Getaway jobs:** stop on the square and one of the crew walks out to the
  car and gets in (with a beep). The police saw: one star, easy to lose.
  The trips are all long now (Station to the Docks, the Hotel to the
  Church, the Warehouse to the Pier, the Bank to the Mansion, the School to
  the Mansion). Every pickup beeps.
- **Road rage on foot:** if you're out of the car and the angry driver
  hits you at speed, you're RUN OVER: a heart gone (not killed outright).
- **Carjacked drivers fight back** (about half of them). He's on the ground
  for a second, then comes after you on foot. If he reaches you he punches
  you (a heart a time). If you're still sat in his car, nearly stopped,
  when he gets to the door, he has you out ("HE TOOK HIS CAR BACK") and
  comes after you in it. He gives up after about ten seconds or if you get
  away, and you can run him down. The others just run off as before.
- The tow truck and taxi code now only runs when it's needed, which saves a
  little time every frame.

## What was new in 0.14.1 — fairer arrests

- Getting stopped by a police car (rammed, or boxed in) no longer means
  BUSTED a second and a half later. At 1-3 stars an officer gets out and
  has to stand at your door for a moment (2 seconds at one star, 1.6 at
  two, 1.2 at three) before you're dragged out, so if you get moving you
  can still get away. Sitting still it now takes about 4 seconds at one
  star and 3 at two or three. Four and five stars are still quick (under a
  second at five).
- Boxed in by a police car with no officer about: 6, 5, 4, 2 and 1 seconds
  for 1-5 stars (was 1.5 seconds at 1-3).

## What was new in 0.14 — road rage, overtaking, cars going home

- **Three ROM images now.** The game is now in three 16K parts, so it
  needs three free sideways RAM banks. The loaders on the tape and disc
  load all three. VICE87C holds the tow truck, the taxi and the new
  car-keeping, with about 12K free for what comes next.
- **Traffic goes round you.** Stop in a lane and the car behind waits a
  moment, then pulls out into the other lane when it's clear, passes you
  and pulls back in.
- **Road rage.** Ram a car in the traffic hard enough and its driver comes
  after you ("ROAD RAGE!"). It drives like the police and rams you (a bit
  of damage each hit). It gives up after about 25 seconds and pulls over,
  or goes if you get far enough away. Only one at a time.
- **Cars you leave go home.** A parked car you've driven and left, once
  it's been out of sight for about 40 seconds, turns up back where it was
  first parked, fixed up. A car you took from the traffic just goes.
  Wreck or crush a parked car and a new one appears at its spot later.
  The tow truck and taxi go back to the scrapyard and the rank. (It only
  happens out of sight, so you never see a car vanish.)
- **Taxi fares:**
  - Fares wait two or three blocks away, and always want to go at least 20
    squares.
  - Pull up near them and stop: they walk over and get in.
  - The fare is £3 a square, so short trips pay less, plus the tip for
    time to spare, less damage.
  - Drive badly: "CAREFUL! SLOW DOWN!", then "LET ME OUT!", and the
    moment you stop they jump out and run off without paying.
- **The taxi's roof sign flashes**, so the cab is easier to find. It's on
  the pavement just below the STATION: from the start, about 19 squares
  right and 8 up.

## What was new in 0.13 — the taxi

- **A black cab** waits on the rank by the STATION (just below the station
  square). It's black with a white edge so it shows on the road, cyan
  windows and a yellow TAXI sign.
- **Fares.** In the cab with no other job and no police after you, after a
  few seconds someone starts waving on a street corner a block or so away
  ("FARE! PICK THEM UP"; the arrow points to them). Pull up beside them
  and stop: they get in and say where ("TAXI TO PIER"), always somewhere
  a fair way off. The clock shows the time you've got.
- **Pay:** £10 plus £2 a square of the trip, a pound for every second to
  spare, and £2 off for every point of damage you do on the way (never
  less than £5). +2 cred a fare. Another fare turns up a few seconds later.
- Get stars with a passenger aboard and they run off ("PASSENGER FLED!").
  Get out of the cab and the fare's lost. Run out of time and it's TOO
  LATE as usual.
- **Out on the driver's side.** Getting out of a car now puts you on the
  right, as in a British car (the left only if the right is blocked).
- **Room:**
  - The taxi's pictures live in the second ROM. While you're driving the
    cab, the current one is kept in memory, so it's only copied over when
    the cab turns.
  - The police officers' pictures are now made at start-up from the
    walking man's (white and blue swapped), which freed 1K of the second
    ROM.
  - The parked cars' list moved to the second ROM.
  - Both ROMs are close to full again (the first has 256 bytes free, the
    second about 800).

## What was new in 0.12 — the tow truck

- **The tow truck** is parked at the scrapyard (the left side of the yard,
  facing up). It's yellow, with a flashing beacon on the cab and a boom on
  the back. Get in with RETURN as with any car.
- **T hooks a car.** Back up (or pull up) so a parked car or a wreck is
  just behind the truck, nearly stop, and press T: "HOOKED". It swings
  round behind you as you drive. Press T again (or get out) to let it go
  where it is. With a car on the back the truck's top speed is lower.
- **The crusher takes what's on the hook.** Drive onto the crusher with a
  car or wreck on the back and stop: it's scrapped (£25 for a wreck, up to
  £100 for a car), and you keep the truck. You can't scrap the job car.
- **Tow jobs on the radio.** Sit in the truck with no job and no police
  after you, and after a few seconds the radio gives you one: "TOW: CAR AT
  ..." A broken-down car is waiting at that place. It won't start, so you
  can't just drive it. Hook it, take it where the message says ("TOW IT TO
  ..."), and stop on the square to get paid. There are five tow jobs, given
  out in turn.
- **The hospital has its H**, like the police station's P (the block at the
  right of the middle of the map).
- **Room in the first ROM.**
  - Walkers and the player on foot now use 8 headings, like the police
    officers.
  - The wreck pictures moved to the second ROM. The first ROM fetches them
    when it draws a wreck.
  - That made room for the tow truck's 16 pictures, but the first ROM is
    still nearly full, so the next vehicle types will have to live in the
    second ROM.
- Known: towing at full speed diagonally across the blocks (off the roads)
  can tear a line of the map now and then. Towing along the roads is clean.

## What was new in 0.11.2 — wrecks

- A car you write off no longer vanishes. It stays where it was as a
  burnt-out wreck, smouldering, and you're thrown out. It can't be driven,
  and it's solid, so you and the traffic have to go round it.
- Police cars that are destroyed stay as wrecks too.
- Wrecks are cleared away once you're well out of the area (16 squares).
- If the car is written off by a crash at full speed, it's WASTED: you
  lose a life and £100 and walk out of the hospital. A slower write-off
  (worn down by knocks) just costs a heart and 10 cred, as before.
- Every WASTED now comes out at the hospital, not the police station.

## What was new in 0.11.1 — the handbrake

- **SPACE is the handbrake.** It slows the car hard, the nose swings round
  twice as fast, and the car keeps sliding the way it was going while the
  nose comes round - a handbrake turn. Let go and it straightens up. It
  screeches while you're sliding.
- **The engine:** as quiet as the chip goes, and silent when you're stopped.
  (It turns out the quiet tick-over in 0.10.1/0.11 never happened: a
  scratch byte was reused, so the engine always played at the "moving"
  volume. That's fixed.)
- Police cars and officers aren't affected (they always go the way they
  face).
- New test: thand.py.

## What was new in 0.11 — crews, lock-ups and the crusher

- **Cars delivered in perfect condition.** Park a stolen car at the drop-off
  with any damage and it's "FIX IT FIRST: GARAGE": the arrow points to the
  nearest garage, which fixes it free, then you take it back.
- **Five new crew jobs**, each phone now has five jobs. All work like the
  bank job (pick up the crew, they go in, you wait, they come out):
  - SMASH+GRAB (phone 3, DRIVER): two crew, the JEWELLER, a short wait,
    two stars.
  - JAILBREAK (phone 1, FIXER): one man at the PRISON gate, three stars
    the moment he's in.
  - THE DEAL (phone 4, HOOD): two crew meet someone at the PIER; half the
    time it's a set-up and the police turn up, half the time it's all
    quiet and you drive straight to the hideout.
  - CASINO JOB (phone 2, BIGSHOT): three crew, three stars.
  - PAYROLL (phone 5, BOSS): three crew, a long wait, four stars, big money.
- **The river is mostly built over** (see out/VICE87-map.png). There are
  now lock-ups, a scrapyard, the prison and the jeweller where it was.
- **Lock-ups** (yellow doors): drive in and stop with no police on the
  screen, and you lose them - no respray, same colour. With the police
  watching: "THEY CAN SEE YOU!". A crew job's "lose the police" works at a
  lock-up as well as a garage.
- **The crusher** (in the scrapyard): stop on it in any car except the job's
  and it's scrap: £100, less £2 for each point of damage. Bang.
- Slightly less work per frame for the traffic and the siren (checked every
  4th frame), which keeps the scrolling as clean as it was.
- New test: tcrew.py (perfect condition, lock-ups, crusher, every crew job
  from start to payment); mapimage.py draws the map.

## What was new in 0.10.1

- **Engine much quieter and lower:** a low rumble (about 120 Hz ticking over,
  up to about 180 Hz flat out) at a low volume, just there in the background.
- **Wrecking a car goes bang:** your car being written off, or a police car
  wrecked, sets off a long explosion on the noise channel.
- **Fixed: a car driving off the map into the sea.** A car that started in
  the middle of a junction missed its turn and could carry on off the edge.
  Cars now never start in a junction, and any car off the map is removed.
- **The map over the panel (your photo):** I couldn't make it happen in the
  emulator (876 TV frames of chasing, busts and respawns, every one with the
  whole panel), so this is a guard rather than a sure fix: if a picture
  switch ever comes so late that the beam is already 160 lines down the
  screen, it now waits for the next frame instead of risking the panel's
  address. If you see it again, tell me what was happening (busted? on
  foot? siren going?) and whether it happens with the sound off (S).

## What was new in 0.10 — sound

The game now drives the SN76489 sound chip itself (through the System VIA,
the way the MOS does), once a game frame. **S** turns the sound off and on.

- **Engine** (tone 0): a low hum in a car, rising from about 140 Hz at a
  standstill to about 370 Hz flat out, with a slight wobble. Quiet on foot.
- **Siren** (tone 1): two tones (600 and 450 Hz), half a second each, while
  you're wanted and a police car is on the screen. Louder the nearer it is.
- **Tone 2:**
  - jingles: job done (C E G C), promotion (a fanfare), BUSTED (falling),
    WASTED (low and falling)
  - bleeps: taking a job, the cash machine; a low buzz for "no" (NEED RANK,
    NO MORE WORK, can't afford the respray, TOO HOT TO RESPRAY)
  - two quick high bleeps when you get another star
  - a phone with work within a few squares rings: brr-brr ... brr-brr
  - the bank alarm bell while the crew run out of the bank
- **Noise:** a crash whenever your car takes damage; a skid when you turn
  hard at speed; a thud when you knock somebody down.
- out/VICE87-sound-demo.wav: half a minute of what the chip does (from the
  emulator: engine, crash, skid, siren, phone, the jingles, the alarm bell).
- New tests: tsound.py records every byte sent to the chip and checks the
  engine, siren, crash, jingles, the phone and S; tsdemo.py makes the WAV.

## What was new in 0.9 — smoother, and two fixes

- **Faster redrawing.** Putting the map back behind a moving car or person
  now only copies the lines it covered, works out each screen address once a
  row, and looks each map tile up once instead of for every cell: about 3,400
  cycles instead of 6,000. Each moving thing now costs about 6,700 cycles to
  move on the screen instead of 9,300, so more of them get moved in each
  picture (3 or 4 at a time when the screen isn't scrolling).
- **More people about:** up to three walking (three cars). When you're wanted
  there are fewer (the police need the time).
- **Fixed: stuck between cars.** When your car was touching another car you
  couldn't move at all, even away from it. Now you can always move away from
  a car you're touching (just not into it).
- **Fixed: a car jumping lanes.** A car held up for three seconds turned
  round by jumping into the other lane, even in front of you. Now a car held
  up by you just waits, and one held up by anything else only turns round
  when it's off the screen.
- **Respray then dragged out:** after a respray the police drive off, and for
  five seconds bumping into a police car (easy to do in the garage
  entrance with them parked there) doesn't count as a crime. That was what
  gave you a star back straight after the respray.
- Tests: ttraffic.py adds driving away from a car you're touching, a car
  held up by you waiting, and the respray grace.

## What was new in 0.8 — traffic, people, carjacking

- **Traffic.** Up to three cars at a time around you, driving on the left:
  east-bound in the upper lane, west-bound in the lower, south-bound on the
  right, north-bound on the left. At each junction a car goes straight on,
  turns left or turns right, and turns from the right lane. Cars wait
  behind whatever is in front of them (you included); held up for three
  seconds they turn round. You can crash into them; the police crash into
  them too.
- **People walking** round the pavements of the blocks (up to two at a time).
- **Carjacking:** on foot, stand next to any traffic car and press RETURN.
  You pull the driver out and take the car; he runs off. If the police can
  see you (a police car or officer on the screen) it's a star.
- **Running people over** (driving onto the pavement at a fair speed) - they
  vanish; in sight of the police it's a star.
- A little easier, after your first try at 0.7: one star fades in about 4
  seconds out of sight (two in 7, three in 12, four in 20); officers are a
  bit slower at one and two stars; and it takes longer for an officer to
  drag you out at low stars.
- More objects: the game now keeps 24 things at once (was 16): you, the
  parked cars, the police, the heist crew, the traffic and the people.
- Keeping the screen smooth: every car and person is only redrawn when it
  has moved, and only as many as there's time for in each picture (just one
  while the screen is scrolling; the others keep their last picture and
  catch up a moment later). So the traffic can look a little jerky while
  you're driving fast; the scrolling stays clean.
- Fixed: the random numbers shared memory with the police code's scratch
  space, which could send a police car off in the wrong direction.

## What was new in 0.7 — the police, more like GTA1

- **Police officers on foot.** When a police car stops near you (you on
  foot, or sitting nearly still in a car) an officer in blue gets out and
  runs after you. He's a little slower than you at one or two stars, as
  fast as you at five. If he catches you on foot: BUSTED. If he gets to the
  door of a car that's stopped or crawling: "DRAGGED OUT: BUSTED!". If you
  drive away he goes back to his car (which waits for him) and they come
  after you again.
- **Run an officer down** (driving at a fair speed) and he's out of it, but
  it's another star.
- **Ramming.** Up to two stars the police try to box you in; from three
  stars they ram you, and each ram damages your car (more at higher stars).
- **Losing them:**
  - Stars fade while no police car or officer is on the screen: one star in
    about 6 seconds, two in 10, three in 15, four in 25. Out of sight, out
    of mind - so drive away and hide.
  - Wrecking a police car at one or two stars knocks a star off.
  - A respray: now £100 a star (£100, £200, £300, £400).
- **Five stars: they will get you.** Three police cars, officers as fast
  as you, the stars never fade, and no garage will touch the car ("TOO HOT
  TO RESPRAY!"). Boxed in for a second and you're done.
- Police cars and officers move in the spare time at the end of the first
  and of the second TV frame of each picture (each one once a picture). In
  the tests they got their move in 99% of pictures, and the scrolling stayed
  tear-free.
- Fixed: the police cars used the on-foot collision shape whenever you
  were on foot.
- Tests: tpolice.py adds officers (BUSTED on foot, dragged out), ramming
  damage, five stars, respray prices and fading.

## What was new in 0.6.2

- Fixed: a strip of wrong map (a column of sea) could appear when the game
  started on a real Beeb. The scrolling and game variables (&0F00-&10FF)
  weren't all cleared at the start, and whatever was left in memory made
  the first frame draw a column it shouldn't. Both pages are now cleared
  first thing. The emulator tests now start with random memory from &0E00
  to &16FF (without the fix, the emulator crashed).
- The police now come after you for car jobs too, so you see them early:
  stealing the job car on a CAR THEFT gives one star, on a HOT CAR two
  (once per job). The free respray on a hot car job now clears the stars,
  like any other respray.

## What was new in 0.6.1

- Fixed: on a real Beeb you could get into a car but it wouldn't move. A
  new variable (the car the police code is driving) wasn't cleared at the
  start, and with whatever was left in memory the player's car counted as
  being in its own way. It is cleared now, along with the other new
  police/heist variables. The emulator tests now start with random memory,
  as a real machine does, to catch this kind of thing.

## What was new in 0.6 — police, BUSTED, cash machines and the first heists

- **Wanted stars and the police**, like GTA1. Stars show in blue on the
  panel where your rank normally is.
  - One or two stars: one police car, not very fast. Three or more: two of
    them, flat out.
  - They come in off the screen on the roads, follow the road grid towards
    you, and drive straight at you when they're close. If they get stuck
    they back up and try again. A wrecked police car is gone.
  - Ramming a police car earns you another star (up to five).
  - Stars fade one at a time after about 12 seconds with no police within
    10 squares. A respray at any garage clears them all at once. With no
    stars the police drive off.
- **BUSTED!** Sit still with a police car right next to you for about a
  second and a half and you're arrested: the cash you're carrying is taken,
  any job is lost, and you come out of the police station on foot. Money in
  the bank is safe, and you don't lose a life. (Being WASTED also clears
  your stars now.)
- **Cash machines** (four on the map: green boxes with a white screen). Stand
  on one on foot and the panel shows your bank balance. **D** pays in all the
  cash you're carrying; **W** takes out £100. One press, one go.
- **The heist** (a new job on three of the phones; each needs a rank):
  1. Drive to the safe house (P) and stop on the square. The crew walk out
     one at a time and get in. Don't move, or they go back in.
  2. Drive to the BANK (B) and stop. They get out and go inside.
  3. Wait. It takes 8 to 13 seconds, and you mustn't leave the square or get
     out ("YOU LEFT THE CREW!").
  4. The alarm goes off: three stars. The crew run out and pile in.
  5. Lose the police: the panel points you to a garage (R) for a free
     respray, which clears the stars.
  6. Drive to the hideout (D) and park. About £2000-£2950 and a lot of cred.
  - No clock on a heist. Getting out of the car on the way (or getting
    BUSTED) loses it.
  - Heists: WAREHSE→BANK→DOCKS (HOOD), MANSION→BANK→PIER (FIXER),
    HOTEL→BANK→FACTORY (BIGSHOT).
- **Jobs that need a rank**: a phone with work above your rank says
  "NEED RANK: FIXER" and so on. Each phone now has four jobs.
- How it fits in the frame time: the police only *steer and drive* at the
  end of the frame, in the time the screen work leaves (if there isn't
  enough time they wait a frame). With two or more people/police cars on
  the screen, each is moved on alternate pictures (odd slots, then even).
  So the scrolling stays tear-free during a chase.
- Fixed: drawing the people/police could, by chance, overwrite the message
  timer (a stale loop index).
- New tests: tpolice.py (cash machines, rank, stars, police, BUSTED, the
  whole heist, leaving the crew, busted on a job), tchase.py (drawing during
  a chase); ttear.py, tlong.py and tmapall.py take WANTED=3 to run with
  police about.

## What was new in 0.5.4

- No more overlap at the edges when scrolling fast left, right or up. The
  new strip of map at the edge used to be drawn after the picture had
  already moved, so for a moment the edge showed old memory. Now:
  - the game still runs at 25 frames a second, so each picture is on screen
    for two TV frames; at the end of a game frame it waits for the second
    of them and draws the next picture's new rows and columns just after
    the beam has finished with that memory (a spare VIA timer, started at
    each vsync, says where the beam is);
  - a new top row goes in the screen's spare row (never on show), so it is
    drawn straight away; a new bottom row, and the column cells low down
    the screen, are drawn just after the switch, while the beam is still
    near the top;
  - so by the time the picture moves, every new strip is in place, and the
    player is drawn first, well before the beam reaches him.
- The camera scrolls sideways at most 2 bytes a frame (the car does 1.75).
- New tests: ttear.py checks every byte of every new strip against when the
  beam shows it; tlong.py checks a new picture every 2 TV frames, always
  set before the playfield starts; tmapall.py checks the map after every
  frame of driving in all directions.

## What was new in 0.5.3

- An 8-line black gap between the map and the status panel.
- No more blanking at all, so the whole playfield shows (from 33-40 lines
  after vsync, like an ordinary Beeb screen), and the flicker along the top
  line has gone. The bottom part of the screen (CRTC cycle A) now shows 9
  character rows of RAM at &1700-&2FFF: a black row, the 2 panel rows (now
  at &1980), then black rows through the vsync. So nothing needs hiding.
- Fixed a broken frame (found while testing 0.5.2's change): if the fine
  scroll changed just after vsync, the first split interrupt could arrive a
  couple of lines before the playfield started. setcrtc now restarts the
  timer whenever it changes the scroll.
- The camera centre is back near the middle (CENTY 124).

## What was new in 0.5.2

- More of the playfield shows at the top of the screen (about 20 lines).
  The display was blanked for a fixed 60 lines after vsync while the
  screen switched from the panel to the playfield; the playfield actually
  starts 33-40 lines after vsync (depending on the fine scroll), so the
  blanking now ends 3 lines after that, worked out every frame.
- The camera keeps you in the middle of the taller picture (CENTY 134).

## What was new in 0.5.1

- Fixed: the status panel could flash with bits of the map (and look
  garbled) for odd frames. When a frame of the game ran a little long, the
  main loop updated the scroll registers after the split interrupt had set
  the panel's screen address, so that TV frame showed the map where the
  panel should be. The second split interrupt now leaves stage = 2, so a
  late update waits for the next vsync instead.

## What was new in 0.5

- The game is now in two sideways banks, ready for traffic, pedestrians and
  the police. Nothing changes in play. Bank B has 12K free.

## What was new in 0.4

- New name: **Vice87**. Start it with `*VICE87`. Files are VICE87.rom,
  VICE87-dev.uef, VICE87.ssd. The loader reuses a bank that holds an old
  GTA87 or VICE87.
- Vice jobs:
  - CAR THEFT: steal the waiting car, drive it to the drop-off and park on
    the square.
  - HOT CAR: steal it, take it to the garage shown (panel says GARAGE R)
    for a respray (the job pays for it), then deliver and park it. It can't
    be delivered until it has been resprayed.
  - NARCOTICS: pick up the gear and drop it off, on foot or in a car.
  - GETAWAY: collect the crew in a car and drive them to the drop-off.
- Fixed: a parked car next to where you got out could lose part of its
  picture.

## What was new in 0.3 — the career

You start as a ROOKIE with no money. Work your way up to BOSS by doing jobs.

- **Phone boxes** (red boxes on the pavement). Walk onto one to take its
  next job. There are 5 phones with 3 jobs each, and you can do them in any
  order. The panel arrow points to the nearest phone that still has work.
- **Jobs:** the place to go is shown on the panel with P (pick up) or D
  (drop off), an arrow and the seconds left. The spot itself is a yellow box
  on the map.
  - CAR JOB: a car (cyan) is waiting at the pick-up place. Walk to it, get
    in with RETURN, drive it to the drop-off and stop on the yellow square.
    If you get out on the way, the job points you back to the car. Wreck
    it and the job is lost. Any other car doesn't count.
  - PACKAGE: pick it up and drop it off, on foot or in a car.
  - TAXI: pick up the fare and drop them off. You need a car.
  Run out of time and the job fails (cred -5); you can take it again from
  the same phone.
- **Cash (£) and cred.** Jobs pay cash and cred. Ranks go ROOKIE, DRIVER,
  HOOD, FIXER, BIGSHOT, BOSS, as your cred goes up.
- **Car damage.** Hitting walls, trees, the sea wall or other cars at speed
  damages your car; glancing scrapes do a little. The four green blocks show
  how much is left. A wrecked car is gone: you lose a heart and 10 cred.
  Each parked car keeps its own damage.
- **Garages** (the striped bays by the road). Stop in one in a car: £100
  for a repair and a respray (new colour; it will lose the cops once there
  are cops).
- **Health and lives.** 4 hearts, coming back one every 15 seconds. Lose
  them all and you're WASTED: a life and £100 gone, back at the police
  station. 3 lives, then it's game over and a fresh start.
- The status panel now shows £, rank, hearts and lives on the top row, and
  the job (or a message) on the bottom row. It's drawn a few characters a
  frame so the scrolling stays smooth.
- Fixed: a parked car could lose a strip when you walked away from it.

## What was new in 0.2

- No more flicker on the player and cars (they looked "under" the map). Only
  the player is redrawn every frame, straight after vsync; parked cars are
  only redrawn when something paints over them, since the hardware scroll
  leaves them in place in screen memory. Frames are about half the work.
- Fixed a gap that could appear in a parked car scrolling in from the bottom.

## What's in this build

- The island city scrolls smoothly in all directions (2-pixel steps sideways,
  1-line steps up and down), with a fixed status panel at the bottom.
- You start on foot outside the police station. Walking works like the car,
  as in the original GTA:
  - Z / X turn you left / right (you can turn on the spot)
  - : runs forward, / steps back
- RETURN next to a parked car gets you in. RETURN when you've (nearly)
  stopped gets you out at the side, and the car stays parked there.
- In a car: Z / X steer, : accelerates, / brakes then reverses; it rolls on
  when you let go.
- Parked cars: one on the road by the start, and one in each car park.
- On a cash machine (on foot): D pays in, W takes out £100.
- SPACE: handbrake (in a car). S: sound off/on. T: hook or let go (in the tow truck).
- The camera has a dead zone, so you can manoeuvre without the screen moving.

## Putting it into the Beeb

Since 0.14 Vice87 is three 16K images, so it needs **three sideways RAM
banks**: VICE87 (bank A: the ROM header, engine, map and graphics), VICE87B
(bank B: the game logic, police, traffic, panel and job data) and VICE87C
(bank C: the tow truck, the taxi and abandoned cars, with plenty of room
for more). B and C have no ROM header, so the MOS ignores them and they
don't show in `*HELP` (SideAid lists them as empty RAM banks); VICE87 finds
them when the game starts. If it can't, it says so and goes back to BASIC.

**From tape (UEF):** `VICE87-dev.uef`. On a disc/MMFS machine type `*TAPE`
first, then `CHAIN ""`. It loads a small loader, then VICEROM, VICEROB and
VICEROC, and copies each into a free sideways RAM bank (reusing banks that
already hold them). No BREAK needed. Then type `*VICE87`.

**From MMFS:** `VICE87.ssd` has a !BOOT that does the same (SHIFT-BREAK).
Or by hand, with any three free banks, e.g. `*SRLOAD VICE87 8000 5`,
`*SRLOAD VICE87B 8000 6` and `*SRLOAD VICE87C 8000 7`, then BREAK, then
`*VICE87`. (The files are in the .ssd, or use VICE87.rom/VICE87B.rom/
VICE87C.rom.)

**EPROM:** `VICE87-27C512.rom` and `VICE87B-27C512.rom` are each 16K image
four times over for 27C512 / W27C512 chips. Bank C still has to go in
sideways RAM (or a third EPROM: VICE87C.rom).

It never takes over the machine: at BREAK or power-on it hands straight over
to BASIC, so you leave the game with BREAK.

## Memory

| Where | What |
|---|---|
| &8000-&BFFF | bank A (VICE87): about 14.1K used, 1.9K free. Bank B (VICE87B): about 6.6K used, 9.4K free |
| &00-&8D | zero page (the language's area) |
| &0400 | 2 bytes: set by *GTA87 so the language entry knows it was asked for |
| &0540-&05DF | MOD 7 / DIV 7 tables |
| &0600, &0A00 | screen row address tables (not &0B00: that's the function keys) |
| &0700-&07E0 | vsync event and timer-interrupt code, copied from the ROM |
| &0900 | sprite mask table |
| &0C00 | per-character-row tables |
| &1700-&2FFF | bottom of the screen: black row, panel (&1980-&1E7F), black rows |
| &0C80 | cross-bank call code (bank numbers, farA/farB, fetchb), copied from bank A |
| &0440-&047F | a sprite fetched from bank B (wrecks) |
| &0E00-&0EEF, &1500-&16CF | object table: 24 slots (player, parked cars, police, crew, traffic, people), the police and traffic arrays, sprite bookkeeping |
| &0F00-&0FDF | game state: cash, cred, hearts, job, panel buffers |
| &1000-&103F | scrolling work space (tile pointers, rows still to draw) |
| &1040-&109F | police drivers' keys and state, bank balance, heist crew, random numbers |
| &10A0-&16FF | free for the game to grow into |
| &3000-&7FFF | MODE 2 playfield, a 20K ring the hardware scrolls through |

## Building

`python3 build87.py` makes out/GTA87.rom, out/GTA87-27C512.rom and
out/GTA87-dev.uef. Source is BeebAsm syntax: gta87.6502 includes the scroll
engine (seg_engine.6502), physics (seg_drive / seg_phys), the city map
(city.6502), the parked cars (parked87.6502) and the generated graphics
(gfx87.6502, from gen87.py / carrot.py / gen_data.py). The vsync and timer
handlers are assembled at &0700 and stored in the ROM at `hstore`
(build87.py copies them in; with BeebAsm use COPYBLOCK).

Tests (my 6502 emulator, tools/beeb.py, with a line-by-line 6845 model in
tools/crtc.py): t87.py (harness), tplay.py (walk, get in, drive, get out),
ttime.py (frame timing and 312-line frames), tldr.py (tape loader),
tsoak.py (random play).
