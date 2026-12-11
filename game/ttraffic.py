"""Vice87 0.8: traffic and people walking.  Cars stay in their lanes on the
roads, people on the pavements; carjacking; running people over."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
import preview87 as PV
b, r = t87.start()
S = b.S; m = b.m; SB = b.SB
hold(b, 40)
def objs(t): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == t]
def pos(i): return ((m[S['OXH'] + i] - 1) * 256 + m[S['OXL'] + i]) / 256, ((m[S['OYH'] + i] - 4) * 256 + m[S['OYL'] + i]) / 256
badlane = badwalk = 0; seen_t = set(); seen_w = set(); maxt = maxw = 0; moved = 0; turns = 0
last = {}
put(b, 30, 22)            # on foot by the police station
import random
random.seed(3)
for f in range(1500):
    if f % 300 == 0:
        x, y = random.choice([(30, 22), (45, 15), (20, 40), (60, 44), (50, 9)])
        put(b, x, y)
    hold(b, 1)
    T = objs(7); W = objs(8)
    maxt = max(maxt, len(T)); maxw = max(maxw, len(W))
    for i in T:
        seen_t.add((i, m[S['OXH'] + i], m[S['OYH'] + i]))
        x, y = pos(i); tx, ty = int(x), int(y)
        if PV.tile(tx, ty) > 4: badlane += 1
        h = m[S['OH'] + i]
        if i in last and last[i][2] != h: turns += 1
        if i in last and (abs(last[i][0] - x) + abs(last[i][1] - y)) > 0: moved += 1
        # lane: east in row MOD 7 = 0, west 1, south column 1, north 0 (allowing for turning in a junction)
        lane = {0: (ty % 7 == 0), 8: (ty % 7 == 1), 4: (tx % 7 == 1), 12: (tx % 7 == 0)}[h]
        inj = tx % 7 < 2 and ty % 7 < 2
        if not lane and not inj and not m[SB['ORV'] + i] and i != m[S['angry']] and m[SB['OPLAN'] + i] != 0xFE: badlane += 1   # (not going round you, raging or pulled over)
        last[i] = (x, y, h)
    for i in W:
        x, y = pos(i)
        if m[SB['OPLAN'] + i] != 0xFE and PV.tile(int(x), int(y)) != 5: badwalk += 1
show(b, 'traffic')
print('    most cars at once', maxt, 'people', maxw, 'car moves', moved, 'turns', turns)
ok(maxt >= 3 and maxw >= 2, 'traffic and people turn up')
ok(moved > 2000 and turns > 10, 'the cars drive and turn')
ok(badlane == 0, 'cars on the roads, in their lanes (%d wrong)' % badlane)
ok(badwalk == 0, 'people on the pavements (%d wrong)' % badwalk)
b.verbose = True; cm = check_map(b); cs = t87.check_sprites(b); b.verbose = False
ok(cm == 0 and cs == 0, 'map and sprites right (%d, %d)' % (cm, cs))
if cm: print([(i, m[S['OTYPE']+i], pos(i), m[S['ODRAWN']+i]) for i in range(1,24) if m[S['OTYPE']+i] >= 4])

# carjacking: stand by a traffic car and press RETURN
T = objs(7)
c = T[0]
x, y = pos(c)
m[S['wanted']] = 0
for k in ('OXL', 'OYL'): pass
put(b, int(x), int(y) + 0)
m[S['pxl']] = m[S['OXL'] + c]; m[S['pxh']] = m[S['OXH'] + c]
m[S['pyl']] = (m[S['OYL'] + c] + 0x60) & 255; m[S['pyh']] = m[S['OYH'] + c] + (1 if m[S['OYL'] + c] + 0x60 > 255 else 0)
nw = len(objs(8))
t87.hold(b, 2, 'RET'); hold(b, 3)
show(b, 'carjack')
ok(v(b, 'mode') == 1, 'RETURN by a traffic car: you take it')
ok(any(m[SB['OTIM'] + i] > 0 or m[SB['OPLAN'] + i] == 0xFE for i in objs(8)) or len(objs(12)) > 0, 'the driver runs off (or fights back)')
# running somebody over
W = objs(8) + objs(12)
w = W[0]
if m[S['OTYPE'] + w] == 12: m[SB['OTIM'] + w] = 200     # (a fighter on his feet: one lying down isn't run over since 0.17)
m[S['pxl']] = m[S['OXL'] + w]; m[S['pxh']] = m[S['OXH'] + w]; m[S['pyl']] = m[S['OYL'] + w]; m[S['pyh']] = m[S['OYH'] + w]
m[S['ph']] = m[S['OH'] + w]; m[S['ps']] = 60; m[S['mode']] = 1     # (onto the pavement, at speed)
hold(b, 1)
for i in range(6):
    m[S['ps']] = 60; t87.hold(b, 2, ':')
ok(m[S['OTYPE'] + w] not in (8, 12), 'run over: gone')

# boxed in by traffic: you can still drive away from a car you're touching
for i in objs(7) + objs(8): m[S['OTYPE'] + i] = 0
hold(b, 2)
put(b, 29, 14, car=True); m[S['ph']] = 12; hold(b, 3)          # on the north-south road at x 29 (MOD 7 = 1), facing up
def mk(slot, x, y, h):
    m[S['OTYPE'] + slot] = 7; m[S['OCOL'] + slot] = 1
    m[S['OXH'] + slot] = x + 1; m[S['OXL'] + slot] = 0x80
    m[S['OYH'] + slot] = y + 4; m[S['OYL'] + slot] = 0x80
    m[S['OH'] + slot] = h; m[S['ODRAWN'] + slot] = 0; m[SB['OPLAN'] + slot] = 0xFF; m[SB['OTIM'] + slot] = 0
mk(20, 29, 13, 4)          # right in front of you (south-bound, facing you)
m[S['OYL'] + 20] = 0x30    # touching
y0 = v(b, 'pyh') * 256 + v(b, 'pyl')
t87.hold(b, 30, '/')       # reverse away
y1 = v(b, 'pyh') * 256 + v(b, 'pyl')
ok(y1 > y0 + 64, 'touching a car: you can still back away (%d)' % (y1 - y0))
t87.hold(b, 30, ':')       # and you can't drive into it
y2 = v(b, 'pyh') * 256 + v(b, 'pyl')
ok(y2 > (m[S['OYH'] + 20] * 256 + m[S['OYL'] + 20]), 'but not through it')
# a car held up by you waits (no turning round in front of you)
h0 = m[S['OH'] + 20]; x0 = m[S['OXH'] + 20]
turned = False; went_round = False
for i in range(120):
    hold(b, 1)
    if m[S['OTYPE'] + 20] == 7 and m[S['OH'] + 20] == (h0 + 8) & 15 and abs(m[S['OXH'] + 20] - x0) <= 1: turned = True   # (in front of you, not at a junction further on)
    if m[SB['ORV'] + 20]: went_round = True
print('    went round you:', went_round)
ok(not turned, 'a car held up by you waits or goes round you: never turns round in front of you')

# after a respray the police don't know the car for a few seconds
m[S['OTYPE'] + 20] = 0
g = D.GARAGES[0]
m[S['wanted']] = 2; set16(b, 'money', 500)
put(b, *g, car=True); hold(b, 10)
ok(v(b, 'wanted') == 0 and m[SB['bumpt']] > 90, 'respray: stars gone, and bumping the police won\'t count for a while')
print('FAILS:', fails)
