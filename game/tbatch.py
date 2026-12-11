"""Vice87 0.16: the police see bad driving; killing people costs cred; taxi
shifts; cracking the safe on a heist."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
t87.KEY['SPACE'] = 99
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 40)
def objs(t): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == t]
def clear():
    for i in range(1, 24):
        if m[S['OTYPE'] + i] in (5, 6, 7, 8, 12): m[S['OTYPE'] + i] = 0
def slot():
    return [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
def cop_at(x, y):
    c = slot()
    for k, val in (('OTYPE', 5), ('OXH', x + 1), ('OXL', 0x80), ('OYH', y + 4), ('OYL', 0x80), ('OH', 0), ('ODRAWN', 0), ('OSPD', 0), ('ODMG', 0)):
        m[S[k] + c] = val
    m[SB['OLINK'] + c] = 255
    return c
def nostars():
    m[S['wanted']] = 0; m[SB['wantedt']] = 0; m[SB['wantedt'] + 1] = 0
# ---- crashing into traffic in front of the police ----
put(b, 24, 21, car=True); hold(b, 30); clear(); hold(b, 3)
t = slot()
for k, val in (('OTYPE', 7), ('OXH', 27), ('OXL', 0x80), ('OYH', 25), ('OYL', 0x80), ('OH', 0), ('OCOL', 1), ('ODRAWN', 0)):
    m[S[k] + t] = val
nostars()
m[S['bumpobj']] = t; m[S['lasthit']] = 40; hold(b, 2)
ok(v(b, 'wanted') == 0, 'a crash into traffic with no police about: no star')
m[S['angry']] = 255
c = cop_at(28, 21); hold(b, 4); nostars(); m[S['badt']] = 0
m[S['bumpobj']] = t; m[S['lasthit']] = 40; m[S['angry']] = 255; hold(b, 2)
ok(v(b, 'wanted') == 1, 'in front of the police: a star')
m[S['bumpobj']] = t; m[S['lasthit']] = 40; m[S['angry']] = 255; hold(b, 2)
ok(v(b, 'wanted') == 1, 'not another straight away')
m[S['badt']] = 0; m[S['wanted']] = 2
m[S['bumpobj']] = t; m[S['lasthit']] = 40; m[S['angry']] = 255; hold(b, 2)
ok(v(b, 'wanted') == 2, 'bad driving alone never gets you past two stars')
clear(); m[S['angry']] = 255; nostars(); hold(b, 5)
# ---- along the pavement in front of them ----
put(b, 23, 23, car=True); m[S['ph']] = 4; m[S['mh']] = 4; hold(b, 20); clear(); hold(b, 3)
c = cop_at(26, 24); hold(b, 3); nostars(); m[S['badt']] = 0
got = False
for i in range(40):
    m[S['ps']] = 40; m[S['pyl']] = 0x80; m[S['pyh']] = 23 + 4; hold(b, 1)    # (held on the pavement square)
    m[S['OTYPE'] + c] = 5; m[S['OSPD'] + c] = 0
    if v(b, 'wanted'): got = True; break
print('    star after', i, 'frames on the pavement')
ok(got, 'speeding along the pavement in front of the police: a star')
clear(); nostars(); hold(b, 5)
# ---- running someone over costs cred ----
put(b, 24, 21, car=True); hold(b, 20); clear(); hold(b, 3)
w = slot()
for k, val in (('OTYPE', 8), ('OXH', 26), ('OXL', 0x00), ('OYH', 25), ('OYL', 0x80), ('OH', 0), ('ODRAWN', 0)):
    m[S[k] + w] = val
m[SB['OPLAN'] + w] = 0xFE; m[SB['OTIM'] + w] = 0
set16(b, 'cred', 50)
m[S['ph']] = 0; m[S['mh']] = 0
for i in range(20):
    m[S['ps']] = 60; hold(b, 1)
    if m[S['OTYPE'] + w] != 8: break
hold(b, 2)
ok(m[S['OTYPE'] + w] != 8 and s16(b, 'cred') == 48, 'run someone over: cred -2 (police or not)')
# ---- taxi shifts ----
put(b, 49, 10, car=True); m[S['pcol']] = 5; hold(b, 10)
m[S['tfares']] = 4; m[S['toff']] = 0
for i in range(150):                           # a fare comes
    hold(b, 1)
    if v(b, 'jstate'): break
ok(v(b, 'jstate') == 1, 'a fare (the fifth)')
fo = v(b, 'fareobj')
fx = m[S['OXH'] + fo] * 256 + m[S['OXL'] + fo]; fy = m[S['OYH'] + fo] * 256 + m[S['OYL'] + fo]
m[S['pxh']] = (fx + 0x100) >> 8; m[S['pxl']] = (fx + 0x100) & 255; m[S['pyh']] = fy >> 8; m[S['pyl']] = fy & 255; m[S['ps']] = 0
for i in range(80):
    hold(b, 1); m[S['ps']] = 0
    if v(b, 'jstate') == 2: break
px, py = D.PLACES[v(b, 'fdest')][1]
m[S['pxh']] = px + 1; m[S['pxl']] = 0x80; m[S['pyh']] = py + 4; m[S['pyl']] = 0x80; m[S['ps']] = 0
hold(b, 20)
print('   ', panel(b, 1))
ok(v(b, 'jstate') == 0 and v(b, 'toff') == 1, 'the fifth fare paid: SHIFT OVER (off duty)')
hold(b, 200)
ok(v(b, 'jstate') == 0, 'off duty: no more fares')
t87.hold(b, 2, 'RET'); hold(b, 5); t87.hold(b, 2, 'RET'); hold(b, 10)
ok('OFF DUTY' in panel(b, 1), 'back in the cab: OFF DUTY: DO A JOB')
t87.hold(b, 2, 'RET'); hold(b, 5)
# another job done (a package job): back on duty
m[S['phonejob']] = 1
p0 = D.PHONES[0]; pj = D.JOBS[0][1]; assert pj[0] == D.PACKAGE
put(b, p0[0] + 1, p0[1]); hold(b, 3); put(b, *p0); hold(b, 10)
put(b, *dict(D.PLACES)[pj[1]]); hold(b, 10)
put(b, *dict(D.PLACES)[pj[2]]); hold(b, 10)
ok(v(b, 'jstate') == 0 and v(b, 'toff') == 0, 'another job done: back on duty')
nostars()
# ---- the safe ----
bj = D.JOBS[0][3]; assert bj[0] == D.HEIST
jobid = 3
bank = dict(D.PLACES)[bj[2]]
def heist_wait():
    put(b, *bank, car=True); hold(b, 20); clear(); hold(b, 3); nostars()
    m[S['job']] = jobid; m[S['jstate']] = 7; m[S['jx']] = bank[0]; m[S['jy']] = bank[1]
    m[SB['hwait']] = 250; m[SB['hwait'] + 1] = 0
    m[S['saferes']] = 0; m[S['safereq']] = 1; m[S['ps']] = 0
def play(good):
    for f in range(700):
        if v(b, 'lpobj') == 255 and f > 5: return f
        if v(b, 'lintro') == 0 and v(b, 'lpobj') == 0xFE:
            p = v(b, 'lpos'); tg = m[S['ltgt'] + v(b, 'lpin')]
            if ((p == tg) if good else abs(p - tg) > 2) and v(b, 'lkey') == 0:
                m[S['ps']] = 0; t87.hold(b, 1, 'SPACE'); hold(b, 1); continue
        m[S['ps']] = 0; hold(b, 1)
    return 700
heist_wait(); hold(b, 3)
ok(v(b, 'lpobj') == 0xFE and 'SAFE' in panel(b, 1), 'the crew inside: SAFE: SPACE CRACKS')
ok(9 <= v(b, 'ltime') <= 10, 'the safe clock: as long as the crew are inside (%d s)' % v(b, 'ltime'))
f = play(True); hold(b, 8)
ok(v(b, 'saferes') in (1, 4) and 'SAFE OPEN' in panel(b, 1), 'cracked it: SAFE OPEN! QUIET JOB')
for i in range(120):
    m[S['ps']] = 0; hold(b, 1)
    if v(b, 'jstate') == 8: break
print('    alarm after', i, 'frames; stars', v(b, 'wanted'))
ok(v(b, 'jstate') == 8 and i < 60 and v(b, 'wanted') == 1, 'out soon after, and only one star (a bank is three)')
heist_wait(); hold(b, 3)
f = play(False)
for i in range(20):
    m[S['ps']] = 0; hold(b, 1)
    if v(b, 'jstate') == 8: break
print('    fumbled: alarm after', i, 'frames; stars', v(b, 'wanted'))
ok(v(b, 'jstate') == 8 and v(b, 'wanted') == 3, 'fumbled it: the alarm at once, three stars')
heist_wait(); hold(b, 3)
for i in range(700):
    m[S['ps']] = 0; hold(b, 1)
    if v(b, 'jstate') == 8: break
print('    too slow: alarm after', i, 'frames; stars', v(b, 'wanted'))
ok(v(b, 'jstate') == 8 and v(b, 'wanted') == 3 and i > 200, 'the crew come out with nothing cracked: the alarm, three stars')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'sprites right')
print('FAILS:', fails)
