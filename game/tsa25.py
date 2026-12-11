"""Sant Antoni (test 26): the joystick - off until a fire button's pressed;
then left/right turn, fire 1 goes forward (test 28), down back, up is SPACE (a punch),
fire 2 RETURN (in and out)."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
NY = t87.NY
def at(): return (m[S['pxh']] - S['XMARGIN'] + m[S['pxl']] / 256, m[S['pyh']] - S['MARGIN'] + NY + m[S['pyl']] / 256)
m[S['mode']] = 0
b.adval[1] = 0xFF00; b.adval[2] = 0xFF00               # pushed up and left, but it's not on yet
h0 = m[S['ph']]; p0 = at(); hold(b, 20)
ok(m[S['ph']] == h0 and at() == p0, 'the joystick does nothing until a fire button is pressed')
b.adval[1] = b.adval[2] = 0x8000
b.fire = 2; hold(b, 3); b.fire = 0; hold(b, 3)          # fire 2: RETURN - and the joystick's on
ok(m[0x10FC] != 0, 'a fire button turns the joystick on')
m[S['mode']] = 0; h0 = m[S['ph']]
b.adval[1] = 0xFF00; hold(b, 4); b.adval[1] = 0x8000; hold(b, 2)
h1 = m[S['ph']]
b.adval[1] = 0x0100; hold(b, 4); b.adval[1] = 0x8000; hold(b, 2)
h2 = m[S['ph']]
print('    headings', h0, h1, h2)
ok(h1 == (h0 - 4) % 16 or h1 == (h0 - 5) % 16, 'left turns left')
ok(h2 == h0 or (h2 - h1) % 16 in (4, 5), 'right turns right')
p0 = at(); b.fire = 1; hold(b, 20); b.fire = 0; hold(b, 2); p1 = at()
d = abs(p1[0] - p0[0]) + abs(p1[1] - p0[1])
print('    walked', p0, p1)
ok(d > 0.5, 'fire 1 walks forward (test 28: drive on a button)')
p0 = at(); b.adval[2] = 0xFF00; hold(b, 20); b.adval[2] = 0x8000; hold(b, 2); p1 = at()
ok(p1 == p0, 'up on the stick no longer walks (it is the handbrake, a punch)')
# picking a lock: fire 1 is SPACE (test 29)
m[S['mode']] = 0; sl = 20
m[S['OTYPE'] + sl] = S['OB_CAR']; m[S['OXH'] + sl] = m[S['pxh']]; m[S['OYH'] + sl] = m[S['pyh']]
m[S['OXL'] + sl] = m[S['pxl']]; m[S['OYL'] + sl] = m[S['pyl']]; m[S['OLOCK'] + sl] = 1; m[S['ODRAWN'] + sl] = 0
m[S['wield']] = 0; m[S['pickreq']] = sl; hold(b, 3)
print('    picking', m[S['lpobj']])
b.fire = 1; hold(b, 2)
jk = m[0x10FB]; b.fire = 0; m[S['lpobj']] = 0xFF; m[S['OTYPE'] + sl] = 0; hold(b, 2)
ok(jk & 32 and not jk & 8, 'picking a lock: fire 1 presses SPACE (%02x)' % jk)
print('FAILS:', fails)
