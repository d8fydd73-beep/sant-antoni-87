"""Vice87 0.11.2: a written-off car stays as a wreck (not drivable, solid);
a write-off in a crash at speed is WASTED: a life gone, out by the hospital."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 40)
def wrecks(): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == 9]
# a gentle write-off: scraped to bits
put(b, 10, 42, car=True); m[S['ph']] = 0; hold(b, 3)
lives = v(b, 'lives'); health = v(b, 'health')
m[S['pdmg']] = 40; hold(b, 3)
show(b, 'written off')
w = wrecks()
ok(len(w) == 1 and v(b, 'mode') == 0, 'written off: the wreck stays, you get out')
ok(v(b, 'lives') == lives and v(b, 'health') == health - 1, 'a heart lost, no life')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'the wreck drawn')
# you can't drive it
wx, wy = m[S['OXH'] + w[0]], m[S['OYH'] + w[0]]
m[S['pxh']] = wx; m[S['pxl']] = m[S['OXL'] + w[0]]; m[S['pyh']] = wy; m[S['pyl']] = (m[S['OYL'] + w[0]] + 0x70) & 255
if m[S['OYL'] + w[0]] + 0x70 > 255: m[S['pyh']] = wy + 1
t87.hold(b, 2, 'RET'); hold(b, 3)
ok(v(b, 'mode') == 0, "RETURN by the wreck: it won't go")
# a car crashing into it stops
put(b, 10, 42, car=True); m[S['ph']] = 0
m[S['pxh']] = wx - 2; m[S['pyh']] = wy; m[S['pyl']] = m[S['OYL'] + w[0]]; hold(b, 2)
t87.hold(b, 30, ':')
ok(v(b, 'pxh') < wx, 'it is solid: you hit it')
# flat out into a wall: WASTED
put(b, 29, 1, car=True); m[S['ph']] = 12; hold(b, 3)
m[S['pdmg']] = 28; lives = v(b, 'lives')
for i in range(12):
    m[S['ps']] = 112; t87.hold(b, 2, ':')
    if v(b, 'mode') == 0: break
hold(b, 4)
show(b, 'wasted')
ok(v(b, 'lives') == lives - 1 and 'WASTED' in panel(b, 1), 'smashed at speed: WASTED, a life gone')
hp = dict(D.PLACES)['HOSPITAL']
ok((v(b, 'pxh') - 1, v(b, 'pyh') - 4) == hp and v(b, 'mode') == 0, 'out by the hospital, on foot')
hold(b, 20)
ok(check_map(b) == 0, 'map right')
# a wrecked police car stays too
m[S['wanted']] = 2
slot = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
for k, val in (('OTYPE', 5), ('OXH', v(b, 'pxh') + 3), ('OXL', 0x80), ('OYH', v(b, 'pyh')), ('OYL', 0x80), ('OH', 8), ('ODMG', 60), ('ODRAWN', 0)):
    m[S[k] + slot] = val
m[SB['OLINK'] + slot] = 0xFF
hold(b, 4)
ok(m[S['OTYPE'] + slot] == 9, 'a wrecked police car stays, burnt out')
print('FAILS:', fails)
