"""Sant Antoni '87, designed on the original game's grid: a block every 7
squares, roads two squares wide on the lines between them (MOD 7 = 0, 1),
pavement round each block (MOD 7 = 2, 6) - so the traffic, the people walking,
the police and the phone boxes all work as they did in the first city.  The
real town's landmarks sit in roughly their real places; farmland and fincas
to the north.  -> tiles_design.json"""
import json
BW, BH = 15, 16                          # blocks across and down
W, H = BW * 7, BH * 7
# classes: 0-12 as the trace; 13+ designed; 22-25 the road with its centre line
SEA, SAND, ROAD, LANE, TRACK, BLDG, TOWN, FIELD, WOOD, ROCK, QUAY, POOL, PATH = range(13)
PALM, LIGHT, SHOP, ONEN, ONEE, ONES, ONEW, POLICE, HOSP = range(13, 22)
RV0, RV1, RH0, RH1 = range(22, 26)
ALMOND, OLIVE0, OLIVE1, OLIVE2, OLIVE3, WSROOF, WSDOOR = range(26, 33)   # (the map editor's country brushes, 8 Dec)
FINCA = 33                                # a finca's white-walled module with its terracotta roof (test 23)
# the blocks (one letter each):
#  W sea   F farmland   f a finca   U the finca with the old bus   V villas
#  B buildings   b buildings with a shop   C a cafe on the sunset strip   P a park
#  G the church square   X the Policia Local   H the Centre de Salut   T the bus station
#  E the Egg roundabout   N the market   O the Ajuntament   M Mercadona   L Lidl
#  I warehouses   Z the scrapyard   K a club   A beach   Q the harbour promenade
#  Y the ferry quay   R the private marina   w the West End (an alley through it)
GRID = """WWFFfFFFFFFFFFF
WWFfFFFfFFFFfFF
WWFFFfFFFFFfFFF
WWVVFFFFFFFFFFF
WWCVVBBMBPZBBBB
WWCBBBGXBBBbBII
WWCbBBBBBPBBBII
WWCBBbNBBTEHBBB
WWCBBBBbBBBBBLB
WWCbwwBOBBBBBBB
WWCBwwbBBbBBKKB
WWWQQQQQQYYAKKB
WWWWRRWWWWWWAAK
WWWWRRWWWWWWWAA
WWWWWWWWWWWWWWA
WWWWWWWWWWWWWWW""".split()
assert len(GRID) == BH and all(len(r) == BW for r in GRID)
FARM = 'FfU'
NOROAD = 'QYRAK'                          # no road between these and the sea
def blk(c, r): return GRID[r][c] if 0 <= c < BW and 0 <= r < BH else ('F' if r < 0 and c >= 2 else 'W')
# roads: the line west of block column c (between c-1 and c), at block row r; and the line north of row r
def vseg(c, r):                          # the road down x = 7c, 7c+1, beside block row r
    a, b = blk(c - 1, r), blk(c, r)
    if c == 7 and r in (12, 13, 14): return 'road'          # the long pier
    if a == 'W' and b == 'W': return None
    if 'W' in (a, b) and (a in NOROAD or b in NOROAD or a == 'W' and b in FARM or b == 'W' and a in FARM): return None
    if a in FARM and b in FARM: return 'track' if c in (5, 10) else None
    if a in 'R' or b in 'R': return None
    return 'road'
def hseg(c, r):                          # the road along y = 7r, 7r+1, above block column c
    a, b = blk(c, r - 1), blk(c, r)
    if a == 'W' and b == 'W': return None
    if 'W' in (a, b) and (a in NOROAD or b in NOROAD or a in FARM or b in FARM): return None
    if a in FARM and b in FARM: return 'track' if r == 2 else None
    if a in 'QY' and b in 'WR': return None
    if 'R' in (a, b): return None
    return 'road'
G = [[SEA] * W for _ in range(H)]
def put(x, y, c):
    if 0 <= x < W and 0 <= y < H: G[y][x] = c
