"""Generate tile and sprite data for Getaway City as BeebAsm EQUB lines.

Tiles are 8 MODE 2 pixels wide x 16 rows (a square on screen): 64 bytes,
top character cell first (screen order: 4 columns of 8 bytes), then the
bottom cell.  Sprites are the same size but stored row by row: 16 rows of 4
bytes.  Colour letters:
  . 0 black (transparent in sprites)   k 8 opaque black (palette: black)
  r 1 red  g 2 green  y 3 yellow  b 4 blue  m 5 magenta  c 6 cyan  w 7 white
  R 9 flashing red/cyan   Y 11 flashing yellow/blue   B 12 flashing blue/yellow
"""
COL = {'.': 0, 'r': 1, 'g': 2, 'y': 3, 'b': 4, 'm': 5, 'c': 6, 'w': 7,
       'k': 8, 'R': 9, 'Y': 11, 'B': 12}

def pair(l, r):
    b = 0
    for k in range(4):
        if l & (1 << k): b |= 1 << (k * 2 + 1)
        if r & (1 << k): b |= 1 << (k * 2)
    return b

def rows_to_bytes(rows):
    assert len(rows) == 16, rows
    out = []
    for row in rows:
        assert len(row) == 8, row
        out.append([pair(COL[row[i]], COL[row[i + 1]]) for i in range(0, 8, 2)])
    return out  # 16 x 4

def tile_bytes(rows):
    g = rows_to_bytes(rows)
    data = []
    for half in (0, 8):
        for col in range(4):
            for r in range(8):
                data.append(g[half + r][col])
    return data

def sprite_bytes(rows):
    g = rows_to_bytes(rows)
    return [b for row in g for b in row]

def T(s):
    rows = s.split()
    assert len(rows) == 16, (len(rows), s)
    return rows

# ---------------------------------------------------------------- tiles
BLANK = ['.' * 8] * 16
ROADJ = BLANK
ROADV0 = ['.' * 7 + ('w' if (r % 8) in (2, 3, 4, 5) else '.') for r in range(16)]
ROADV1 = BLANK
ROADH0 = BLANK[:15] + ['..ww....']
ROADH1 = BLANK
PAVE = [('w...w...' if r % 4 == 0 else ('..w...w.' if r % 4 == 2 else '........')) for r in range(16)]
GRASS = T("""
gggggggg
gggggggg
gggyggg.
gggggggg
gggggggg
g.gggggg
gggggggg
gggggggg
gggggggg
ggggggyg
gggggggg
gggg.ggg
gggggggg
gggggggg
gyggggg.
gggggggg""")
TREE = T("""
gggggggg
gg....gg
g..gg..g
.gggggg.
.ggyggg.
gggggyg.
.gyggggg
.gggggg.
.ggggyg.
g.gggg.g
gg....gg
ggg..ggg
gggyyggg
gggg.ggg
gggggggg
gggggggg""")
WATER = T("""
bbbbbbbb
bbbbbbbb
bccbbbbb
cbbcbbbb
bbbbbbbb
bbbbbbbb
bbbbbbbb
bbbbbccb
bbbbcbbc
bbbbbbbb
bbbbbbbb
bbbbbbbb
bbcbbbbb
bbbccbbb
bbbbbbbb
bbbbbbbb""")
OFFICE = T("""
cccccccc
c......c
c.cc.c.c
c.cc.c.c
c......c
c.c.cc.c
c.c.cc.c
c......c
c.cc.c.c
c.cc.c.c
c......c
c.c.cc.c
c.c.cc.c
c......c
c......c
cccccccc""")
HOUSE = T("""
rrrrrrrr
rrrrrrrr
r.rrrr.r
rrrrrrrr
rrrrrrrr
rrrrrrrr
r.rrrr.r
........
rrrrrrrr
rrrrrrrr
r.rrrr.r
rrrrrrrr
rrrrrrrr
rrrrrrrr
r.rrrr.r
........""")
WAREH = T("""
y.y.y.y.
y.y.y.y.
y.y.y.y.
y.y.y.y.
y.y.y.y.
y.y.y.y.
y.y.y.y.
yyyyyyyy
y.y.y.y.
y.y.y.y.
y.y.y.y.
y.y.y.y.
y.y.y.y.
y.y.y.y.
y.y.y.y.
yyyyyyyy""")
CARPARK = T("""
w.......
w.......
w.......
w.......
w.......
w.......
w.......
w.......
w.......
w.......
w.......
w.......
........
........
........
wwwwwwww""")
POLICE = T("""
wwwwwwww
wwwwwwww
wwbbbbww
wwbwwbww
wwbwwbww
wwbbbbww
wwbwwwww
wwbwwwww
wwbwwwww
wwbwwwww
wwwwwwww
wwwwwwww
bbbbbbbb
wwwwwwww
bbbbbbbb
wwwwwwww""")
PHONE = T("""
w...w...
........
..RRRR..
..RwwR..
w.RwwR..
..RRRR..
..RRRR..
..RRRR..
w.RRRR..
..RRRR..
..RRRR..
..RRRR..
w.RRRR..
........
..w...w.
........""")
TARGET = T("""
YYYYYYYY
Y......Y
Y.Y..Y.Y
Y.Y..Y.Y
Y..YY..Y
Y..YY..Y
Y.Y..Y.Y
Y.Y..Y.Y
Y.Y..Y.Y
Y..YY..Y
Y..YY..Y
Y.Y..Y.Y
Y.Y..Y.Y
Y......Y
Y......Y
YYYYYYYY""")

