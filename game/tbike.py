"""Vice87 0.19: motorbikes - quicker away, nimbler, worse crashes; a hard
crash throws you off (WASTED, the hospital)."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 40)
BIKE = S['BIKECOL']
def tile(i): return (m[S['OXH'] + i] - 1, m[S['OYH'] + i] - 4)
bikes = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 1 and m[S['OCOL'] + i] == BIKE]
ok(sorted(tile(i) for i in bikes) == [(39, 18), (46, 46)], 'two motorbikes parked %s' % [tile(i) for i in bikes])
c = bikes[0]
m[S['mode']] = 0
m[S['pxh']] = m[S['OXH'] + c]; m[S['pxl']] = (m[S['OXL'] + c] - 0x60) & 255
m[S['pyh']] = m[S['OYH'] + c]; m[S['pyl']] = m[S['OYL'] + c]
hold(b, 20)
ok(t87.check_sprites(b) == 0, 'drawn right (bank C)')
t87.hold(b, 2, 'RET'); hold(b, 8)
ok(v(b, 'mode') == 1 and v(b, 'pcol') == BIKE, 'on it')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'you on it drawn right')

def run(col, keys, frames, ph=12, x=29, y=40):
    put(b, x, y, car=True, col=col); m[S['ph']] = ph; m[S['mh']] = ph; m[S['pdmg']] = 0; hold(b, 3)
    t87.hold(b, frames * 2, *keys)
    return v(b, 'ps'), v(b, 'ph')
# pulling away (north up the x 29 road)
pc, _ = run(0, [':'], 12); pb, _ = run(BIKE, [':'], 12)
ok(pb > pc, 'quicker away: %d after 12 frames (a car %d)' % (pb, pc))
# turning at speed
def turns(col):
    put(b, 29, 44, car=True, col=col); m[S['ph']] = 12; m[S['mh']] = 12; hold(b, 2)
    m[S['ps']] = 40; t87.hold(b, 8, 'X')
    return (v(b, 'ph') - 12) & 15
tc = turns(0); tb = turns(BIKE)
ok(tb > tc, 'nimbler: %d sixteenths in 4 frames (a car %d)' % (tb, tc))
def turns_at(col, speed):
    put(b, 29, 44, car=True, col=col); m[S['ph']] = 12; m[S['mh']] = 12; hold(b, 2)
    m[S['ps']] = speed; t87.hold(b, 8, 'X')
    return (v(b, 'ph') - 12) & 15
fb = turns_at(BIKE, 96); fc = turns_at(0, 96)
ok(fb == fc, 'steadier when fast: at 96 it turns like a car (%d, a car %d)' % (fb, fc))
# engine note: higher
put(b, 29, 40, car=True, col=0); m[S['ph']] = 12; hold(b, 6); ec = m[SB['engl']] + 256 * m[SB['engl'] + 1]
put(b, 29, 40, car=True, col=BIKE); m[S['ph']] = 12; hold(b, 6); eb = m[SB['engl']] + 256 * m[SB['engl'] + 1]
ok(eb < ec * 0.6, 'higher engine note (period %d, a car %d)' % (eb, ec))
# crashes: straight into the side of a block at speed
def crash(col, speed):
    m[S['health']] = 4; m[S['lives']] = 3
    put(b, 29, 39, car=True, col=col); m[S['ph']] = 0; m[S['mh']] = 0; m[S['pdmg']] = 0; hold(b, 3)
    for i in range(40):
        m[S['ps']] = speed; m[S['mh']] = 0
        hold(b, 1)
        if v(b, 'pdmg') or v(b, 'mode') == 0: break
    return v(b, 'pdmg'), v(b, 'mode'), v(b, 'lives')
dc = crash(0, 48); db = crash(BIKE, 48)
print('    crash at 48: car', dc, 'bike', db)
ok(db[0] == 2 * dc[0] and db[0] > 0 and db[1] == 1, 'a crash at 48: twice the damage (%d, a car %d)' % (db[0], dc[0]))
dc = crash(0, 100)
ok(dc[1] == 1 and dc[2] == 3, 'a car at 100: still in it')
nw = len([i for i in range(1, 24) if m[S['OTYPE'] + i] == 9])
db = crash(BIKE, 96); hold(b, 4)
ok(db[1] == 1 and db[2] == 3 and db[0] >= 10, 'a motorbike at 96: still on it, %d damage' % db[0])
dc = crash(0, 96)
ok(db[0] == 2 * dc[0], '... twice a car\'s (%d)' % dc[0])
db = crash(BIKE, 112); hold(b, 6)
ok(db[1] == 0 and db[2] == 2 and 'WASTED' in panel(b, 1), 'a motorbike flat out (112): thrown off, WASTED')
ok(abs(v(b, 'ptx') - dict(D.PLACES)['HOSPITAL'][0]) <= 2 and abs(v(b, 'pty') - dict(D.PLACES)['HOSPITAL'][1]) <= 2, 'out of the hospital')
ok(len([i for i in range(1, 24) if m[S['OTYPE'] + i] == 9]) == nw, 'no burnt-out car left where it crashed')
# written off by damage (not so fast): a heart, nothing left of it
m[S['health']] = 4; m[S['lives']] = 3
put(b, 29, 39, car=True, col=BIKE); m[S['ph']] = 0; hold(b, 3)
m[S['pdmg']] = 30
for i in range(40):
    m[S['ps']] = 48; m[S['mh']] = 0; hold(b, 1)
    if v(b, 'mode') == 0: break
ok(v(b, 'mode') == 0 and v(b, 'lives') == 3 and v(b, 'health') == 3, 'written off at 48: off it, a heart')
ok(len([i for i in range(1, 24) if m[S['OTYPE'] + i] == 9]) == nw, 'and no wreck left')
# the police and traffic still drive like cars when you're on a bike
print('FAILS:', fails)
