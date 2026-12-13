"""Graphics for GTA87: map tiles, cars (16 headings x 3 colours) and the
player on foot (16 headings x 2 walking frames).  Every sprite is 8 MODE 2
pixels x 16 rows, 64 bytes, stored row by row (4 bytes a row).

Sprites are worked out from exact outlines in square units (1 unit = one
pixel row; a MODE 2 pixel is 2 units wide), so they keep their size and
shape at every heading.  Heading 0 = right, 4 = down, 8 = left, 12 = up."""
import math, os
import gen_data as G
import carrot

CAR_COLOURS = ['r', 'y', 'c', 'b']     # 0 red, 1 yellow, 2 cyan, 3 blue: the police


def man_part(u, v, frame, feet='b', head='y'):
    """the player seen from above, facing +u.  frame 0/1: which foot is ahead"""
    # head
    if (u - 0.3) ** 2 + v ** 2 <= 1.5 ** 2:
        return head
    # shoulders / body
    if (u / 2.2) ** 2 + (v / 4.2) ** 2 <= 1.0:
        return 'X'
    # feet, stepping
    step = 1 if frame == 0 else -1
    if 0.8 <= abs(v) <= 2.6:
        side = 1 if v > 0 else -1
        ahead = step * side
        if ahead > 0 and 1.6 <= u <= 4.2:
            return feet
        if ahead < 0 and -4.2 <= u <= -1.6:
            return feet
    return '.'


def man_frame(h, frame, shirt='w', feet='b', head='y'):
    a = h * 2 * math.pi / 16
    ca, sa = math.cos(a), math.sin(a)
    rows = []
    for r in range(16):
        row = ''
        for c in range(8):
            x = c * 2 - 8.0
            y = r - 8.0
            u = x * ca + y * sa
            v = -x * sa + y * ca
            row += man_part(u, v, frame, feet, head)
        rows.append(row.replace('X', shirt))
    return rows


def sprite_bytes(rows):
    out = []
    for row in rows:
        out += [G.pair(G.COL[row[i]], G.COL[row[i + 1]]) for i in range(0, 8, 2)]
    return out


def lines_for(label, data):
    L = ['.' + label]
    for k in range(0, len(data), 16):
        L.append('EQUB ' + ','.join('&%02X' % v for v in data[k:k + 16]))
    return L


# Sant Antoni: things dropped on the ground (bank D, after the tractor; the
# object's heading picks the picture: 1 drugs, 2 stolen goods, 3 crowbar,
# 4 bus part, 5 parcel, 6 cash envelope)
ITEMPICS = [
    ["........"] * 16,
    ["........"] * 5 + ["...ww...", "..wwww..", ".wwwwww.", ".wwwwww.", ".wwwwww.", "..wwww.."] + ["........"] * 5,
    ["........"] * 4 + ["kkkkkkkk", "kyyyyyyk", "kyrrrryk", "kyrrrryk", "kyyyyyyk", "kyrrrryk", "kyyyyyyk", "kkkkkkkk"] + ["........"] * 4,
    ["........"] * 3 + [".....rr.", ".....r..", "....r...", "....r...", "...r....", "...r....", "..r.....", "..r.....", ".r......", "rr......"] + ["........"] * 3,
    ["........"] * 4 + ["..kkkk..", ".kkkkkk.", "kkwwwwkk", "kkwkkwkk", "kkwkkwkk", "kkwwwwkk", ".kkkkkk.", "..kkkk.."] + ["........"] * 4,
    ["........"] * 4 + ["rrrrrrrr", "rrryyrrr", "rrryyrrr", "yyyyyyyy", "yyyyyyyy", "rrryyrrr", "rrryyrrr", "rrrrrrrr"] + ["........"] * 4,
    ["........"] * 5 + ["wwwwwwww", "wgwwwwgw", "wwgwwgww", "wwwggwww", "wwwwwwww", "wwwwwwww"] + ["........"] * 5,
    ["........"] * 4 + ["yyyyyyyy", "ycwwccwy", "ywccwwcy", "yyyyyyyy", "ycwwccwy", "ywccwwcy", "yyyyyyyy"] + ["........"] * 5,   # 7 a fish crate
    ["........"] * 4 + [".r....w.", "rrr..www", "kkkkkkkk", "kkkkkkkk", "kkyyyykk", "kkkkkkkk", "kkkkkkkk"] + ["........"] * 5,   # 8 a car battery
    ["........"] * 3 + [".kkk....", "kk.kk...", "k...k...", "kk.kkkk.", ".kkkk.kk", "....k..k", "....kk.k", ".....kkk"] + ["........"] * 5,   # 9 two tyres
    ["........"] * 4 + ["wwwwwwww", "wcwcwcww", "wcwcwcww", "wcwcwcww", "wcwcwcww", "wwwwwwww", "...ww..."] + ["........"] * 5,   # 10 a radiator
    ["........"] * 3 + ["..rrr...", "..r.r...", "rrrrrrr.", "rrwrrrr.", "rrrwrrr.", "rrrrwrr.", "rrrrrrr.", "rrrrrrr."] + ["........"] * 5,   # 11 a fuel can
    ["........"] * 5 + ["..kkkk..", ".k....k.", "k......k", ".k....k.", "..kkkk.."] + ["........"] * 6,   # 12 a fan belt
]