TILES = [ROADJ, ROADV0, ROADV1, ROADH0, ROADH1, PAVE, GRASS, TREE, WATER,
         OFFICE, HOUSE, WAREH, CARPARK, POLICE, PHONE, TARGET]
TILE_NAMES = ['T_ROADJ', 'T_ROADV0', 'T_ROADV1', 'T_ROADH0', 'T_ROADH1', 'T_PAVE',
              'T_GRASS', 'T_TREE', 'T_WATER', 'T_OFFICE', 'T_HOUSE', 'T_WAREH',
              'T_CARPARK', 'T_POLICE', 'T_PHONE', 'T_TARGET']

# ---------------------------------------------------------------- sprites
CAR_R = T("""
........
........
........
........
.kk..kk.
XXXXXXX.
rXXXkXXy
XwwwkXXX
XwwwkXXX
rXXXkXXy
XXXXXXX.
.kk..kk.
........
........
........
........""")
CAR_U = T("""
........
..yXXy..
.kXXXXk.
.kXXXXk.
..XXXX..
..kkkk..
..XwwX..
..XwwX..
..XwwX..
..XXXX..
..XXXX..
.kXXXXk.
.kXXXXk.
..XXXX..
..rXXr..
........""")

def mirror_h(rows):
    return [r[::-1] for r in rows]

def mirror_v(rows):
    return rows[::-1]

CAR_L = mirror_h(CAR_R)
CAR_D = mirror_v(CAR_U)

def colour_car(rows, body, police=False):
    out = []
    for i, r in enumerate(rows):
        if police:
            r = r.replace('w', 'b')
        r = r.replace('X', body)
        out.append(r)
    if police:
        # flashing light in the middle of the roof
        out2 = []
        for r in out:
            out2.append(r)
        return out2
    return out

def police_light(rows, horizontal):
    rows = list(rows)
    if horizontal:
        for y in (7, 8):
            rows[y] = rows[y][:2] + 'BB' + rows[y][4:]
    else:
        for y in (6, 7):
            rows[y] = rows[y][:3] + 'BB' + rows[y][5:]
    return rows

