"""Sant Antoni (test 27): the jail break - on the run with the crew, the arrow
points up to Pepe's finca; there the police don't follow up the drive and
the stars go; then on to the hideout."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m; SC = b.SC if hasattr(b, 'SC') else S
hold(b, 20)
NY = t87.NY
JAIL = 4
def put(x, y):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y - NY + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80; m[S['ps']] = 0
m[S['job']] = JAIL; m[S['jstate']] = 3; m[S['wanted']] = 4; m[S['mode']] = 1; m[S['pcol']] = 0; m[S['pjob']] = 1
hold(b, 3)
print('    target', m[S['jx']], m[S['jy']], 'state', m[S['jstate']])
ok((m[S['jx']], m[S['jy']]) == (63, 37) and m[S['jstate']] == 3, "on the run from the jail break: the arrow at Pepe's finca")
# at the finca: a police car coming up the drive, out of sight, gives up
put(63, 37)
for k in range(30): hold(b, 1); m[S['wanted']] = max(m[S['wanted']], 1) if k < 25 else m[S['wanted']]
sl = 20
m[S['OTYPE'] + sl] = S['OB_COP']; m[S['OXH'] + sl] = 63 + S['XMARGIN']; m[S['OYH'] + sl] = 16 - NY + S['MARGIN']; m[S['ODRAWN'] + sl] = 0
hold(b, 2)
ok(m[S['OTYPE'] + sl] == 0, 'a police car up the drive gives up')
m[S['wanted']] = 4
w = []
for k in range(400):
    hold(b, 1); w.append(m[S['wanted']])
    if m[S['jstate']] != 3: break
print('    stars', w[0], w[len(w)//2], w[-1], 'after', len(w), 'frames; state', m[S['jstate']], 'target', m[S['jx']], m[S['jy']])
ok(w[-1] == 0 and m[S['jstate']] == 2 and m[S['job']] == JAIL and (m[S['jx']], m[S['jy']]) != (63, 37), 'the stars go one by one; then on to the hideout')
# afterwards: Pepe's met - his finca's a place to lie low any time
ok(m[S['gmet']] & 0x80, "met Pepe")
m[S['job']] = 0xFF; m[S['jstate']] = 0
for k in range(3): put(40, 100); hold(b, 1)
m[S['wanted']] = 3; hold(b, 80)
ok(m[S['wanted']] >= 2, 'away from the finca the stars stay')
put(63, 37)
for k in range(300):
    hold(b, 1)
    if m[S['wanted']] == 0: break
print('    lay low again: frames', k)
ok(m[S['wanted']] == 0, "any time after, lying low at Pepe's loses the stars")
print('FAILS:', fails)
