"""Vice87 0.13: the taxi and its fares; out on the driver's side; officers made from the man."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
import gen87
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 40)
def objs(t): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == t]
def pos(i): return (m[S['OXH'] + i] * 256 + m[S['OXL'] + i], m[S['OYH'] + i] * 256 + m[S['OYL'] + i])
# the officers' pictures, made at start-up from the man's
off = []
for h in range(0, 16, 2):
    for f in (0, 1): off += gen87.sprite_bytes(gen87.man_frame(h, f, shirt='b', feet='w'))
ok(bytes(m[0x1100:0x1500]) == bytes(off), "police officers' pictures made from the man's")
cab = [i for i in objs(1) if m[S['OCOL'] + i] == 5]
ok(len(cab) == 1 and (m[S['OXH'] + cab[0]] - 1, m[S['OYH'] + cab[0]] - 4) == (51, 12), 'a taxi on the rank by the station')
put(b, 51, 12); m[S['pxl']] = 0x40; hold(b, 40)
for i in range(1, 24):
    if m[S['OTYPE'] + i] in (7, 8): m[S['OTYPE'] + i] = 0
hold(b, 3)
ok(t87.check_sprites(b) == 0, 'the taxi drawn (from the second ROM)')
t87.hold(b, 2, 'RET'); hold(b, 6)
ok(v(b, 'mode') == 1 and v(b, 'pcol') == 5 and 'FARES' in panel(b, 1), 'in the taxi')
ok(t87.check_sprites(b) == 0, 'driving it: drawn right')
# out on the driver's side: facing up (12), the right is +x
put(b, 49, 10, car=True); m[S['pcol']] = 5; m[S['ph']] = 12; m[S['mh']] = 12; hold(b, 30)
x0 = v(b, 'pxh') * 256 + v(b, 'pxl')
t87.hold(b, 2, 'RET'); hold(b, 3)
x1 = v(b, 'pxh') * 256 + v(b, 'pxl')
ok(v(b, 'mode') == 0 and x1 > x0, "out on the driver's side (the right)")
t87.hold(b, 2, 'RET'); hold(b, 3)
ok(v(b, 'mode') == 1 and v(b, 'pcol') == 5, 'back in')
# a fare
m[S['wanted']] = 0
for i in range(60):
    hold(b, 2)
    if v(b, 'jstate'): break
fo = v(b, 'fareobj')
ok(v(b, 'jstate') == 1 and v(b, 'job') == SB['TAXIJOB'] and fo < 24 and m[S['OTYPE'] + fo] == 11, 'a fare waves from a corner nearby')
hold(b, 10)
ok('FARE!' in panel(b, 1) and (v(b, 'jx'), v(b, 'jy')) == (m[S['OXH'] + fo] - 1, m[S['OYH'] + fo] - 4), 'the arrow points to them')
ok(t87.check_sprites(b) == 0, 'drawn')
fx, fy = pos(fo)
d = abs(v(b, 'pxh') - m[S['OXH'] + fo]) + abs(v(b, 'pyh') - m[S['OYH'] + fo])
print('    fare', d, 'squares away')
ok(10 <= d <= 30, 'a few blocks away')
# pull up near them: they walk over and get in
m[S['pxh']] = (fx + 0x180) >> 8; m[S['pxl']] = (fx + 0x180) & 255; m[S['pyh']] = fy >> 8; m[S['pyl']] = fy & 255; m[S['ps']] = 0
hold(b, 3)
moved = False
for i in range(60):
    hold(b, 1)
    if m[S['OTYPE'] + fo] == 11 and pos(fo)[0] > fx + 8: moved = True
    if v(b, 'jstate') == 2: break
ok(moved, 'they walk over to the cab')
hold(b, 10)
print('   ', panel(b, 1))
ok(v(b, 'jstate') == 2 and v(b, 'fareobj') == 255 and 'TAXI TO' in panel(b, 1), 'they get in: where to')
dest = v(b, 'fdest')
px, py = D.PLACES[dest][1]
ok((v(b, 'jx'), v(b, 'jy')) == (px, py), 'the arrow to the place')
far = abs(px - v(b, 'ptx')) + abs(py - v(b, 'pty'))
print('    to', D.PLACES[dest][0], far, 'squares; fare', v(b, 'fare'), 'time', v(b, 'jtime'))
ok(far >= 20 and v(b, 'fare') == 3 * min(far, 80), 'somewhere a fair way off; £3 a square')
# there: a knock on the way
m[S['pdmg']] = v(b, 'pdmg') + 5
cash = w16(b, 'money'); t = v(b, 'jtime'); fare = v(b, 'fare')
m[S['pxh']] = px + 1; m[S['pxl']] = 0x80; m[S['pyh']] = py + 4; m[S['pyl']] = 0x80; m[S['ps']] = 0
hold(b, 40)
got = w16(b, 'money') - cash
print('   ', panel(b, 1), 'paid', got)
ok(v(b, 'jstate') == 0 and 'FARE PAID' in panel(b, 1), 'there: paid')
ok(fare - 10 < got <= fare + t and ('`%d' % got) in panel(b, 1).replace('B', '8'), 'the fare, a tip for time to spare, less the damage')
hold(b, 4)
ok(t87.check_sprites(b) == 0 and check_map(b) == 0, 'drawn right')
# another fare; the police after you and they're off
for i in range(80):
    hold(b, 2)
    if v(b, 'jstate'): break
ok(v(b, 'jstate') == 1, 'another fare soon')
fo = v(b, 'fareobj'); fx, fy = pos(fo)
m[S['pxh']] = (fx + 0x100) >> 8; m[S['pxl']] = (fx + 0x100) & 255; m[S['pyh']] = fy >> 8; m[S['pyl']] = fy & 255; m[S['ps']] = 0
for i in range(60):
    hold(b, 1)
    if v(b, 'jstate') == 2: break
ok(v(b, 'jstate') == 2, 'picked up')
# bad driving: a warning, then they want out, and run off when you stop
cash = w16(b, 'money')
m[S['pdmg']] = v(b, 'pdmg') + 3; m[S['ps']] = 40; hold(b, 8)
ok('CAREFUL' in panel(b, 1) and v(b, 'jstate') == 2, 'knocks: CAREFUL!')
m[S['pdmg']] = v(b, 'pdmg') + 3; m[S['ps']] = 40; hold(b, 1)
ok(v(b, 'fscare') == 2 and v(b, 'jstate') == 2, 'more: LET ME OUT!')
walkers = len(objs(8))
m[S['ps']] = 0; hold(b, 12)
print('   ', v(b, 'jstate'), panel(b, 1), w16(b, 'money') - cash, len(objs(8)), walkers)
ok(v(b, 'jstate') == 0 and 'RAN OFF' in panel(b, 1) and w16(b, 'money') == cash and any(m[SB['OPLAN'] + i] == 0xFE for i in objs(8)), 'stopped: they run off without paying')
m[S['pdmg']] = 0
# another fare, and the police after you: they're off
for i in range(80):
    hold(b, 2)
    if v(b, 'jstate'): break
fo = v(b, 'fareobj'); fx, fy = pos(fo)
m[S['pxh']] = (fx + 0x100) >> 8; m[S['pxl']] = (fx + 0x100) & 255; m[S['pyh']] = fy >> 8; m[S['pyl']] = fy & 255; m[S['ps']] = 0
for i in range(60):
    hold(b, 1)
    if v(b, 'jstate') == 2: break
m[S['wanted']] = 1; hold(b, 12)
ok(v(b, 'jstate') == 0 and 'FLED' in panel(b, 1), 'stars: the passenger runs off')
m[S['wanted']] = 0
# a fare waiting, then out of the cab: lost, and they go
for i in range(80):
    hold(b, 2)
    if v(b, 'jstate'): break
fo = v(b, 'fareobj')
ok(v(b, 'jstate') == 1, 'and another')
t87.hold(b, 2, 'RET'); hold(b, 12)
ok(v(b, 'jstate') == 0 and m[S['OTYPE'] + fo] != 11 and 'FARE LOST' in panel(b, 1), 'out of the cab: the fare is lost')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'sprites right')
t87.tv_picture(b, 'out/taxi.png')
print('FAILS:', fails)