CAR_COLS = ['r', 'y', 'g', 'm', 'c', 'w']   # 5 = police (white, blue roof, flashing light)
# dirs: 0 right, 1 down, 2 left, 3 up
CAR_DIRS = [CAR_R, CAR_D, CAR_L, CAR_U]

MAN0 = T("""
........
........
........
........
...yy...
...yy...
..XXXX..
.XXXXXX.
.yXXXXy.
..XXXX..
..b..b..
..b..b..
..b.....
........
........
........""")
MAN1 = T("""
........
........
........
........
...yy...
...yy...
..XXXX..
.XXXXXX.
.yXXXXy.
..XXXX..
..b..b..
..b..b..
.....b..
........
........
........""")
MAN_COLS = ['w', 'c', 'm', 'g']   # 0 = player

def build():
    lines = ['\\ Generated by gen_data.py - do not edit', '']
    for i, n in enumerate(TILE_NAMES):
        lines.append('%s = %d' % (n, i))
    lines.append('NTILES = %d' % len(TILES))
    lines.append('')
    lines.append('.tiles')
    for name, t in zip(TILE_NAMES, TILES):
        b = tile_bytes(t)
        lines.append('\\ ' + name)
        for k in range(0, 64, 16):
            lines.append('EQUB ' + ','.join('&%02X' % v for v in b[k:k + 16]))
    # cars: per colour R(rows 4-11) D(rows 1-14) L(4-11) U(1-14), trimmed
    CFIRST = [4, 1, 4, 1]; CROWS = [8, 14, 8, 14]
    lines.append('')
    lines.append('.carspr')
    for ci, c in enumerate(CAR_COLS):
        for d, rows in enumerate(CAR_DIRS):
            r = colour_car(rows, c if ci < 5 else 'w', police=(ci == 5))
            if ci == 5:
                r = police_light(r, d in (0, 2))
            for k, row in enumerate(r):
                if not (CFIRST[d] <= k < CFIRST[d] + CROWS[d]):
                    assert set(row) == {'.'}, (ci, d, k, row)
            b = sprite_bytes(r)[CFIRST[d] * 4:(CFIRST[d] + CROWS[d]) * 4]
            for k in range(0, len(b), 16):
                lines.append('EQUB ' + ','.join('&%02X' % v for v in b[k:k + 16]))
    CARSIZE = sum(r * 4 for r in CROWS)
    lines.append('CARSIZE = %d' % CARSIZE)
    lines.append('.carlo : EQUB ' + ','.join('LO(carspr+%d)' % (i * CARSIZE) for i in range(6)))
    lines.append('.carhi : EQUB ' + ','.join('HI(carspr+%d)' % (i * CARSIZE) for i in range(6)))
    offs = [0]
    for r in CROWS[:-1]:
        offs.append(offs[-1] + r * 4)
    lines.append('.cdirofs : EQUB ' + ','.join(str(o) for o in offs))
    lines.append('.cfirst : EQUB ' + ','.join(str(o) for o in CFIRST))
    lines.append('.crows : EQUB ' + ','.join(str(o) for o in CROWS))
    # people: rows 4-12
    lines.append('')
    lines.append('.manspr')
    for c in MAN_COLS:
        for f in (MAN0, MAN1):
            rr = [r.replace('X', c) for r in f]
            for k, row in enumerate(rr):
                if not (4 <= k < 13):
                    assert set(row) == {'.'}
            b = sprite_bytes(rr)[16:52]
            for k in range(0, len(b), 12):
                lines.append('EQUB ' + ','.join('&%02X' % v for v in b[k:k + 12]))
    lines.append('.manlo : EQUB ' + ','.join('LO(manspr+%d)' % (i * 36) for i in range(8)))
    lines.append('.manhi : EQUB ' + ','.join('HI(manspr+%d)' % (i * 36) for i in range(8)))
    return '\n'.join(lines) + '\n'

if __name__ == '__main__':
    import os
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data.6502'), 'w').write(build())
    print('ok')
