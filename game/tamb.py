"""Vice87 0.18: the ambulance - calls, patients, the hospital; anyone left
lying in the road can be picked up."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 40)
AMB = S['AMBCOL']; HURT = 13
def clear():
    for i in range(1, 24):
        if m[S['OTYPE'] + i] in (5, 6, 7, 8, 11, 12, 13): m[S['OTYPE'] + i] = 0
def objs(t): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == t]
def slot():
    return [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
def tile(i): return (m[S['OXH'] + i] - (S['XMARGIN'] if 'XMARGIN' in S else 1), m[S['OYH'] + i] - (S['MARGIN'] if 'MARGIN' in S else 4))
hosp = dict(D.PLACES)['HOSPITAL']
# ---- parked by the hospital, drawn from bank C ----
amb = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 1 and m[S['OCOL'] + i] == AMB]
ok(len(amb) == 1 and tile(amb[0]) == (69, 25), 'the ambulance parked by the hospital %s' % [tile(i) for i in amb])
put(b, 68, 22); hold(b, 20)
ok(t87.check_sprites(b) == 0, 'drawn right (its picture from bank C)')
# get in it
c = amb[0]
m[S['mode']] = 0
m[S['pxh']] = m[S['OXH'] + c]; m[S['pxl']] = (m[S['OXL'] + c] - 0x60) & 255
m[S['pyh']] = m[S['OYH'] + c]; m[S['pyl']] = m[S['OYL'] + c]
hold(b, 20)
t87.hold(b, 2, 'RET'); hold(b, 10)
ok(v(b, 'mode') == 1 and v(b, 'pcol') == AMB and 'AMBULANCE' in panel(b, 1), 'in it: AMBULANCE: ON CALL')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'you in it drawn right')
# ---- a call ----
m[S['wanted']] = 0
put(b, 63, 30, car=True, col=AMB); hold(b, 3); clear()
for i in range(160):
    hold(b, 1)
    if v(b, 'jstate'): break
p = v(b, 'ambobj')
print('    a call after', i, 'frames:', tile(p) if p < 24 else p)
ok(v(b, 'jstate') == 1 and v(b, 'job') == SB['AMBJOB'] and p < 24 and m[S['OTYPE'] + p] == HURT, 'a call: someone hurt')
hold(b, 8)
ok('EMERGENCY' in panel(b, 1), 'EMERGENCY! on the panel')
far = abs(tile(p)[0] - 63) + abs(tile(p)[1] - 30)
ok(far >= 7, 'a few blocks away (%d squares)' % far)
ok(m[SB['sirv']] < 15, 'the siren going (volume %d)' % m[SB['sirv']])
# there: stop beside them
put(b, *tile(p), car=True, col=AMB); hold(b, 3)
ok(v(b, 'jstate') == 2 and v(b, 'pats') == 1 and m[S['OTYPE'] + p] != HURT and (v(b, 'jx'), v(b, 'jy')) == hosp, 'stopped beside them: aboard, to the hospital')
hold(b, 8)
ok('HOSPITAL' in panel(b, 1), 'TO HOSPITAL! on the panel')
jt = v(b, 'jtime'); print('    %d seconds to get there' % jt)
mon = w16(b, 'money'); c0 = s16(b, 'cred')
put(b, *hosp, car=True, col=AMB); hold(b, 3)
got = w16(b, 'money') - mon
ok(v(b, 'jstate') == 0 and got >= 50 and s16(b, 'cred') >= c0 + 3, 'at the hospital: paid £%d, cred +%d' % (got, s16(b, 'cred') - c0))
hold(b, 8)
ok('SAVED' in panel(b, 1) or 'PROMOTED' in panel(b, 1), 'PATIENT SAVED!')
# ---- knocked down hard: left lying; picked up ----
put(b, 63, 30, car=True, col=AMB); hold(b, 3); clear(); m[S['ambt']] = 0
w = slot()
for k, val in (('OTYPE', 8), ('OXH', m[S['pxh']]), ('OXL', m[S['pxl']]), ('OYH', m[S['pyh']]), ('OYL', m[S['pyl']]), ('OH', 4), ('ODRAWN', 0), ('OSPD', 0)):
    m[S[k] + w] = val
m[S['OTIM'] + w] = 24
m[S['ps']] = 70; hold(b, 1); m[S['ps']] = 0
ok(m[S['OTYPE'] + w] == HURT, 'run down at speed: left lying in the road')
hold(b, 6)
ok(t87.check_sprites(b) == 0, 'drawn lying')
hold(b, 3)
ok(v(b, 'pats') == 1 and v(b, 'jstate') == 2, 'stopped by them in the ambulance: aboard')
# ---- out of the ambulance with a patient: lost ----
t87.hold(b, 4, 'RET'); hold(b, 8)
ok(v(b, 'mode') == 0 and v(b, 'jstate') == 0 and 'LOST' in panel(b, 1), 'out of it: PATIENT LOST')
# ---- someone lying about, not in the ambulance: left there, cleared when far ----
clear(); put(b, 24, 21); hold(b, 5)
h = slot()
for k, val in (('OTYPE', HURT), ('OXH', 26), ('OXL', 0x80), ('OYH', 25), ('OYL', 0x80), ('OH', 0), ('ODRAWN', 0)):
    m[S[k] + h] = val
hold(b, 10)
ok(m[S['OTYPE'] + h] == HURT, 'someone lying there stays')
put(b, 60, 40); hold(b, 30)
ok(m[S['OTYPE'] + h] == 0, 'cleared away once you\'re far off')
print('FAILS:', fails)