def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1): put(x, y, c)
# the roads, with the centre line (and junctions, plain)
for r in range(BH + 1):
    for c in range(BW + 1):
        v = vseg(c, r) if r < BH else None
        h = hseg(c, r) if c < BW else None
        for dy in range(2, 7):
            for dx in (0, 1):
                if v: put(7 * c + dx, 7 * r + dy, (RV0, RV1)[dx] if v == 'road' else TRACK)
        for dx in range(2, 7):
            for dy in (0, 1):
                if h: put(7 * c + dx, 7 * r + dy, (RH0, RH1)[dy] if h == 'road' else TRACK)
        arms = [vseg(c, r) if r < BH else None, vseg(c, r - 1) if r > 0 else None,
                hseg(c, r) if c < BW else None, hseg(c - 1, r) if c > 0 else None]
        if any(arms):
            j = ROAD if 'road' in arms else TRACK
            rect(7 * c, 7 * r, 7 * c + 2, 7 * r + 2, j)
# the north road out to Cala Salada: the track up column 5 to the top
rect(35, 0, 37, 2, TRACK)
# the blocks
def block(c, r, t):
    x0, y0 = 7 * c + 2, 7 * r + 2
    def at(i, j, k): put(x0 + i, y0 + j, k)
    def ring(k):
        for i in range(5):
            for j in range(5):
                if i in (0, 4) or j in (0, 4): at(i, j, k)
    def inner(k):
        for i in range(1, 4):
            for j in range(1, 4): at(i, j, k)
    seed = (c * 7 + r * 13) % 5
    if t == 'W': return
    if t in 'BbwN':
        ring(TOWN); inner(BLDG)
        if t == 'B':                      # a little variety: a hotel pool, a courtyard, a corner bar
            if seed == 1: at(2, 2, POOL)
            elif seed == 2: at(2, 2, PATH); at(2, 3, PATH)
            elif seed == 3: at(3, 3, SHOP)
        if t == 'b': at(1 + seed % 3, 3, SHOP)
        if t == 'N': inner(SHOP); at(2, 2, PATH)
        if t == 'w':                      # an alley through the West End block
            for j in range(5): at(2, j, ONEN if c % 2 else ONES)
        return
    if t == 'C':                          # the sunset strip: a cafe and palms, the rocks below
        ring(TOWN); inner(BLDG); at(1, 3, SHOP)
        for j in (0, 4): at(0, j, PALM)
        rect(x0 - 3, y0 - 2, x0 - 2, y0 + 5, ROCK)
        return
    if t == 'V':
        ring(FIELD); inner(FIELD); at(1, 1, BLDG); at(2, 1, BLDG); at(3, 3, POOL); at(1, 3, WOOD)
        return
    if t == 'P':
        ring(TOWN); inner(FIELD); at(1, 1, WOOD); at(3, 2, WOOD); at(2, 3, WOOD)
        return
    if t == 'G':                          # the church on its square
        ring(TOWN); inner(PATH); at(2, 1, BLDG); at(2, 2, BLDG); at(1, 1, PALM); at(3, 1, PALM)
        return
    if t == 'X':
        ring(TOWN); inner(BLDG); at(2, 2, POLICE); at(1, 2, POLICE)
        return
    if t == 'H':
        ring(TOWN); inner(BLDG); at(2, 2, HOSP); at(3, 2, HOSP)
        return
    if t == 'T':                          # the bus station: an open yard
        ring(TOWN); inner(PATH); at(1, 1, BLDG); at(2, 1, BLDG); at(3, 1, SHOP)
        return
    if t == 'E':                          # the Egg: a round of road, empty in 1987
        for i in range(5):
            for j in range(5): at(i, j, ROAD)
        inner(FIELD)
        return
    if t == 'O':                          # the Ajuntament: palms out front
        ring(TOWN); inner(BLDG); at(2, 3, SHOP); at(0, 4, PALM); at(4, 4, PALM)
        return
    if t in 'ML':                         # supermarkets: the shop along the front, a car park
        ring(TOWN); inner(BLDG)
        for i in range(1, 4): at(i, 3, SHOP)
        return
    if t == 'I':
        ring(TRACK); inner(BLDG)
        return
    if t == 'Z':
        ring(TRACK); inner(TRACK); at(1, 1, ROCK); at(3, 2, ROCK); at(2, 3, ROCK)
        return
    if t == 'K':                          # a club: a big block, its doors on the street
        ring(TOWN); inner(BLDG); at(2, 1, SHOP)
        return
    if t == 'A':                          # S'Arenal beach, the sea round its south-west side
        for i in range(5):
            for j in range(5): at(i, j, SAND if i - j > -2 else SEA)
        return
    if t == 'Q':                          # the harbour promenade: palms, the quay edge, the sea
        ring(TOWN); inner(PATH)
        for i in range(5): at(i, 4, QUAY)
        for i in (0, 2, 4): at(i, 2, PALM)
        return
    if t == 'Y':                          # the ferry quay: the terminal, then the quay
        for i in range(5):
            for j in range(5): at(i, j, QUAY)
        at(1, 1, BLDG); at(2, 1, BLDG); at(3, 1, SHOP)
        return
    if t == 'R':                          # the private marina: pontoons
        for j in (1, 3):
            for i in range(4): at(i, j, QUAY)
        for j in range(5): at(4, j, QUAY)
        return
    if t in FARM:                         # open ploughed fields, or an orchard of olives and almonds
        orchard = t == 'F' and (c + r) % 3 == 0
        for j in range(5):
            for i in range(5): at(i, j, WOOD if (orchard and i % 2 == 0 and j % 2 == 0) else FIELD)
        if t in 'fU':                     # a couple of trees by the farmhouse
            at(0, 4, WOOD); at(4, 4, WOOD)
        if t in 'fU':                     # the farmhouse, its yard and a well
            at(1, 1, BLDG); at(2, 1, BLDG); at(1, 2, BLDG); at(2, 2, SAND); at(3, 2, SAND); at(3, 1, POOL if t == 'f' else SAND)
        if t == 'U':                      # the old bus, a wreck in the yard (a picture of its own later)
            at(2, 3, TRACK); at(3, 3, TRACK)
        return
    raise ValueError(t)