GARAGE = [
    "rrrrrrrr",
    "r......r",
    "r.wwww.r",
    "r......r",
    "r.wwww.r",
    "r......r",
    "r.wwww.r",
    "r......r",
    "r.wwww.r",
    "r......r",
    "r.wwww.r",
    "r......r",
    "ykykykyk",
    "kykykyky",
    "........",
    "........"]

ATM = [
    "........",
    "........",
    "..gggg..",
    "..gwwg..",
    "..gwwg..",
    "..gggg..",
    "..g..g..",
    "..gggg..",
    "..gggg..",
    "..gggg..",
    "..gggg..",
    "..gggg..",
    "........",
    "........",
    "........",
    "........"]


# Vice87's new buildings, where most of the river was
LOCKUP = [   # a row of lock-up garages: doors
    "wwwwwwww",
    "w.....yw",
    "wbbbbbbw",
    "wb.bb.bw",
    "wbbbbbbw",
    "wb.bb.bw",
    "wbbbbbbw",
    "wwwwwwww",
    "wwwwwwww",
    "w.....yw",
    "wbbbbbbw",
    "wb.bb.bw",
    "wbbbbbbw",
    "wb.bb.bw",
    "wbbbbbbw",
    "wwwwwwww"]
SCRAP = [    # the scrapyard: piles of old cars
    "..r..cc.",
    ".rrr.cc.",
    "rr.r..y.",
    "....yyy.",
    ".m..y.yy",
    "mmm.....",
    "m.mm.rr.",
    "....rrrr",
    ".c..r..r",
    "ccc.....",
    "c.cc.ww.",
    ".....w.w",
    "yy..www.",
    "yyy.....",
    "y.y..mm.",
    "....mmmm"]
PRISON = [   # walls and barred windows
    "wwwwwwww",
    "w......w",
    "w.w.w.ww",
    "w.w.w.ww",
    "w.w.w.ww",
    "w......w",
    "wwwwwwww",
    "wwwwwwww",
    "wwwwwwww",
    "w......w",
    "w.w.w.ww",
    "w.w.w.ww",
    "w.w.w.ww",
    "w......w",
    "wwwwwwww",
    "wwwwwwww"]
LOCKDOOR = [ # the lock-up you can drive into: an open door
    "yyyyyyyy",
    "y......y",
    "y......y",
    "y......y",
    "y......y",
    "y......y",
    "y......y",
    "y......y",
    "y......y",
    "y......y",
    "y......y",
    "y......y",
    "ykykykyk",
    "kykykyky",
    "........",
    "........"]
CRUSHER = [  # the car crusher
    "mmmmmmmm",
    "m.w.w.wm",
    "m......m",
    "m.w.w.wm",
    "m......m",
    "m......m",
    "m......m",
    "m......m",
    "m......m",
    "m......m",
    "m.w.w.wm",
    "m......m",
    "m.w.w.wm",
    "mmmmmmmm",
    "........",
    "........"]
