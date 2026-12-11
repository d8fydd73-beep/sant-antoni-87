"""Vice87 0.14.2: time after a respray; getaway crew walk out (and one star);
road rage runs you over on foot; carjacked drivers fight back."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 40)
def objs(t): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == t]
def pos(i): return (m[S['OXH'] + i] * 256 + m[S['OXL'] + i], m[S['OYH'] + i] * 256 + m[S['OYL'] + i])
def clear():
    for i in range(1, 24):
        if m[S['OTYPE'] + i] in (5, 6, 7, 8, 12): m[S['OTYPE'] + i] = 0
def slot():
    return [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
# ---- a hot car, the clock nearly gone when it's resprayed ----
hj = D.JOBS[1][1]
m[S['phonejob'] + 1] = 1
p1 = D.PHONES[1]
put(b, p1[0] + 1, p1[1]); hold(b, 3); put(b, *p1); hold(b, 10)
pk = dict(D.PLACES)[hj[1]]; dr = dict(D.PLACES)[hj[2]]
put(b, *pk); hold(b, 3); t87.hold(b, 2, 'RET'); hold(b, 5)
gar = D.GARAGES[b.roms[t87.BANKB][SB['jobgar'] - 0x8000 + 6]]
m[S['jtime']] = 3
put(b, *gar, car=True); hold(b, 10)
far = abs(dr[0] - gar[0]) + abs(dr[1] - gar[1])
print('    after the respray', v(b, 'jtime'), 'seconds for', far, 'squares')
ok(v(b, 'jstate') == 2 and v(b, 'jtime') >= 18 + far // 2, 'resprayed: time enough to deliver it')
put(b, *dr, car=True); hold(b, 10)
ok(v(b, 'jstate') == 0, 'delivered')
# ---- a getaway: the crew walk out and get in; the police saw ----
m[S['wanted']] = 0
m[S['phonejob']] = 2
assert D.JOBS[0][2][0] == D.TAXI
p0 = D.PHONES[0]
put(b, p0[0] + 1, p0[1]); hold(b, 3); put(b, *p0); hold(b, 10)
ok(v(b, 'jstate') == 1 and 'GETAWAY' in panel(b, 1), 'getaway job taken')
pk = dict(D.PLACES)[D.JOBS[0][2][1]]; dr = dict(D.PLACES)[D.JOBS[0][2][2]]
print('    a getaway from', D.JOBS[0][2][1], 'to', D.JOBS[0][2][2], abs(pk[0] - dr[0]) + abs(pk[1] - dr[1]), 'squares')
put(b, *pk, car=True); m[S['ps']] = 0; hold(b, 3)
clear(); hold(b, 3)
crew = v(b, 'fareobj')
ok(crew < 24 and m[S['OTYPE'] + crew] == 11 and v(b, 'jstate') == 1, 'stopped there: one of the crew comes out')
walked = False; c0 = pos(crew)
for i in range(80):
    m[S['ps']] = 0; hold(b, 1)
    if m[S['OTYPE'] + crew] == 11 and pos(crew) != c0: walked = True
    if v(b, 'jstate') == 2: break
ok(walked and v(b, 'jstate') == 2 and v(b, 'wanted') == 1, 'they walk to the car and get in; one star')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'drawn right')
m[S['wanted']] = 0; m[S['jstate']] = 0
# ---- road rage on foot: run over, a heart gone ----
put(b, 24, 21); hold(b, 20); clear(); hold(b, 3)
c = slot()
for k, val in (('OTYPE', 7), ('OXH', 25), ('OXL', 0x40), ('OYH', 25), ('OYL', 0x80), ('OH', 8), ('OCOL', 1), ('ODMG', 0), ('ODRAWN', 0), ('OSPD', 40)):
    m[S[k] + c] = val
m[SB['OLINK'] + c] = 255; m[SB['ORV'] + c] = 0
m[S['angry']] = c; m[S['angryt']] = 100; m[SB['ramt']] = 0
h0 = v(b, 'health'); hold(b, 3)
ok(v(b, 'health') == h0 - 1 and 'RUN OVER' in panel(b, 1).replace('0', 'O'), 'the angry driver runs you over: a heart')
m[S['angry']] = 255; m[S['OTYPE'] + c] = 0; m[S['health']] = 4; hold(b, 3)
# ---- a driver who fights back: punches you on foot ----
put(b, 24, 21); hold(b, 10); clear(); hold(b, 3)
t = slot()
for k, val in (('OTYPE', 12), ('OXH', 25), ('OXL', 0xF0), ('OYH', 25), ('OYL', 0x80), ('OH', 8), ('ODRAWN', 0), ('OFRM', 0), ('OSPD', 0), ('OKEYS', 0)):
    m[S[k] + t] = val
for k in ('ORV', 'OSTUCK'): m[SB[k] + t] = 0
m[SB['OTIM'] + t] = 250; m[SB['OLINK'] + t] = 255; m[S['punt']] = 0
h0 = v(b, 'health')
for i in range(60):
    hold(b, 1)
    if v(b, 'health') < h0: break
ok(v(b, 'health') == h0 - 1, 'he comes at you and hits you: a heart (%d frames)' % i)
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'drawn right')
m[S['health']] = 4
# in his car, nearly stopped: he has you out and drives off in it, after you
clear(); put(b, 24, 21, car=True); m[S['pcol']] = 2; hold(b, 10)
t = slot()
for k, val in (('OTYPE', 12), ('OXH', 25), ('OXL', 0x80), ('OYH', 26), ('OYL', 0x00), ('OH', 12), ('ODRAWN', 0), ('OFRM', 0), ('OSPD', 0), ('OKEYS', 0)):
    m[S[k] + t] = val
m[SB['OTIM'] + t] = 250; m[S['angry']] = 255
for k in ('ORV', 'OSTUCK'): m[SB[k] + t] = 0
m[SB['OLINK'] + t] = 255
for i in range(90):
    m[S['ps']] = 0; hold(b, 1)
    if v(b, 'mode') == 0: break
hold(b, 6); a = v(b, 'angry')
print('   ', panel(b, 1), a, a < 24 and (m[S['OTYPE'] + a], m[S['OCOL'] + a]), m[S['OTYPE'] + t])
ok(v(b, 'mode') == 0 and a < 24 and m[S['OTYPE'] + a] == 7 and m[S['OCOL'] + a] == 2 and m[S['OTYPE'] + t] != 12, 'he takes his car back, and comes after you in it')
hold(b, 4)
ok(t87.check_sprites(b) == 0 and check_map(b) == 0, 'drawn right')
# run him over instead: he's down
m[S['angry']] = 255; clear()
put(b, 24, 21, car=True); hold(b, 10)
t = slot()
for k, val in (('OTYPE', 12), ('OXH', 26), ('OXL', 0x40), ('OYH', 25), ('OYL', 0x80), ('OH', 8), ('ODRAWN', 0)):
    m[S[k] + t] = val
m[SB['OTIM'] + t] = 200; m[S['ODMG'] + t] = 0   # (standing: one on the ground isn't run over since 0.17)
m[S['ph']] = 0; m[S['mh']] = 0
for i in range(20):
    m[S['ps']] = 60; hold(b, 1)
    if m[S['OTYPE'] + t] != 12: break
ok(m[S['OTYPE'] + t] != 12, 'or run him down')
# carjacking: about half the drivers fight back
kinds = []
for n in range(8):
    put(b, 24, 21, car=True); hold(b, 3); clear()
    m[S['jacked']] = 1; hold(b, 1)
    kinds.append(12 in [m[S['OTYPE'] + i] for i in range(1, 24)])
    print('     ', [m[S['OTYPE'] + i] for i in range(1, 24) if m[S['OTYPE'] + i] > 1], v(b, 'jacked'))
    clear(); hold(b, 2)
print('    fought back', sum(kinds), 'of', len(kinds))
ok(0 < sum(kinds) < len(kinds), 'some run off, some fight back')
print('FAILS:', fails)
