"""Gameplay tests for GTA87 dev 0.3: jobs, cred, ranks, garages, damage, hearts, lives."""
import t87
from t87 import v
def hold(b, f, *k): t87.hold(b, f * 2, *k)    # game frames (25 a second)
import gen_data as G
import preview87 as P
import gendata87 as D

OVER = {(x, y): 3 for x, y in D.PHONES}            # T_PHONE index in gen_data
TPHONE = G.TILE_NAMES.index('T_PHONE'); TTARGET = G.TILE_NAMES.index('T_TARGET'); TGARAGE = 16
OVER = {p: TPHONE for p in D.PHONES}; OVER.update({p: TGARAGE for p in D.GARAGES}); OVER.update({p: 17 for p in D.ATMS}); OVER.update({p: 21 for p in D.LOCKUPS}); OVER.update({p: 22 for p in D.CRUSHERS})
import gen87
TILES = G.TILES + [gen87.GARAGE, gen87.ATM] + gen87.NEWTILES

def tile_at(b, x, y):
    if not (0 <= x < 80 and 0 <= y < 60): return 8
    if (x, y) in OVER: return OVER[(x, y)]
    if v(b, 'jstate') and (x, y) == (v(b, 'jx'), v(b, 'jy')): return TTARGET
    return P.tile(x, y)

def check_map(b):
    S = b.S; m = b.m
    cx0 = v(b, 'camxl') + 256 * v(b, 'camxh'); cy0 = v(b, 'camy')
    start_ = 0x3000 + ((cy0 % 32) * 640 + cx0 * 8) % 20480   # the window as drawn (camx, camy)
    boxes = []
    for i in range(24):
        if m[S['ODRAWN'] + i]:
            bx = m[S['ODBXL'] + i] + 256 * m[S['ODBXH'] + i]; by = m[S['ODPYL'] + i] + 256 * m[S['ODPYH'] + i]
            if bx > 32767: bx -= 65536
            boxes.append((bx, by))
    bad = 0
    pending = {r for r in range(32) if m[S['pend'] + r]} if 'pend' in S else set()
    if 'rowdefer' in S and m[S['rowdefer']]: pending.add(31)
    for r in range(31):
        if r in pending: continue          # (new column cells still to come, just after the switch)
        for c in range(80):
            wx, wy = cx0 + c, cy0 + r
            if any(bx <= wx < bx + 4 and by // 8 <= wy <= (by + 15) // 8 for bx, by in boxes):
                continue
            t = tile_at(b, wx // 4 - 1, wy // 2 - 4)
            data = G.tile_bytes(TILES[t])
            want = data[(wy % 2) * 32 + (wx % 4) * 8:(wy % 2) * 32 + (wx % 4) * 8 + 8]
            ad = start_ + r * 640 + c * 8
            if ad >= 0x8000: ad -= 0x5000
            if list(m[ad:ad + 8]) != want: bad += 1
    return bad

GL = ['^', '/', '>', '\\', 'v', ',', '<', '`', '*', 'H', 'h', '#', '_']
def panel(b, row):
    """the panel as text, whatever the colour; our symbols as GL"""
    out = ''
    pats = {}
    for ch in range(32, 127):
        pats.setdefault(tuple(b.m[0xC000 + (ch - 32) * 8 + r] for r in range(8)), chr(ch))
    for i, g in enumerate(gen87.GLYPHS):
        pats[tuple(int(rw.replace('#', '1').replace('.', '0'), 2) for rw in g)] = GL[i]
    for col in range(20):
        base = 0x1980 + row * 640 + col * 32
        rows = []
        for r in range(8):
            bits = 0
            for k in range(4):
                byte = b.m[base + k * 8 + r]
                if byte & 0xAA: bits |= 0x80 >> (k * 2)
                if byte & 0x55: bits |= 0x40 >> (k * 2)
            rows.append(bits)
        out += pats.get(tuple(rows), '?')
    return out.replace('8', 'B') if row == 1 or True else out

def show(b, tag):
    print('%-14s [%s] [%s]' % (tag, panel(b, 0), panel(b, 1)))

def put(b, x, y, car=False, col=0):
    """move the player to map tile x, y (and wait for the camera)"""
    m = b.m; S = b.S
    m[S['pxh']] = x + 1; m[S['pxl']] = 0x80
    m[S['pyh']] = y + 4; m[S['pyl']] = 0x80
    m[S['ps']] = 0; m[S['mode']] = 1 if car else 0; m[S['pcol']] = col
    m[S['ph']] = 0

def w16(b, n): return b.m[b.S[n]] + 256 * b.m[b.S[n] + 1]
def s16(b, n):
    x = w16(b, n); return x - 65536 if x > 32767 else x
def set16(b, n, val):
    val &= 0xFFFF; b.m[b.S[n]] = val & 255; b.m[b.S[n] + 1] = val >> 8

