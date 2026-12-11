"""Sant Antoni, designed town: traffic keeps to the roads (and only where a road
carries on), people walk round the blocks, the police turn up, phone boxes and
garages are on the map."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
import random, gendata87 as GD
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
OB_TRAF, OB_WALKER = S['OB_TRAF'], S['OB_WALKER']
ROADT = set(range(5)) | {15}
off = 0; seen_cars = set(); seen_walk = set(); walk_off = 0; samples = 0
random.seed(3)
m[S['mode']] = 1; m[S['pcol']] = 0
for k in range(500):
    keys = random.choice([[':'], [':'], [':', 'Z'], [':', 'X'], []])
    hold(b, 1, *keys)
    if v(b, 'mode') == 0: m[S['mode']] = 1; m[S['pcol']] = 0
    if k % 100 == 0:                              # somewhere in the middle of town, on a road
        tx, ty = [(56, 49), (35, 42), (70, 63), (49, 28), (84, 70)][k // 100]
        m[S['pxh']] = tx + S['XMARGIN']; m[S['pyh']] = ty + S['MARGIN']; m[S['ps']] = 0
    for i in range(24):
        t = m[S['OTYPE'] + i]
        x, y = m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN']
        if t == OB_TRAF and m[S['OCOL'] + i] != S['TRACTCOL'] and i != m[b.SB['angry']]:   # (an angry driver chases you anywhere)
            samples += 1; seen_cars.add(i)
            if tile_at(b, x, y) not in ROADT: off += 1; print('    car off the road at', x, y, tile_at(b, x, y)) if off < 6 else None
        if t == OB_WALKER and m[0x1608 + i] != 0xFE and m[0x1638 + i] == 0:
            seen_walk.add(i)
            if x % 7 not in (2, 6) and y % 7 not in (2, 6): walk_off += 1
    if k % 100 == 99: print('    frame', k + 1, 'at', v(b, 'pxh') - 1, v(b, 'pyh') - b.S['MARGIN'], 'cars', sum(1 for i in range(24) if m[S['OTYPE'] + i] == OB_TRAF), 'walkers', sum(1 for i in range(24) if m[S['OTYPE'] + i] == OB_WALKER))
ok(len(seen_cars) >= 3, 'traffic about (%d car slots used, %d samples)' % (len(seen_cars), samples))
ok(off == 0, 'cars on the roads every frame (%d off)' % off)
ok(len(seen_walk) >= 2 and walk_off == 0, 'people walking round the blocks (%d, %d off the pavement ring)' % (len(seen_walk), walk_off))
ov = [(x, y) for x, y in GD.PHONES]
ok(all(tile_at(b, x, y) == S['T_PHONE'] for x, y in ov), 'phone boxes on the map')
print('FAILS:', fails)