for r in range(BH):
    for c in range(BW): block(c, r, GRID[r][c])
# the lines between blocks with no road on them: the land either side carries on across
for y in range(H):
    for x in range(W):
        if G[y][x] != SEA or (x % 7 >= 2 and y % 7 >= 2): continue
        c, r = x // 7, y // 7
        near = {blk(c, r)}
        if x % 7 < 2: near.add(blk(c - 1, r))
        if y % 7 < 2: near.add(blk(c, r - 1))
        if x % 7 < 2 and y % 7 < 2: near.add(blk(c - 1, r - 1))
        if 'W' in near or 'R' in near: continue
        G[y][x] = FIELD if near <= set(FARM + 'V') else TOWN
# the sea's edges: rocks along the sunset strip and the north coast, sand in Cala Gracio
for y in range(H):
    for x in range(W - 1):
        if G[y][x] == SEA and G[y][x + 1] in (FIELD, WOOD, BLDG, POOL, SAND, TRACK) and y < 28: put(x, y, ROCK)
rect(9, 3, 14, 6, SAND); rect(11, 6, 14, 8, SAND)            # Cala Gracio
put(13, 14, QUAY); put(13, 15, QUAY)                        # the little pier at the farm track's end
# the private marina's jetties (Dafydd, test 24): each spine joined up across
# the street between the two rows of pontoons, and onto the road at the top
for x in (34, 41):
    for y in (84, 85, 91, 92): put(x, y, QUAY)
# the long pier: quay either side of its road, the light at the end
for y in range(84, 104): put(48, y, QUAY); put(51, y, QUAY)
rect(48, 104, 52, 106, QUAY); put(49, 104, LIGHT); put(50, 104, LIGHT)
rect(49, 98, 51, 104, RV0); rect(50, 98, 51, 104, RV1)

