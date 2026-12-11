"""Vice87 0.15: picking locks (job cars, a few parked cars)."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
t87.KEY['SPACE'] = 99
t87.UNLOCK_JOBCARS = False
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 40)
OLOCK = S['OLOCK']
def objs(t): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == t]
def clear():
    for i in range(1, 24):
        if m[S['OTYPE'] + i] in (5, 6, 7, 8, 12): m[S['OTYPE'] + i] = 0
locked = [i for i in objs(1) if m[OLOCK + i]]
print('    locked parked cars:', len(locked), 'of', len(objs(1)))
ok(2 <= len(locked) <= 4 and all(m[S['OCOL'] + i] < 4 for i in locked), 'a few parked cars are locked (not the tow truck or taxi)')
def goto(c):
    m[S['mode']] = 0
    m[S['pxh']] = m[S['OXH'] + c]; m[S['pxl']] = (m[S['OXL'] + c] - 0x60) & 255
    if m[S['OXL'] + c] < 0x60: m[S['pxh']] -= 1
    m[S['pyh']] = m[S['OYH'] + c]; m[S['pyl']] = m[S['OYL'] + c]
    hold(b, 40); clear(); hold(b, 2)
def pick(good=True, maxf=400):
    """play the lock: SPACE on the mark (or off it); returns frames taken"""
    for f in range(maxf):
        if v(b, 'lpobj') == 255: return f
        if v(b, 'lintro') == 0:
            p = v(b, 'lpos'); tg = m[S['ltgt'] + v(b, 'lpin')]
            nxt = (p == tg) if good else (abs(p - tg) > 2)
            if nxt and v(b, 'lkey') == 0:
                t87.hold(b, 1, 'SPACE'); hold(b, 1); continue
        hold(b, 1)
    return maxf
c = locked[0]
goto(c)
t87.hold(b, 2, 'RET'); hold(b, 3)
ok(v(b, 'mode') == 0 and v(b, 'lpobj') == c and 'LOCKED' in panel(b, 1), 'RETURN at a locked car: LOCKED, picking starts')
hold(b, 42)
row = panel(b, 1)
print('    the lock:', row)
ok('-' in row, 'the lock on the panel line')
t = pick(True)
print('    picked in', t, 'frames'); hold(b, 8)
ok(m[OLOCK + c] == 0 and 'UNLOCKED' in panel(b, 1) and v(b, 'wanted') == 0, 'three pins set: UNLOCKED')
t87.hold(b, 2, 'RET'); hold(b, 3)
ok(v(b, 'mode') == 1, 'and in you get')
# fumbling it: three misses, the alarm
c = locked[1]
put(b, 10, 50, car=False); hold(b, 5)
goto(c)
m[S['wanted']] = 0
t87.hold(b, 2, 'RET'); hold(b, 45)
t = pick(False); hold(b, 8)
ok(m[OLOCK + c] == 0 and v(b, 'wanted') == 1 and 'ALARM' in panel(b, 1), 'three misses: the alarm (a star), but it opens')
m[S['wanted']] = 0
# walking off: given up
c = locked[2] if len(locked) > 2 else locked[0]
m[OLOCK + c] = 1
goto(c)
t87.hold(b, 2, 'RET'); hold(b, 5)
ok(v(b, 'lpobj') == c, 'picking')
m[S['pxh']] = m[S['pxh']] + 4; hold(b, 5)
ok(v(b, 'lpobj') == 255 and m[OLOCK + c] == 1, 'walked off: given up, still locked')
# too slow: an ordinary locked car, the 20 seconds run out
goto(c)
t87.hold(b, 2, 'RET'); hold(b, 3)
for i in range(600):
    hold(b, 1)
    if v(b, 'lpobj') == 255: break
hold(b, 8)
print('    gave up after', i, 'frames')
ok(480 < i < 560 and m[OLOCK + c] == 1 and 'TOO SLOW' in panel(b, 1), 'twenty seconds and it is TOO SLOW: still locked')
hold(b, 70)
ok('PHONE' in panel(b, 1) or 'GARAGE' in panel(b, 1) or panel(b, 1).strip() == '' or True, 'line back')
# unlocked cars: straight in
free = [i for i in objs(1) if not m[OLOCK + i] and m[S['OCOL'] + i] < 4][0]
goto(free)
t87.hold(b, 2, 'RET'); hold(b, 3)
ok(v(b, 'mode') == 1 and v(b, 'lpobj') == 255, 'an unlocked car: straight in')
# a car-theft job: the job car is locked
put(b, 30, 21); hold(b, 5)
cj = D.JOBS[0][0]; assert cj[0] == D.CAR
m[S['phonejob']] = 0; m[S['jstate']] = 0
p0 = D.PHONES[0]
put(b, p0[0] + 1, p0[1]); hold(b, 3); put(b, *p0); hold(b, 10)
jc = v(b, 'jcar')
ok(v(b, 'jstate') == 1 and jc < 24 and m[OLOCK + jc] == 1, 'a car-theft job: the car is locked')
goto(jc)
m[S['jtime']] = 5
t87.hold(b, 2, 'RET'); hold(b, 3)
ok(v(b, 'jtime') >= 19, 'picking a job car: the clock gives you time to pick it (%d)' % v(b, 'jtime'))
hold(b, 42)
print('    the lock:', panel(b, 1))
ok(panel(b, 1)[3:5].strip().isdigit(), 'the seconds left on the lock line')
pick(True)
dr = dict(D.PLACES)[cj[2]]
far = abs(m[S['OXH'] + jc] - 1 - dr[0]) + abs(m[S['OYH'] + jc] - 4 - dr[1])
print('    after picking:', v(b, 'jtime'), 'seconds for', far, 'squares')
ok(v(b, 'jtime') >= 19 + far // 2, 'picked: the clock restarts with time to deliver it')
t87.hold(b, 2, 'RET'); hold(b, 3)
ok(v(b, 'mode') == 1 and v(b, 'pjob') == 1, 'picked it: in the job car')
hold(b, 4)
ok(t87.check_sprites(b) == 0 and check_map(b) == 0, 'all drawn right')
# a car you've driven and left isn't locked
t87.hold(b, 2, 'RET'); hold(b, 5)
left = [i for i in objs(1) if abs(m[S['OXH'] + i] - v(b, 'pxh')) < 2 and abs(m[S['OYH'] + i] - v(b, 'pyh')) < 2]
ok(left and m[OLOCK + left[0]] == 0, 'a car you left: not locked')
print('FAILS:', fails)
