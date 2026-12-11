"""Test 32: a crew job's drop-off.  The crew are in the car they got into:
another car at the drop says NOT THE JOB CAR; parked and got back into, it's
theirs again.  The drop counts from the square next to it too (a parked car
can be sitting on the spot)."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
hold(b, 20)
def setup(pj):
    m[S['job']] = 2; m[S['jstate']] = 2; m[S['jtime']] = 90; m[S['pjob']] = pj
    m[S['mode']] = 1; m[S['ps']] = 0; m[S['wanted']] = 0
    m[S['jx']] = (m[S['ptx']] + 20) & 255
    hold(b, 2)
    m[S['jx']] = m[S['ptx']] + 1; m[S['jy']] = m[S['pty']]
def money(): return m[S['cred']] + 256 * m[S['cred'] + 1]
m[S['story']] = 2
setup(0); m[S['msgt']] = 0; c0 = money(); hold(b, 4)
print('    other car:', repr(ptext(b, 1)), 'jstate', v(b, 'jstate'))
ok(v(b, 'jstate') == 2 and money() == c0 and 'NOT THE J' in ptext(b, 1), 'another car at the drop: not the job car')
m[S['jstate']] = 0; m[S['jcar']] = 0xFF; hold(b, 30)
setup(1); m[S['msgt']] = 0; c0 = money(); hold(b, 4)
print('    crew car, a square off:', repr(ptext(b, 1)), 'jstate', v(b, 'jstate'), money() - c0)
ok(v(b, 'jstate') == 0 and money() > c0, 'the crew\'s car, a square from the spot: delivered')
# the crowbar taken in a bust, on the till job: Mariano has another
m[S['job']] = 0; m[S['jstate']] = 0; m[S['mode']] = 0; m[S['wanted']] = 0
for i in range(6): m[S['inv'] + i] = 0
m[S['wield']] = 0; m[S['story']] = 1; m[S['mstep']] = S['MBAR']
m[S['pxh']] = S['BARX'] + S['XMARGIN']; m[S['pyh']] = S['BARY'] - 1 + S['MARGIN']; m[S['ps']] = 0
m[S['msgt']] = 0; hold(b, 8)
print('    at Mariano:', repr(ptext(b, 1)), [m[S['inv'] + i] for i in range(6)])
ok(3 in [m[S['inv'] + i] for i in range(6)], 'no crowbar on the till job: Mariano gives another')
# SHIFT-f9 skips a mission: the till job done, paid, the next one
mc = m[S['mchain']]; m[S['story']] = 1; m[S['mstep']] = S['MBAR']; m[S['msgt']] = 0
hold(b, 3, 'SHIFT', 'F9'); hold(b, 3)
print('    skip:', repr(ptext(b, 1)), 'mchain', mc, '->', m[S['mchain']], 'story', m[S['story']])
ok(m[S['mchain']] == mc + 1, 'SHIFT-f9: the mission done, the next one')
m[S['pxh']] += 30; m[S['story']] = 2; m[S['mstep']] = 0; hold(b, 3)
hold(b, 3, 'SHIFT', 'F9'); hold(b, 3)
print('    skip, none on:', repr(ptext(b, 1)), m[S['trust']], m[S['mchain']])
ok(m[S['mchain']] == mc + 1 and m[S['trust']] == 100, 'SHIFT-f9 with none on: trust 100 (and once a press)')
# on foot on a tree: out to the nearest square you can stand on
TREES = (24, 25, 26, 27, 28)
spot = None
for yy in range(5, 75):
    for xx in range(5, 100):
        if tile_raw(b, xx, yy) == 24 and tile_raw(b, xx, yy + 1) in (5, 6):
            spot = (xx, yy); break
    if spot: break
print('    tree at', spot)
m[S['mode']] = 0; m[S['pxh']] = spot[0] + S['XMARGIN']; m[S['pyh']] = spot[1] - t87.NY + S['MARGIN']; m[S['pxl']] = 0x80; m[S['pyl']] = 0x80
hold(b, 6)
print('    now at', m[S['ptx']], m[S['pty']], 'tile', tile_raw(b, m[S['ptx']], m[S['pty']]))
ok((m[S['ptx']], m[S['pty']]) != spot and tile_raw(b, m[S['ptx']], m[S['pty']]) not in TREES, 'on foot in the trees: out of them')
# the arrow and the distance to somewhere over 127 rows away (test 31.4)
m[S['okstate']] = 1; m[S['story']] = 1; m[S['mstep']] = S['MOKHUNT']; m[S['okparts']] = 0b10111; m[S['okheld']] = 0
m[S['mode']] = 0; m[S['pxh']] = 40 + S['XMARGIN']; m[S['pyh']] = 10 - t87.NY + S['MARGIN']; m[S['msgt']] = 0
hold(b, 30)
pw = [m[S['pwant'] + 20 + i] for i in range(9, 12)]
print('    fuel can from the top:', pw, m[S['jx']], m[S['jy']])
ok(pw == [0x31, 0x36, SB['GL_N'] + 4] if 'GL_N' in SB else pw[:2] == [0x31, 0x36] and pw[2] == 0x84, 'far south: 16 (tens of squares), the arrow south')
# (test 33) f7: the satnav
m[S['okstate']] = 2; m[S['story']] = 2; m[S['mstep']] = 0; m[S['job']] = 0xFF; m[S['jstate']] = 0; m[S['navsel']] = 0
m[S['mode']] = 0; m[S['pxh']] = 60 + S['XMARGIN']; m[S['pyh']] = 140 - t87.NY + S['MARGIN']; m[S['msgt']] = 0
hold(b, 4); hold(b, 3, 'F7'); hold(b, 3)
print('    f7:', repr(ptext(b, 1)), m[S['navsel']], m[S['jx']], m[S['jy']], m[S['navf']])
ok(m[S['navsel']] == 1 and (m[S['jx']], m[S['jy']]) == (38, 142) and m[S['navf']] != 0 and 'MARIANO' in ptext(b, 1), 'f7: the satnav to Mariano')
m[S['msgt']] = 0; hold(b, 30)
pw = [m[S['pwant'] + 20 + i] for i in range(9, 12)]
print('    arrow', pw)
ok(pw[:2] == [0x30, 0x33], 'the distance to Mariano (22+2 squares: 03)')
for k in range(5): hold(b, 3, 'F7'); hold(b, 3)
print('    f7 x6:', repr(ptext(b, 1)), m[S['navsel']], m[S['navf']])
ok(m[S['navsel']] == 0 and m[S['navf']] == 0, 'f7 round to off')
# (33.5) off by itself: on arriving; on a new mission step
hold(b, 3, 'F7'); hold(b, 3)
ok(m[S['navsel']] == 1, 'f7: Mariano again')
m[S['pxh']] = 38 + S['XMARGIN']; m[S['pyh']] = 143 - t87.NY + S['MARGIN']; hold(b, 4)
ok(m[S['navsel']] == 0, 'there: the satnav goes off')
m[S['pxh']] = 60 + S['XMARGIN']; m[S['pyh']] = 140 - t87.NY + S['MARGIN']; hold(b, 4)
hold(b, 3, 'F7'); hold(b, 3)
m[S['mstep']] = 3; hold(b, 3)
ok(m[S['navsel']] == 0, 'a new mission step: the satnav goes off')
m[S['mstep']] = 0; hold(b, 2)
# (test 33) one who's had enough stays down; off screen, an ambulance; then gone
m[S['navsel']] = 0; m[S['story']] = 2; m[S['wanted']] = 0
m[S['mode']] = 0; m[S['pxh']] = 60 + S['XMARGIN']; m[S['pyh']] = 140 - t87.NY + S['MARGIN']; hold(b, 4)
k = 20
m[S['OTYPE'] + k] = S['OB_THUG']; m[S['ODMG'] + k] = 0x80; m[S['OTIM'] + k] = 250
m[S['OXH'] + k] = 62 + S['XMARGIN']; m[S['OYH'] + k] = 140 - t87.NY + S['MARGIN']; m[S['OXL'] + k] = 0x80; m[S['OYL'] + k] = 0x80
hold(b, 40)
print('    flattened:', m[S['OTYPE'] + k])
ok(m[S['OTYPE'] + k] == S['OB_HURT'], 'flattened: he stays down')
m[S['pxh']] = 47 + S['XMARGIN']; hold(b, 520)
ambs = [i for i in range(24) if m[S['OTYPE'] + i] == S['OB_CAR'] and m[S['OCOL'] + i] == S['AMBCOL']]
print('    out of sight a while:', m[S['OTYPE'] + k], 'ambulances', ambs, 'otim', m[S['OTIM'] + k], 'drawn', m[S['ODRAWN'] + k], 'ambobj', m[S['ambobj']], 'ptx', m[S['ptx']])
ok(ambs and m[S['OTYPE'] + k] == S['OB_HURT'], 'out of sight: an ambulance beside him')
hold(b, 650)
print('    later:', m[S['OTYPE'] + k])
ok(m[S['OTYPE'] + k] != S['OB_HURT'], 'later: he\'s been taken')
# (33.6) the jail break only when a crew's been left
m[S['phonejob']] = 4; hold(b, 2)
ok(m[S['phonejob']] == 5, 'phone 0 skips the jail break in its own turn')
print('FAILS:', fails); import sys; sys.exit(1 if fails else 0)