HOSP = [     # the hospital: a red H, like the police station's P
    "wwwwwwww",
    "wwwwwwww",
    "wrwwwwrw",
    "wrwwwwrw",
    "wrwwwwrw",
    "wrrrrrrw",
    "wrwwwwrw",
    "wrwwwwrw",
    "wrwwwwrw",
    "wwwwwwww",
    "wwwwwwww",
    "wwwwwwww",
    "rrrrrrrr",
    "wwwwwwww",
    "rrrrrrrr",
    "wwwwwwww"]
# Sant Antoni: three tiles take new pictures (same numbers, so the code is unchanged)
SAND = [   # beach sand (was the lock-ups)
    "yyyyyyyy", "yyywyyyy", "yyyyyyyy", "yyyyyyry", "yyyyyyyy", "ywyyyyyy", "yyyyyyyy", "yyyyywyy",
    "yyyyyyyy", "yyryyyyy", "yyyyyyyy", "yyyyyyyy", "yyyywyyy", "yyyyyyyy", "ryyyyyyy", "yyyyyyyy"]
ROCK = [   # rocky shore and cliffs, red Ibiza earth and dark stone (was the scrapyard)
    "rrkrrrrr", "rrrrkkrr", "krrrrrrr", "rrrrrrkr", "rrrrrrrr", "rkkrrrrr", "rrrrrkrr", "rrrrrrrk",
    "rrkrrrrr", "rrrrrrrr", "rrrrkrrr", "krrrrrrr", "rrrrrrrr", "rrkkrrrr", "rrrrrrkr", "rrrrrrrr"]
TRACK = [  # a dirt track: pale dust with red ruts, plainly not a road (was the warehouses)
    "yyryyyyy", "yyryyyyy", "yyyyyyry", "yyyyyyry", "yryyyyyy", "yryyyyyy", "yyyyyryy", "yyyyyryy",
    "yyryyyyy", "yyryyyyy", "yyyyyyry", "yyyyyyry", "yryyyyyy", "yryyyyyy", "yyyyyryy", "yyyyyryy"]
G.TILES[G.TILE_NAMES.index('T_WAREH')] = TRACK
# Ibiza: the open ground is red earth, not grass - dry weeds and stones on it; trees stand on it too
SOIL = ["rrrrrrrr", "rrrrrrrr", "rrryrrr.", "rrrrrrrr", "rgrrrrrr", "r.rrrrrr", "rrrrrrrr", "rrrrrrrr",
        "rrrrrrrr", "rrrrrryr", "rrrrrrrr", "rrrr.rgr", "rrrrrrrr", "rrrrrrrr", "ryrrrrr.", "rrrrrrrr"]
OLIVE = ["rrrrrrrr", "rr....rr", "r..gg..r", ".gggggg.", ".ggygg..", "gggggyg.", ".gyggggg", ".gggggg.",
         ".ggggyg.", "r.gggg.r", "rr....rr", "rrr..rrr", "rrryyrrr", "rrrr.rrr", "rrrrrrrr", "rrrrrrrr"]
G.TILES[G.TILE_NAMES.index('T_GRASS')] = SOIL
G.TILES[G.TILE_NAMES.index('T_TREE')] = OLIVE
# Sant Antoni landmarks take the three tiles the town never uses (office, house, car park)
PALM = ["..g..g..",".ggggg.g","gggggggg","g.gyggg.",".g.y.g.g","g..y..g.","...y....","w..y.w..","...y....","..y.....","..y...w.","..y.....","w.y.w...","..y.....","..rr..w.","........"]
LIGHT = ["...yy...","..yyyy..","..wwww..","..wwww..","..rrrr..","..wwww..","..wwww..",".rrrrrr.",".wwwwww.",".wwwwww.",".rrrrrr.",".wwwwww.","wwwwwwww","w.w..w.w","........","........"]
SHOP = ["wwwwwwww","ww.wwwww","wwwww.ww","wwwwwwww","bbbbbbbb","byybyyyb","bbbbbbbb","rwrwrwrw","wrwrwrwr","........","cccccccc","c..cc..c","c..cc..c","c..cc..c","cccc.ccc","cccc.ccc"]
G.TILES[G.TILE_NAMES.index('T_OFFICE')] = PALM      # a palm on paving
G.TILES[G.TILE_NAMES.index('T_HOUSE')] = LIGHT      # the harbour light
G.TILES[G.TILE_NAMES.index('T_CARPARK')] = SHOP     # a shop front (supermarkets)
NEWTILES = [SAND, ROCK, PRISON, LOCKDOOR, CRUSHER, HOSP]
NEWNAMES = ['T_LOCKUP', 'T_SCRAP', 'T_PRISON', 'T_LOCKDOOR', 'T_CRUSHER', 'T_HOSP']
# the north (Dafydd's map editor, 8 Dec): an almond tree, the big olive's four
# quarters (top left, top right, bottom left, bottom right), Pepe's workshop
# roof and its doors - the pictures from the editor (newtiles.json)
import json as _json
_NT = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'newtiles.json')))
# (test 32: the workshop roof's picture gives way to the nightclubs' - bank A
#  has no room for another tile; the workshop's roof is a finca's now)
CLUB = ["mmmmmmmm",   # a nightclub's roof from above: magenta, a mirror ball,
        "mYmmmmYm",   # flashing bulbs and a neon strip - nothing else in
        "mmmccmmm",   # town looks like it
        "mmcwwcmm",
        "mcwwwwcm",
        "mmcwwcmm",
        "mmmccmmm",
        "mYmmmmYm",
        "mmmmmmmm",
        "mmRmmRmm",
        "mmmmmmmm",
        "bbbbbbbb",
        "bYbYbYbY",
        "bbbbbbbb",
        "mmmmmmmm",
        "mRmmmmRm"]