def ring_left(b, c): return (b * 7 + 2, c * 7 + 4)
# the west harbour wall (Dafydd's edits, 7 Dec): a road along it from the
# promenade, a footpath beside it, and the old lighthouse on its platform at
# the end - cars stop where the road ends (CARSTOP); on foot or a motorbike
# to the light
WALLEDITS = """R 77 12 1 rock
R 77 13 1 road
R 78 12 1 rock
R 78 13 1 road
R 79 12 1 rock
R 79 13 2 town
R 79 15 2 road
R 79 17 6 quay
R 80 12 1 rock
R 80 13 2 town
R 80 15 2 road
R 80 17 6 quay
R 81 12 1 rock
R 81 13 2 town
R 81 15 2 road
R 82 12 1 rock
R 82 13 2 town
R 82 15 2 road
R 83 12 1 rock
R 83 13 2 town
R 83 15 2 road
R 84 11 1 rock
R 84 12 3 town
R 84 15 2 road"""
for y in range(85, 100): WALLEDITS += "\nR %d 11 1 rock\nR %d 12 2 town\nR %d 14 3 road" % (y, y, y)
WALLEDITS += """
R 100 9 3 rock
R 100 12 2 quay
R 100 14 2 rock
R 100 16 1 rock
R 101 9 1 rock
R 101 10 5 quay
R 101 15 1 rock
R 102 9 1 rock
R 102 10 1 quay
R 102 11 3 bldg
R 102 14 1 quay
R 102 15 1 rock
R 103 9 1 rock
R 103 10 1 quay
R 103 11 1 bldg
R 103 12 1 light
R 103 13 1 bldg
R 103 14 1 quay
R 103 15 1 rock
R 104 9 1 rock
R 104 10 1 quay
R 104 11 3 bldg
R 104 14 1 quay
R 104 15 1 rock
R 105 9 1 rock
R 105 10 5 quay
R 105 15 1 rock
R 106 9 7 rock"""
EDCLS = dict(rock=ROCK, road=ROAD, town=TOWN, quay=QUAY, bldg=BLDG, light=LIGHT)
for ln in WALLEDITS.split('\n'):
    _, y, x, n, c = ln.split()
    for k in range(int(n)): G[int(y)][int(x) + k] = EDCLS[c]
# the wall road: two proper lanes all the way down (all junction squares, the
# traffic wandered round in circles at its dead end); the third strip beside
# them is pavement, along with the footpath
for _y in range(79, 100):
    G[_y][15] = RV0; G[_y][16] = RV1
    if _y >= 85: G[_y][14] = TOWN
CARSTOP = (9, 100, 16, 106)            # x0, y0, x1, y1: no vehicles on the lighthouse platform
PATHSTOP = (12, 79, 13, 98)            # ... nor on the footpath along the wall (pedestrians only; its last square, by the road end, is the LIGHTHSE drop)

def ring_top(b, c): return (b * 7 + 4, c * 7 + 2)
def ring_right(b, c): return (b * 7 + 6, c * 7 + 4)
PLACES = {'DOCKS': ring_top(9, 11), 'WAREHSE': ring_left(13, 5), 'MARKET': ring_top(6, 7), 'STATION': ring_left(9, 7),
          'LIGHTHSE': (13, 99), 'MANSION': ring_top(3, 3), 'CHURCH': ring_left(6, 5), 'HOSPITAL': ring_left(11, 7),
          'CASINO': ring_left(2, 8), 'PIER': (50, 101), 'HOTEL': ring_top(3, 10), 'BANK': ring_left(8, 8),
          'FINCA': (54, 13), 'FACTORY': ring_top(14, 5), 'JEWELLER': ring_top(6, 10),
          'PRISON': ring_left(7, 5), 'SCRAPYRD': ring_left(10, 4)}
