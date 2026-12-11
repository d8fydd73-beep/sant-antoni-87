"""Vice87 0.12: the tow truck, towing, the crusher, tow jobs; the hospital's H."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
t87.KEY['T'] = 36
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 40)
def objs(t): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == t]
def pos(i): return (m[S['OXH'] + i] * 256 + m[S['OXL'] + i], m[S['OYH'] + i] * 256 + m[S['OYL'] + i])
ppos = lambda: (v(b, 'pxh') * 256 + v(b, 'pxl'), v(b, 'pyh') * 256 + v(b, 'pyl'))
truck = [i for i in objs(1) if m[S['OCOL'] + i] == 4]
ok(len(truck) == 1 and (m[S['OXH'] + truck[0]] - 1, m[S['OYH'] + truck[0]] - 4) == (30, 32), 'a tow truck parked at the scrapyard')
# hospital tile
ok(tile_at(b, 67, 25) == b.S['T_HOSP'] if 'T_HOSP' in b.S else True, 'the hospital has its H')
# get in
put(b, 30, 32); m[S['pxl']] = 0x40; hold(b, 30)
for i in range(1, 24):
    if m[S['OTYPE'] + i] in (7, 8): m[S['OTYPE'] + i] = 0      # (no passing traffic to jump into)
hold(b, 2)
t87.hold(b, 2, 'RET'); hold(b, 3)
print('   ', v(b, 'mode'), v(b, 'pcol'), panel(b, 1), [(i, m[S['OTYPE']+i], m[S['OCOL']+i], pos(i)) for i in range(1,24) if m[S['OTYPE']+i] and abs(pos(i)[0]-ppos()[0])<600 and abs(pos(i)[1]-ppos()[1])<600], ppos())
ok(v(b, 'mode') == 1 and v(b, 'pcol') == 4 and 'TOW TRUCK' in panel(b, 1), 'in the tow truck')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'the truck drawn')
# out on the road with a car behind it: truck at (28, 20) facing up, a car a length below
put(b, 28, 20, car=True); m[S['pcol']] = 4; m[S['ph']] = 12; m[S['mh']] = 12; hold(b, 30)
slot = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
for k, val in (('OTYPE', 1), ('OXH', 29), ('OXL', 0x80), ('OYH', 25), ('OYL', 0x70), ('OH', 12), ('OCOL', 1), ('ODMG', 5), ('ODRAWN', 0), ('ONEED', 1)):
    m[S[k] + slot] = val
hold(b, 4)
t87.hold(b, 2, 'T'); hold(b, 3)
tw = v(b, 'towobj')
ok(tw < 24 and m[S['OTYPE'] + tw] == 10 and 'HOOKED' in panel(b, 1), 'T: the car behind is on the hook')
hold(b, 3)
ok(t87.check_sprites(b) == 0, 'drawn on the hook')
# drive up the road: it follows
t87.hold(b, 60, ':'); hold(b, 1)
(px, py), (tx, ty) = ppos(), pos(tw)
print('    truck', (px, py), 'towed', (tx, ty), 'speed', v(b, 'ps'))
ok(abs(tx - px) < 40 and 200 < ty - py < 280, 'it follows a length behind')
ok(v(b, 'ps') <= 80, 'not so fast with a car on the back')
bad = 0
for f in range(30):
    t87.hold(b, 2, ':', 'X' if f < 12 else ':'); bad += t87.check_sprites(b)
print('    heading', v(b, 'ph'), 'towed', m[S['OH'] + tw])
ok(bad == 0, 'drawn right round the corner')
ok(m[S['OH'] + tw] == m[S['mh']], 'it swings round behind the truck')
ok(check_map(b) == 0, 'map right')
# let go
t87.hold(b, 30, '/'); hold(b, 10)
t87.hold(b, 2, 'T'); hold(b, 3)
cars = [i for i in objs(1) if m[S['OCOL'] + i] == 1 and abs(pos(i)[1] - ppos()[1]) < 400 and abs(pos(i)[0] - ppos()[0]) < 400]
print('   ', v(b, 'towobj'), cars, panel(b, 1))
ok(v(b, 'towobj') == 255 and len(cars) == 1 and 'LET GO' in panel(b, 1), 'T again: let go, a parked car')
hold(b, 4)
ok(t87.check_sprites(b) == 0 and check_map(b) == 0, 'drawn as a parked car')
# a wreck to the crusher (34, 32): truck on it facing right, a wreck on the hook
put(b, 36, 32, car=True); m[S['pcol']] = 4; m[S['ph']] = 8; m[S['mh']] = 8; hold(b, 40)
slot = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
for k, val in (('OTYPE', 9), ('OXH', 38), ('OXL', 0x70), ('OYH', 36), ('OYL', 0x80), ('OH', 8), ('ODRAWN', 0)):
    m[S[k] + slot] = val
hold(b, 3)
t87.hold(b, 2, 'T'); hold(b, 3)
tw = v(b, 'towobj')
ok(tw < 24 and m[S['OCOL'] + tw] == 255, 'a wreck on the hook')
money = w16(b, 'money')
for i in range(40):
    t87.hold(b, 2, ':')
    if v(b, 'ptx') == 34: break
m[S['ps']] = 0; hold(b, 3)
print('   ', panel(b, 1), 'at', v(b, 'ptx'), v(b, 'pty'))
ok(w16(b, 'money') == money + 25 and v(b, 'towobj') == 255 and 'CRUSHED' in panel(b, 1), 'onto the crusher: scrap, £25')
ok(v(b, 'mode') == 1 and v(b, 'pcol') == 4, 'still in the truck')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'sprites right')
# the radio: a tow job
m[S['jstate']] = 0; m[S['wanted']] = 0
hold(b, 110)
j = v(b, 'job')
print('   ', j, v(b, 'jstate'), panel(b, 1))
k = j - SB['TOWJOB0']
ok(v(b, 'jstate') == 1 and 0 <= k < 5 and 'TOW: CAR AT' in panel(b, 1), 'sat in the truck: a tow job')
jc = v(b, 'jcar'); pick = D.PLACES[[n for n, _ in D.PLACES].index(D.TOWJOBS[k][0])][1]
ok((m[S['OXH'] + jc] - 1, m[S['OYH'] + jc] - 4) == pick and v(b, 'jbroke') == 1, 'the broken-down car waits at the place')
# it won't start
m[S['mode']] = 0; m[S['pcol']] = 0
m[S['pxh']] = m[S['OXH'] + jc] - 1; m[S['pxl']] = 0x80; m[S['pyh']] = m[S['OYH'] + jc]; m[S['pyl']] = 0x80
hold(b, 40)
t87.hold(b, 2, 'RET'); hold(b, 3)
ok(v(b, 'mode') == 0, "it won't start: RETURN does nothing")
# truck in front of it (car faces up: truck a length above, facing up)
m[S['mode']] = 1; m[S['pcol']] = 4; m[S['ph']] = 12; m[S['mh']] = 12; m[S['ps']] = 0
m[S['pxh']] = m[S['OXH'] + jc]; m[S['pxl']] = m[S['OXL'] + jc]
y = pos(jc)[1] - 240; m[S['pyh']] = y >> 8; m[S['pyl']] = y & 255
hold(b, 10)
t87.hold(b, 2, 'T'); hold(b, 12)
print('   ', panel(b, 1), v(b, 'towobj'), v(b, 'jcar'), v(b, 'jstate'))
ok(v(b, 'towobj') == v(b, 'jcar') and v(b, 'jstate') == 2 and 'TOW IT TO' in panel(b, 1), 'hooked: now where it goes')
# take it there: drop it on the drop square
drop = dict(D.PLACES)[D.TOWJOBS[k][1]]
cash = w16(b, 'money')
m[S['pxh']] = drop[0] + 1; m[S['pxl']] = 0x80; m[S['pyh']] = drop[1] + 4; m[S['pyl']] = 0x80; m[S['ps']] = 0
hold(b, 40)
print('   ', panel(b, 1))
ok(v(b, 'jstate') == 0 and w16(b, 'money') > cash and v(b, 'towobj') == 255, 'delivered: paid')
ok(v(b, 'jcar') == 255 and v(b, 'jbroke') == 0, 'job over')
hold(b, 4)
ok(t87.check_sprites(b) == 0 and check_map(b) == 0, 'all drawn right')
# out of the truck with a car on: it's let go
slot = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
put(b, 28, 20, car=True); m[S['pcol']] = 4; m[S['ph']] = 12; m[S['mh']] = 12; hold(b, 30)
for k, val in (('OTYPE', 1), ('OXH', 29), ('OXL', 0x80), ('OYH', 25), ('OYL', 0x70), ('OH', 12), ('OCOL', 2), ('ODMG', 0), ('ODRAWN', 0), ('ONEED', 1)):
    m[S[k] + slot] = val
hold(b, 3); t87.hold(b, 2, 'T'); hold(b, 3)
ok(v(b, 'towobj') < 24, 'hooked again')
t87.hold(b, 2, 'RET'); hold(b, 4)
ok(v(b, 'mode') == 0 and v(b, 'towobj') == 255 and len([i for i in objs(1) if m[S['OCOL'] + i] == 2]) >= 1, 'out of the truck: the car is let go')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'sprites right')
t87.tv_picture(b, 'out/tow.png')
print('FAILS:', fails)
