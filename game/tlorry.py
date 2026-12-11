"""Vice87 0.20: the lorry - a cab at the docks that hitches a trailer
(two pictures, articulated, using the tow truck's hook); haulage jobs."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
t87.KEY['T'] = 36
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 40)
LORRY, TRAIL, OB_TRAILER = S['LORRYCOL'], S['TRAILCOL'], 14
def objs(t): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == t]
def pos(i): return (m[S['OXH'] + i] * 256 + m[S['OXL'] + i], m[S['OYH'] + i] * 256 + m[S['OYL'] + i])
ppos = lambda: (v(b, 'pxh') * 256 + v(b, 'pxl'), v(b, 'pyh') * 256 + v(b, 'pyl'))
cab = [i for i in objs(1) if m[S['OCOL'] + i] == LORRY]
ok(len(cab) == 1 and (m[S['OXH'] + cab[0]] - 1, m[S['OYH'] + cab[0]] - 4) == (27, 58), 'the lorry\'s cab parked at the docks')
put(b, 26, 57); hold(b, 20)
ok(t87.check_sprites(b) == 0, 'drawn (bank C)')
# in it
c = cab[0]; m[S['mode']] = 0
m[S['pxh']] = m[S['OXH'] + c]; m[S['pxl']] = (m[S['OXL'] + c] - 0x60) & 255; m[S['pyh']] = m[S['OYH'] + c]; m[S['pyl']] = m[S['OYL'] + c]
for i in range(1, 24):
    if m[S['OTYPE'] + i] in (7, 8): m[S['OTYPE'] + i] = 0
hold(b, 20); t87.hold(b, 2, 'RET'); hold(b, 8)
ok(v(b, 'mode') == 1 and v(b, 'pcol') == LORRY and 'LORRY' in panel(b, 1), 'in the cab: LORRY: T HITCHES UP')
# the radio: a haulage job, a trailer waiting
m[S['wanted']] = 0
for i in range(140):
    hold(b, 1)
    if v(b, 'jstate'): break
j = v(b, 'job'); k = j - SB['HAULJOB0']
hold(b, 8)
ok(v(b, 'jstate') == 1 and 0 <= k < 5 and 'TRAILER AT' in panel(b, 1), 'a haulage job: %s' % panel(b, 1))
jc = v(b, 'jcar'); pick = dict(D.PLACES)[D.HAULJOBS[k][0]]
ok(jc < 24 and m[S['OTYPE'] + jc] == OB_TRAILER and m[S['OCOL'] + jc] == TRAIL and (m[S['OXH'] + jc] - 1, m[S['OYH'] + jc] - 4) == pick, 'the trailer waits at %s' % D.HAULJOBS[k][0])
# can't get into a trailer
m[S['mode']] = 0; m[S['pcol']] = 0
m[S['pxh']] = m[S['OXH'] + jc] - 1; m[S['pxl']] = 0x80; m[S['pyh']] = m[S['OYH'] + jc]; m[S['pyl']] = 0x80
hold(b, 30); t87.hold(b, 2, 'RET'); hold(b, 3)
ok(v(b, 'mode') == 0, 'RETURN by a trailer: nothing (it has no engine)')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'the trailer drawn')
# a tow truck won't hook it
m[S['mode']] = 1; m[S['pcol']] = S['TOWCOL']; m[S['ph']] = 12; m[S['mh']] = 12; m[S['ps']] = 0
m[S['pxh']] = m[S['OXH'] + jc]; m[S['pxl']] = m[S['OXL'] + jc]
y = pos(jc)[1] - 272; m[S['pyh']] = y >> 8; m[S['pyl']] = y & 255
hold(b, 6); t87.hold(b, 4, 'T'); hold(b, 3)
ok(v(b, 'towobj') == 255, 'the tow truck can\'t hook a trailer')
# the lorry backs onto it: T hitches it
m[S['pcol']] = LORRY; hold(b, 6)
t87.hold(b, 4, 'T'); hold(b, 12)
ok(v(b, 'towobj') == v(b, 'jcar') and m[S['OTYPE'] + v(b, 'towobj')] == 10 and v(b, 'jstate') == 2 and 'HAUL IT TO' in panel(b, 1), 'hitched: HAUL IT TO %s' % D.HAULJOBS[k][1])
tw = v(b, 'towobj')
# drive: it follows, articulated
bad = 0
for f in range(40):
    t87.hold(b, 2, ':', 'X' if 14 < f < 24 else ':'); bad += t87.check_sprites(b)
(px, py), (tx, ty) = ppos(), pos(tw)
ok(bad == 0, 'drawn right as it goes and turns')
ok(v(b, 'ps') <= 80, 'slower with a trailer on (%d)' % v(b, 'ps'))
ok(230 < abs(tx - px) + abs(ty - py) < 400, 'the trailer a length behind')
ok(check_map(b) == 0, 'map right')
t87.tv_picture(b, 'out/lorry-hitched.png')
# the cab with its trailer on the crusher: not scrapped
# deliver it
drop = dict(D.PLACES)[D.HAULJOBS[k][1]]
cash = w16(b, 'money'); c0 = s16(b, 'cred')
m[S['pxh']] = drop[0] + 1; m[S['pxl']] = 0x80; m[S['pyh']] = drop[1] + 4; m[S['pyl']] = 0x80; m[S['ps']] = 0
hold(b, 40)
got = w16(b, 'money') - cash
ok(v(b, 'jstate') == 0 and got >= 150 and v(b, 'towobj') == 255 and s16(b, 'cred') > c0, 'delivered: paid £%d' % got)
hold(b, 4)
ok(t87.check_sprites(b) == 0 and check_map(b) == 0, 'all drawn right')
# the next one; let go on the way and it waits where it was left
m[S['wanted']] = 0
for i in range(140):
    hold(b, 1)
    if v(b, 'jstate'): break
jc = v(b, 'jcar')
m[S['ph']] = 12; m[S['mh']] = 12; m[S['ps']] = 0
m[S['pxh']] = m[S['OXH'] + jc]; m[S['pxl']] = m[S['OXL'] + jc]
y = pos(jc)[1] - 272; m[S['pyh']] = y >> 8; m[S['pyl']] = y & 255
hold(b, 6); t87.hold(b, 4, 'T'); hold(b, 6)
ok(v(b, 'towobj') == jc or v(b, 'towobj') == v(b, 'jcar'), 'the next trailer hitched')
t87.hold(b, 4, 'T'); hold(b, 6)
jc = v(b, 'jcar')
ok(v(b, 'towobj') == 255 and m[S['OTYPE'] + jc] == OB_TRAILER and v(b, 'jstate') == 1, 'T: unhitched - a trailer again, go back for it')
# out of the cab with it on: let go too
t87.hold(b, 4, 'T'); hold(b, 6)
t87.hold(b, 2, 'RET'); hold(b, 6)
ok(v(b, 'mode') == 0 and v(b, 'towobj') == 255 and m[S['OTYPE'] + v(b, 'jcar')] == OB_TRAILER, 'out of the cab: the trailer is left')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'sprites right')
t87.tv_picture(b, 'out/lorry.png')
print('FAILS:', fails)