PHONES = [ring_top(4, 5), ring_top(10, 4), ring_top(3, 8), ring_top(8, 9), ring_top(10, 9)]
GARAGES = [ring_right(5, 6), ring_right(10, 8), ring_right(4, 9)]
ATMS = [ring_right(8, 5), ring_right(3, 7), ring_right(9, 9), ring_right(5, 8)]
LOCKUPS = [ring_right(4, 7), ring_right(10, 10)]
CRUSHERS = [ring_right(10, 4)]   # (phones, garages and so on: all left of column 80)
LABELS = [(48, 39, 'Esglesia'), (55, 39, 'Policia Local'), (55, 67, 'Ajuntament'), (48, 53, 'Mercat'),
          (76, 53, 'The Egg'), (83, 53, 'Centre de Salut'), (69, 53, 'Bus station'), (55, 32, 'Mercadona'),
          (97, 60, 'Lidl'), (16, 60, 'Cafe del Mar'), (90, 74, "Glory's"), (97, 81, 'Es Paraiso'),
          (50, 105, 'Lighthouse'), (14, 103, 'Lighthouse'), (34, 88, 'Private marina'), (69, 81, 'Ferry'), (11, 4, 'Cala Gracio'),
          (34, 1, 'To Cala Salada'), (104, 51, 'To Ibiza'), (34, 67, 'West End'), (38, 66, "Mariano's"), (69, 32, 'Parc'),
          (85, 88, "S'Arenal"), (25, 11, 'Old bus'), (73, 32, 'Scrapyard'), (99, 36, 'Warehouses')]
ZONES = [(x, y) for y in range(84, 98) for x in range(28, 42) if G[y][x] != SEA]
START = (67, 82)                         # on the ferry quay, just off the boat
BAR = (38, 65)                           # Mariano's bar on the West End: the first sale
POLICEPT = PLACES['PRISON']
PARKED = [(36, 77, 'TAXICOL'), (24, 77, 1), (63, 81, 0), (79, 50, 'AMBCOL'), (14, 45, 'BIKECOL'), (56, 64, 'BIKECOL'), (42, 30, 0), (63, 36, 1),
          (70, 22, 2), (91, 43, 0), (98, 62, 1), (28, 57, 2), (49, 70, 0), (84, 78, 1), (91, 70, 2),
          (72, 32, 'TOWCOL'), (97, 36, 'LORRYCOL')]      # (the tow truck at the scrapyard, the lorry at the warehouses: 33.9)