NEWTILES += [_NT['almond']] + _NT['olive'] + [CLUB, _NT['wsdoor']]
NEWNAMES += ['T_ALMOND', 'T_OLIVE0', 'T_OLIVE1', 'T_OLIVE2', 'T_OLIVE3', 'T_CLUB', 'T_WSDOOR']
# a finca's module from above (test 23): white walls round a terracotta roof,
# its courses of curved tiles, a shadow below on the red earth
FINCA = ["wwwwwwww",
         "wrrrrrrw",
         "wkrkrkrw",
         "wrrrrrrw",
         "wrkrkrkw",
         "wrrrrrrw",
         "wkrkrkrw",
         "wrrrrrrw",
         "wrkrkrkw",
         "wrrrrrrw",
         "wkrkrkrw",
         "wrrrrrrw",
         "wrkrkrkw",
         "wrrrrrrw",
         "wwwwwwww",
         "kkkkkkkk"]
NEWTILES.append(FINCA); NEWNAMES.append('T_FINCA')

# panel symbols, 8 x 8, drawn in the panel's colours
G_N = ["...##...", "..####..", ".######.", "...##...", "...##...", "...##...", "...##...", "........"]
G_NE = ["..#####.", "....###.", "...####.", "..###.#.", ".###....", "###.....", ".#......", "........"]
def rot(g):   # 90 degrees clockwise
    return [''.join(g[7 - c][r] for c in range(8)) for r in range(8)]
G_E = rot(G_N); G_S = rot(G_E); G_W = rot(G_S)
G_SE = rot(G_NE); G_SW = rot(G_SE); G_NW = rot(G_SW)
G_HERE = ["........", "..####..", ".######.", ".######.", ".######.", "..####..", "........", "........"]
G_HEART = [".##.##..", "#######.", "#######.", "#######.", ".#####..", "..###...", "...#....", "........"]
G_HEART0 = [".##.##..", "#..#..#.", "#.....#.", "#.....#.", ".#...#..", "..#.#...", "...#....", "........"]
G_BLOCK = ["........", "######..", "######..", "######..", "######..", "######..", "######..", "........"]
G_BLOCK0 = ["........", "######..", "#....#..", "#....#..", "#....#..", "#....#..", "######..", "........"]
G_STAR = ["...#....", "...#....", "#######.", ".#####..", "..###...", ".##.##..", "#.....#.", "........"]
G_PTS = ["###.....", "#..#.#..", "#..#.#..", "###.###.", "#....#..", "#....#..", "#.....#.", "........"]   # (33.22) the peseta sign
GLYPHS = [G_N, G_NE, G_E, G_SE, G_S, G_SW, G_W, G_NW, G_HERE, G_HEART, G_HEART0, G_BLOCK, G_BLOCK0, G_STAR, G_PTS]
GLYPH_NAMES = ['GL_N', 'GL_NE', 'GL_E', 'GL_SE', 'GL_S', 'GL_SW', 'GL_W', 'GL_NW', 'GL_HERE',
               'GL_HEART', 'GL_HEART0', 'GL_BLOCK', 'GL_BLOCK0', 'GL_STAR', 'GL_PTS']

