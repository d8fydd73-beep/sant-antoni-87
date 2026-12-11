"""Sant Antoni map test: the town drawn from the four map banks, the camera
over 128 tiles down, driving from the harbour to the finca."""
import t87, json, sys
import gen_data as G, gen87, mkmap
from t87 import v
def hold(b, f, *k): t87.hold(b, f * 2, *k)
TILES = G.TILES + [gen87.GARAGE, gen87.ATM] + gen87.NEWTILES
D = json.load(open(__import__('os').environ.get('SAMAP', 'tiles_town.json')))
MT = mkmap.TILE
import gendata87 as _GD
OVER = {}
if 'phones' in D:
    for _l, _t in ((_GD.PHONES, 'T_PHONE'), (_GD.GARAGES, 'T_GARAGE'), (_GD.ATMS, 'T_ATM'), (_GD.LOCKUPS, 'T_LOCKDOOR'), (_GD.CRUSHERS, 'T_CRUSHER')):
        for _p in _l: OVER[(_p[0], _p[1] + t87.NY)] = mkmap.consts[_t]      # (raw rows: gendata87's are the tests', t87)
def tile_at(b, x, y): return tile_raw(b, x, y + t87.NY)      # (in the tests' rows: t87)
def tile_raw(b, x, y):
    if not (0 <= x < D['w'] and 0 <= y < D['h']): return 8
    if v(b, 'jstate') and (x, y) == (v(b, 'jx'), v(b, 'jy') + t87.NY): return 15
    if 'mark' in b.S and v(b, 'mark') and not v(b, 'jstate') and (x, y) == (v(b, 'jx'), v(b, 'jy')): return 15
    if (x, y) in OVER: return OVER[(x, y)]
    if (x, y) in getattr(mkmap, 'CLUBSQ', ()): return mkmap.consts['T_CLUB']
    e = mkmap.EDITS.get((x, y))
    return mkmap.consts[mkmap.CODE[e]] if e else MT[D['t'][y][x]]
def check_map(b):
    S = b.S; m = b.m
    cx0 = v(b, 'camxl') + 256 * v(b, 'camxh'); cy0 = v(b, 'camy') + 256 * m[S['camyh']]
    start_ = 0x3000 + ((cy0 % 32) * 640 + cx0 * 8) % 20480
    boxes = []
    for i in range(24):
        if m[S['ODRAWN'] + i]:
            bx = m[S['ODBXL'] + i] + 256 * m[S['ODBXH'] + i]; by = m[S['ODPYL'] + i] + 256 * m[S['ODPYH'] + i]
            if bx > 32767: bx -= 65536
            boxes.append((bx, by))
    bad = 0
    pend = {r for r in range(32) if m[S['pend'] + r]} if 'pend' in S else set()
    if m[S['rowdefer']]: pend.add(31)
    for r in range(31):
        if r in pend: continue
        for c in range(80):
            wx, wy = cx0 + c, cy0 + r
            if any(bx <= wx < bx + 4 and by // 8 <= wy <= (by + 15) // 8 for bx, by in boxes): continue
            t = tile_raw(b, wx // 4 - 1, wy // 2 - 4)
            data = G.tile_bytes(TILES[t])
            want = data[(wy % 2) * 32 + (wx % 4) * 8:(wy % 2) * 32 + (wx % 4) * 8 + 8]
            ad = start_ + r * 640 + c * 8
            if ad >= 0x8000: ad -= 0x5000
            if list(m[ad:ad + 8]) != want: bad += 1
    return bad
fails = 0
def ok(c, w):
    global fails
    print(('  ok   ' if c else '  FAIL ') + w)
    if not c: fails += 1
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
print('    banks', [m[S['mapbk'] + k] for k in range(4)], 'player', v(b, 'pxh') - 1, v(b, 'pyh') - b.S['MARGIN'], 'cam rows', v(b, 'camy') + 256 * m[S['camyh']])
ok([m[S['mapbk'] + k] for k in range(mkmap.NMAPB)] == [7, 12, 13][:mkmap.NMAPB], 'the map banks found')
ok(check_map(b) == 0, 'the harbour drawn from the map (bad cells %d)' % check_map(b))
t87.tv_picture(b, 'out/sa-harbour.png')
ok(t87.check_sprites(b) == 0, 'sprites right')
# drive about the town in jumps, checking the map each time
bad = 0; n = 0
m[S['mode']] = 1; m[S['pcol']] = 0
for (tx, ty) in ((53, 100), (60, 80), (70, 60), (90, 40), (120, 30), (140, 60), (100, 100), (30, 60), (20, 30), (60, 10)):
    m[S['pxh']] = tx + 1; m[S['pyh']] = ty + 4; m[S['ph']] = 12; m[S['ps']] = 0
    for k in range(40):
        t87.hold(b, 2, ':' if k % 8 else 'X'); n += 1
        c = check_map(b)
        if c: bad += 1; print('    bad at', tx, ty, 'camera', v(b, 'camy') + 256 * m[S['camyh']], c)
ok(bad == 0, 'jumping about the town: the map right in all %d frames' % n)
ok(t87.check_sprites(b) == 0, 'sprites right')
print('FAILS:', fails)