if __name__ == '__main__':
    ROADS = (ROAD, LANE, TRACK, ONEN, ONEE, ONES, ONEW, RV0, RV1, RH0, RH1)
    DRIVE = ROADS + (TOWN, PATH, QUAY, SAND, FIELD)
    seen = set(); todo = [START]
    while todo:
        p = todo.pop()
        if p in seen or not (0 <= p[0] < W and 0 <= p[1] < H) or G[p[1]][p[0]] not in DRIVE: continue
        seen.add(p); todo += [(p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)]
    allr = {(x, y) for y in range(H) for x in range(W) if G[y][x] in ROADS}
    print('road squares', len(allr), 'cut off', sorted(allr - seen)[:12])
    for n, p in list(PLACES.items()) + [('start', START)]:
        assert p in seen, (n, p, G[p[1]][p[0]])
    for p in PHONES + GARAGES + ATMS + LOCKUPS + CRUSHERS:
        assert G[p[1]][p[0]] in (TOWN, TRACK, FIELD) and p[0] < 80, (p, G[p[1]][p[0]])
    # parked vehicles: off the road, on a kerb, yard or quay square next to it,
    # lined up with the road (heading 0 E, 4 S, 8 W, 12 N)
    over = set(PHONES + GARAGES + ATMS + LOCKUPS + CRUSHERS) | {BAR, START}
    spots = []
    for (x, y) in seen:
        if G[y][x] not in (TOWN, PATH, QUAY) or (x, y) in over: continue
        for dx, dy, hd in ((1, 0, 12), (-1, 0, 4), (0, 1, 0), (0, -1, 8)):
            if (x + dx, y + dy) in allr & seen and G[y + dy][x + dx] != TRACK:
                spots.append((x, y, hd)); break
    taken = set(); park = []
    for x0, y0, c in PARKED:
        best = min(((x - x0) ** 2 + (y - y0) ** 2 - (3 if G[y][x] in (PATH, QUAY) else 0), x, y, hd) for (x, y, hd) in spots
                   if (x, y) not in taken and abs(x - START[0]) + abs(y - START[1]) > 1
                   and not any((x + dx, y + dy) in taken for dx in (-2, -1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2)))
        taken.add(best[1:3]); park.append((best[1], best[2], c, best[3]))
    # boats moored in the water: the long pier's end, the west wall, the marina
    park += [(52, 99, 'BOATCOL', 12), (47, 95, 'BOATCOL', 4), (17, 90, 'BOATCOL', 12), (33, 92, 'BOATCOL', 0), (12, 15, 'BOATCOL', 8)]
    # old wrecks rusting about the fincas' land (not drivable; the tow truck can take them)
    import random as _r
    _r.seed(87)
    fincas = [(c, r) for r, row in enumerate(GRID) for c, t in enumerate(row) if t in 'fU']
    for c, r in fincas[:8]:
        x0, y0 = c * 7 + 2, r * 7 + 2
        cand = [(x, y) for y in range(y0 - 1, y0 + 6) for x in range(x0 - 1, x0 + 6)
                if 0 <= x < W and 0 <= y < H and G[y][x] == FIELD and (x, y) not in taken
                and not any((x + dx, y + dy) in taken for dx in (-1, 0, 1) for dy in (-1, 0, 1))]
        if cand:
            x, y = _r.choice(cand); taken.add((x, y)); park.append((x, y, 'WRECKCOL', _r.choice((0, 4, 8, 12))))
    # ---------------------------------------------------------------------
    # the north (Dafydd, 8 Dec): 77 rows above the town's farmland, from the
    # draft (north_base.json) with his edits from the map editor
    # (north_edits.txt, in the whole map's rows).  The road runs on down the
    # right (x 98-99) into the town; Cala Salada at the top, the last stretch
    # to its beach no cars (BEACHSTOP); Pepe's finca up its own track; Cala
    # Gracio further down the coast, by the track or by boat.  Everything
    # above moves down NORTH rows.
    # ---------------------------------------------------------------------
    NORTH = 77
    nb = json.load(open('north_base.json'))
    assert len(nb) == NORTH and all(len(r) == W for r in nb)
    G2 = nb + [r[:] for r in G]
    for y in range(28):                       # the road on down through the old farmland
        G2[NORTH + y][98] = ROAD if y in (14, 15) else RV0
        G2[NORTH + y][99] = ROAD if y in (14, 15) else RV1
    ECODE = dict(sea=SEA, sand=SAND, road=ROAD, track=TRACK, bldg=BLDG, town=TOWN, field=FIELD, wood=WOOD, rock=ROCK, quay=QUAY, path=PATH,
                 almond=ALMOND, olive0=OLIVE0, olive1=OLIVE1, olive2=OLIVE2, olive3=OLIVE3, wsroof=WSROOF, wsdoor=WSDOOR)
    # (the map editor's edits on the whole map: north_edits.txt, then any later
    # ones in map_edits.txt - tiles (R), broken cars added (C) or taken away (X))
    carsadd, carsdel, zn = [], set(), set()
    import os as _os
    for fn in ('north_edits.txt', 'map_edits.txt'):
        if not _os.path.exists(fn): continue
        for ln in open(fn):
            p = ln.split()
            if p and p[0] == 'R' and p[4] in ECODE:
                y, x, n, c = int(p[1]), int(p[2]), int(p[3]), p[4]
                for k in range(n): G2[y][x + k] = ECODE[c]
            elif p and p[0] == 'Z' and int(p[1]) < NORTH:     # (restricted in the north: the roads off the top - closed to cars)
                zn.update((int(p[2]) + k, int(p[1])) for k in range(int(p[3])))
            elif p and p[0] == 'C': carsadd.append((int(p[1]), int(p[2])))
            elif p and p[0] == 'X': carsdel.add((int(p[1]), int(p[2])))
    def sh(p): return (p[0], p[1] + NORTH)
    PLACES = {k: sh(p) for k, p in PLACES.items()}
    PHONES, GARAGES, ATMS, LOCKUPS, CRUSHERS = ([sh(p) for p in l] for l in (PHONES, GARAGES, ATMS, LOCKUPS, CRUSHERS))
    LABELS = [(x, y + NORTH, s) for (x, y, s) in LABELS if s not in ('Cala Gracio', 'Old bus', 'To Cala Salada')]
    LABELS += [(35, 6, 'Cala Salada'), (20, 65, 'Cala Gracio'), (42, 9, 'Bar'), (26, 65, 'Bar'), (9, 26, 'Punta Galera'), (64, 38, "Pepe's finca")]
    ZONES = [sh(p) for p in ZONES]
    START, BAR, POLICEPT = sh(START), sh(BAR), sh(POLICEPT)
    CARSTOP = (CARSTOP[0], CARSTOP[1] + NORTH, CARSTOP[2], CARSTOP[3] + NORTH)
    PATHSTOP = (PATHSTOP[0], PATHSTOP[1] + NORTH, PATHSTOP[2], PATHSTOP[3] + NORTH)
    BEACHSTOP = (30, 5, 40, 10)               # Cala Salada: the beach and the last of the track down to it
    # the restricted squares in the north, as rectangles no vehicle (but a motorbike) goes into
    NOCARS = []
    while zn:
        grp, todo = set(), [min(zn)]
        while todo:
            p = todo.pop()
            if p in zn and p not in grp:
                grp.add(p); todo += [(p[0] + dx, p[1] + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
        zn -= grp
        NOCARS.append((min(p[0] for p in grp), min(p[1] for p in grp), max(p[0] for p in grp), max(p[1] for p in grp)))
    park = [(x, y + NORTH, c, hd) for (x, y, c, hd) in park]
    park = [e for e in park if not (e[2] == 'WRECKCOL' and (e[0], e[1]) in carsdel)]
    park += [(x, y, 'WRECKCOL', 0) for (x, y) in carsadd]
    G, H = G2, len(G2)
    # (33.11) beach bars at the two calas, as there are: a little building with
    # its bar front and a terrace (the terrace keeps it from being a finca)
    for x in (23, 24, 25): G[65][x] = BLDG             # Cala Gracio: above the sand, facing the track
    G[66][23] = TOWN; G[66][24] = SHOP; G[66][25] = TOWN
    for y in (8, 9):                                   # Cala Salada: beside the track down to the beach
        G[y][40] = BLDG; G[y][41] = TOWN
    G[8][39] = TOWN; G[9][39] = SHOP
    # the fincas (Dafydd, 8 Dec): out in the country a building's modules
    # have red terracotta roofs - any building square with farmland or trees
    # beside it and no town pavement, path or quay
    COUNTRY = {FIELD, WOOD, ALMOND, OLIVE0, OLIVE1, OLIVE2, OLIVE3}
    fin = []
    for y in range(H):
        for x in range(W):
            if G[y][x] != BLDG: continue
            nb = [G[y + dy][x + dx] for dx in (-1, 0, 1) for dy in (-1, 0, 1) if 0 <= x + dx < W and 0 <= y + dy < H]
            if any(t in COUNTRY for t in nb) and not any(t in (TOWN, PATH, QUAY) for t in nb): fin.append((x, y))
    for x, y in fin: G[y][x] = FINCA
    seen = set(); todo = [START]
    while todo:
        p = todo.pop()
        if p in seen or not (0 <= p[0] < W and 0 <= p[1] < H) or G[p[1]][p[0]] not in DRIVE: continue
        seen.add(p); todo += [(p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)]
    for p in ((36, 9), (64, 36), (21, 65)):   # Cala Salada's track, Pepe's finca, Cala Gracio
        assert p in seen, ('the north: cut off', p, G[p[1]][p[0]])
    json.dump(dict(w=W, h=H, t=G, north=NORTH, places=PLACES, labels=LABELS, zones=ZONES, start=START, bar=BAR, carstop=CARSTOP, pathstop=PATHSTOP,
                   beachstop=BEACHSTOP, nocars=NOCARS, police=POLICEPT,
                   parked=park, phones=PHONES, garages=GARAGES, atms=ATMS, lockups=LOCKUPS, crushers=CRUSHERS),
              open('tiles_design.json', 'w'))
    ch = '~sRrt#.,w^q~_PLSnesw@H|:=-aOOOOWDF'
    for y in range(H): print(''.join(ch[v] for v in G[y]))