def build():
    C = ['\\ Generated by gen87.py - do not edit', '']
    for i, n in enumerate(G.TILE_NAMES + ['T_GARAGE', 'T_ATM'] + NEWNAMES):
        C.append('%s = %d' % (n, i))
    for i, n in enumerate(GLYPH_NAMES):
        C.append('%s = %d' % (n, 128 + i))
    C.append('NCARCOL = %d' % len(CAR_COLOURS))
    C.append('NCIVCOL = 3   \\ colours a car can be resprayed (not the police blue)')
    C.append('COPCOL = 3')
    C.append('TOWCOL = %d   \\ the tow truck (its pictures follow the cars)' % len(CAR_COLOURS))
    C.append('TAXICOL = %d  \\ the taxi (its pictures are in bank B)' % (len(CAR_COLOURS) + 1))
    C.append('AMBCOL = %d   \\ the ambulance (its pictures are in bank C)' % (len(CAR_COLOURS) + 2))
    C.append('BIKECOL = %d  \\ the motorbike (bank C, after the ambulance)' % (len(CAR_COLOURS) + 3))
    C.append('LORRYCOL = %d \\ the lorry\'s cab (bank C)' % (len(CAR_COLOURS) + 4))
    C.append('TRAILCOL = %d \\ its trailer (bank C)' % (len(CAR_COLOURS) + 5))
    C.append('TRACTCOL = %d \\ the tractor (bank D, the vehicle bank: 1K each from DGFX)' % (len(CAR_COLOURS) + 6))
    C.append('DCOL0 = TRACTCOL  \\ the first vehicle in bank D')
    C.append('ITEMCOL = TRACTCOL + 1  \\ things dropped on the ground (bank D; heading = the item)')
    C.append('BOATCOL = TRACTCOL + 2  \\ a motor boat (bank D): drives on the water only')
    C.append('BUSCOL = TRACTCOL + 3  \\ the okupas\' old bus (bank D)')
    open('gfxconst87.6502', 'w').write('\n'.join(C) + '\n')
    Y = ['\\ Generated by gen87.py - do not edit (panel symbols, bank B)', '.glyphs']
    for g in GLYPHS:
        Y.append('    EQUB ' + ','.join('&%02X' % int(row.replace('#', '1').replace('.', '0'), 2) for row in g))
    open('glyphs87.6502', 'w').write('\n'.join(Y) + '\n')
    open('ptsglyph87.6502', 'w').write('\\ Generated by gen87.py - do not edit (the peseta sign, for bank E\'s screens)\n.e_pts EQUB ' + ','.join('&%02X' % int(row.replace('#', '1').replace('.', '0'), 2) for row in G_PTS) + '\n')
    # police officers on foot (bank B, copied to OFFSPR in RAM): blue
    # uniform, white feet; 8 headings (0, 2, ... 14) x 2 frames
    off = []
    for h in range(0, 16, 2):
        for f in (0, 1):
            off += sprite_bytes(man_frame(h, f, shirt='b', feet='w'))
    open('offgfx87.6502', 'w').write('\n'.join(['\\ Generated by gen87.py - do not edit (police officers, bank B)'] + lines_for('offgfx', off)) + '\n')
    L = ['\\ Generated by gen87.py - do not edit', '']
    L.append('')
    L.append('ALIGN 256')
    L.append('\\ cars: colour * 1024 + heading * 64')
    cars = []
    for col in CAR_COLOURS:
        cars += carrot.frames_bytes(col)
    L += lines_for('carspr', cars)
    L.append('\\ the tow truck: "colour" TOWCOL, straight after the cars')
    L += lines_for('towspr', carrot.frames_bytes('y', carrot.towpart))
    L.append('')
    L.append('\\ the player and walkers on foot: ((heading AND 14) + frame) * 64 (8 headings)')
    man = []
    for h in range(0, 16, 2):
        for f in (0, 1):
            man += sprite_bytes(man_frame(h, f))
    L += lines_for('manspr', man)
    L.append('')
    # the map's tiles, after the sprites (Sant Antoni, 8 Dec: 31 of them now -
    # the sprites keep their pages; a tile never crosses a page)
    L.append('ALIGN 64')
    tiles = []
    for t in G.TILES + [GARAGE, ATM] + NEWTILES:
        tiles += G.tile_bytes(t)
    L += lines_for('tiles', tiles)
    L.append('')
    L.append('\\ a burnt-out wreck: (heading DIV 4) * 64')
    wr = []
    for h in (0, 4, 8, 12):
        rows = []
        for r, row in enumerate(carrot.frame(h)):
            out = ''
            for c, ch in enumerate(row):
                if ch == '.': out += '.'
                elif ch == 'w': out += 'ry'[(r + c) % 2]          # what's left of the roof, smouldering
                elif (r * 3 + c) % 5 == 0: out += 'r'             # embers
                else: out += 'k'
            rows.append(out)
        wr += sprite_bytes(rows)
    # someone knocked flat: head to the left (heading 0-7) / right (8-15)
    lie = ['........', '........', '........', '........', '........',
           '..w.....', '.yywwwbb', '.yywwwb.', '..w...bb', '........',
           '........', '........', '........', '........', '........', '........']
    lying = sprite_bytes(lie) + sprite_bytes([r[::-1] for r in lie])
    B = ['\\ Generated by gen87.py - do not edit (graphics kept in bank B at BGFX;',
         '\\ bank A draws them as address - &4000, fetched by fetchb)',
         'ASSERT P% <= BGFX - 128', 'ORG BGFX - 128']
    B += lines_for('lyingspr', lying)
    B.append('ASSERT P% = BGFX')
    B += lines_for('wreckspr', wr)
    B.append('ASSERT P% = &BC00')
    B += lines_for('taxispr', carrot.frames_bytes('k', carrot.taxipart))
    open('bgfx87.6502', 'w').write('\n'.join(B) + '\n')
    Cg = ['\\ Generated by gen87.py - do not edit (graphics kept in bank C at CGFX;',
          '\\ bank A draws them as address + &4000, fetched by fetchb)', 'ORG CGFX']
    Cg += lines_for('ambspr', carrot.frames_bytes('w', carrot.ambpart))
    Cg += lines_for('bikespr', carrot.frames_bytes('r', carrot.bikepart))
    Cg += lines_for('lorryspr', carrot.frames_bytes('b', carrot.lorrypart))
    Cg += lines_for('trailspr', carrot.frames_bytes('r', carrot.trailpart))
    open('cgfx87.6502', 'w').write('\n'.join(Cg) + '\n')
    # bank D: the vehicle bank (Sant Antoni) - 1K a vehicle from DGFX
    Dg = ['\\ Generated by gen87.py - do not edit (vehicle pictures kept in bank D at DGFX;',
          '\\ bank A draws them as address + &4000 (&C1-&DF pages), fetched by fetchb)', 'ORG DGFX']
    Dg += lines_for('tractspr', carrot.frames_bytes('g', carrot.tractpart))
    Dg += lines_for('itemspr', [v for p in ITEMPICS + [ITEMPICS[0]] * (16 - len(ITEMPICS)) for v in sprite_bytes(p)])
    Dg += lines_for('boatspr', carrot.frames_bytes('w', carrot.boatpart))
    Dg += lines_for('busspr', carrot.frames_bytes('m', carrot.buspart))
    open('dgfx87.6502', 'w').write('\n'.join(Dg) + '\n')
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    open('gfx87.6502', 'w').write(build())
    from PIL import Image
    PAL = {'.': (40, 40, 40), 'k': (0, 0, 0), 'w': (255, 255, 255), 'y': (255, 255, 0), 'b': (0, 0, 255)}
    im = Image.new('RGB', (16 * 20, 36), (80, 80, 80))
    for h in range(16):
        for f in (0, 1):
            for r, row in enumerate(man_frame(h, f)):
                for c, ch in enumerate(row):
                    for k in range(2):
                        im.putpixel((h * 20 + c * 2 + k, f * 18 + r + 1), PAL[ch])
    im.resize((im.width * 4, im.height * 4), Image.NEAREST).save('man16.png')
    print('ok')
