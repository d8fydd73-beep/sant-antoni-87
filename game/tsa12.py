"""Sant Antoni: Mariano's first job (steal a car, pick him up, drive him to
the gang up north with no police on you); traffic turns round at a dead end
instead of driving into the sea, walkers keep out of the water; parked
vehicles sit off the road; a car bogs down on the red earth, the tractor
doesn't."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
import json
t87.SKIP_OPENING = False
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
hold(b, 20)
def put(x, y):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80
    m[S['ps']] = 0
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
def panel1(): return ptext(b, 1)
def walkers_at(pts):
    return [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_WALKER'] and
            (m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN']) in pts and m[SB['OPLAN'] + i] == 0xFE]
MX, MY = SC['MEETX'], SC['MEETY']
# meet Mariano without the bag: his job starts all the same
m[S['inv']] = 0
put(S['BARX'], S['BARY'] - 3); hold(b, 6)
put(S['BARX'], S['BARY'] - 1); hold(b, 6)
ok(v(b, 'story') == 1 and m[SC['mstep']] == 0, 'met Mariano: his first job (no bag to sell)')
# step 0: the arrow at the nearest parked car
put(60, 80); hold(b, 40)
jx, jy = v(b, 'jx'), v(b, 'jy')
cars = [(m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN']) for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_CAR']]
print('    arrow at', (jx, jy), 'parked cars', cars[:6])
ok((jx, jy) in cars, 'the arrow points at a parked car')
# in a car: step 1, pick him up
m[S['mode']] = 1; m[S['pcol']] = 0; hold(b, 4)
ok(m[SC['mstep']] == 1 and (v(b, 'jx'), v(b, 'jy')) == (S['BARX'], S['BARY']), 'in a car: now pick up Mariano')
put(S['BARX'], S['BARY'] - 6); hold(b, 6)
ok(len(walkers_at({(S['BARX'], S['BARY'])})) == 1, 'he waits outside his bar')
put(S['BARX'], S['BARY'] - 1); hold(b, 4)
ok(m[SC['mstep']] == S['MBOARD'] and 'GETS IN' in panel1(), 'stopped by him: he walks over')
mw = [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_WALKER'] and abs(m[S['OXH'] + i] - v(b, 'pxh')) < 2 and abs(m[S['OYH'] + i] - v(b, 'pyh')) < 3]
y0 = m[S['OYH'] + mw[0]] * 256 + m[S['OYL'] + mw[0]] if mw else 0
hold(b, 4)
y1 = m[S['OYH'] + mw[0]] * 256 + m[S['OYL'] + mw[0]] if mw else 0
print('    walking to the car:', hex(y0), '->', hex(y1))
ok(mw and y1 < y0, 'he walks up to the car')
hold(b, 30)
ok(m[SC['mstep']] == 2 and not walkers_at({(S['BARX'], S['BARY'])}), 'at the car: he gets in')
ok((v(b, 'jx'), v(b, 'jy')) == (MX, MY), 'the arrow at the gang\'s finca up north')
# out of the car: he walks off; the job's back to stealing a car
m[S['mode']] = 0; hold(b, 4)
ok(m[SC['mstep']] == 0, 'out of the car: Mariano walks home')
m[S['mode']] = 1; hold(b, 4)
put(S['BARX'], S['BARY'] - 6); hold(b, 6); put(S['BARX'], S['BARY'] - 1); hold(b, 40)
ok(m[SC['mstep']] == 2, 'picked up again')
# at the finca with a star: lose them first
hold(b, 70)
m[S['wanted']] = 1
put(MX, MY + 1); hold(b, 8)
print('    with a star:', repr(panel1()))
ok(v(b, 'story') == 1 and 'POLICIA' in panel1(), 'police on you: lose them first')
m[S['wanted']] = 0; hold(b, 4)
print('    there:', repr(panel1()), 'mstep', m[S['mstep']], 'marwalk', m[S['marwalk']])
ok(m[S['mstep']] == S['MALIGHT'] and m[S['marwalk']] < 24 and m[S['OTYPE'] + m[S['marwalk']]] == S['OB_WALKER'], 'stopped at the finca: Mariano gets out')
money = v(b, 'money') + 256 * m[S['money'] + 1]
hold(b, 30)
ok(len(walkers_at({(MX, MY)})) == 1, 'he walks over to the gang')
gang = walkers_at({(MX + 1, MY), (MX + 1, MY - 1), (MX + 1, MY + 1)})
print('    met:', repr(panel1()), 'money', money, 'gang', len(gang), 'story', v(b, 'story'), 'mstep', m[S['mstep']])
ok(len(gang) == 3 and v(b, 'story') == 1 and m[S['mstep']] == S['MERRGET'] and m[S['eitem']] == 5, 'met the gang: three at the gate, and their first job (a parcel)')
import gendata87 as GD
DX, DY = dict(GD.PLACES)['DOCKS']
ok((v(b, 'jx'), v(b, 'jy')) == (DX, DY), 'the arrow at the ferry (DOCKS)')
px, py = GD.PHONES[0]
m[S['mode']] = 0; put(px, py); hold(b, 6)
ok(v(b, 'jstate') == 0, 'no phones yet')
put(px + 3, py); hold(b, 70)
ok(m[S['marwalk']] == 255 and not walkers_at({(MX, MY)}), 'gone from the finca once you\'re away')
# the parcel lying at the ferry: walk onto it
put(DX, DY - 4); hold(b, 10)
items = [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_ITEM']]
ok(len(items) == 1 and m[S['OH'] + items[0]] == 5, 'a parcel lying at the ferry')
put(DX, DY); hold(b, 10)
ok(m[S['mstep']] == S['MERRBACK'] and 5 in list(m[S['inv']:S['inv'] + 6]), 'picked up: back to the gang')
put(MX + 1, MY - 6); hold(b, 20); put(MX, MY); hold(b, 8)
money2 = v(b, 'money') + 256 * m[S['money'] + 1]
print('    back:', repr(panel1()), money2 - money, 'story', v(b, 'story'))
ok(v(b, 'story') == 2 and money2 - money == 250 and 5 not in list(m[S['inv']:S['inv'] + 6]), 'the gang take it: +250, the phones on')
put(px, py); hold(b, 6)
ok('NOBODY' not in panel1(), 'the phones ring now')
m[S['jstate']] = 0
# mud: a car on the red earth crawls, on the road it doesn't; the tractor's at home
def topspeed(x, y, col, frames=40):
    m[S['mode']] = 1; m[S['pcol']] = col; put(x, y); m[S['ph']] = 0
    top = 0
    for k in range(frames):
        hold(b, 1, ':'); top = max(top, m[S['ps']] if m[S['ps']] < 128 else 0)
        m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']     # (stay put on that ground)
    return top
D = json.load(open('tiles_design.json'))
mud = topspeed(50, 10, 0); road = topspeed(40, 64, 0); tr = topspeed(50, 10, S['TRACTCOL'])
print('    top speed: car on the earth', mud, 'on the road', road, 'the tractor on the earth', tr)
ok(mud <= 27 and road > 60, 'a car bogs down on the red earth')
ok(tr == S['TRACTMAX'], 'the tractor doesn\'t')
track = topspeed(40, 14, 0)
print('    on a track', track)
ok(60 < track <= 83, 'a track slows a car a little')
m[S['mode']] = 0
# parked vehicles: none on a road square
ROADS = {S[n] for n in ('T_ROADJ', 'T_ROADV0', 'T_ROADV1', 'T_ROADH0', 'T_ROADH1')}
onroad = [p for p in D['parked'] if tile_raw(b, p[0], p[1]) in ROADS]
ok(not onroad, 'parked vehicles are off the road (%d on it)' % len(onroad))
# traffic and walkers never in the sea, round the harbour
inwater = []
for (x, y) in ((67, 82), (40, 80), (20, 78), (90, 86), (75, 90), (55, 95)):
    put(x, y); m[S['mode']] = 0
    for k in range(250):
        hold(b, 1)
        for i in range(1, 24):
            t = m[S['OTYPE'] + i]
            if t in (S['OB_TRAF'], S['OB_WALKER'], S['OB_COP']):
                ox, oy = m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN']
                if tile_at(b, ox, oy) == S['T_WATER']: inwater.append((t, ox, oy, k))
print('    in the water:', inwater[:5])
ok(not inwater, 'no traffic or walkers in the sea round the harbour')
# a car down the ferry stub turns round before the sea
put(60, 75)
sl = 22
m[S['OTYPE'] + sl] = S['OB_TRAF']; m[S['OCOL'] + sl] = 1; m[S['OH'] + sl] = 4
m[S['OXH'] + sl] = 63 + S['XMARGIN']; m[S['OXL'] + sl] = 0x80; m[S['OYH'] + sl] = 80 + S['MARGIN']; m[S['OYL'] + sl] = 0x80
m[SB['OPLAN'] + sl] = 0xFF; m[SB['OLAST'] + sl] = 80; m[SB['ORV'] + sl] = 0
maxy = 0; turned = False
for k in range(120):
    hold(b, 1)
    if m[S['OTYPE'] + sl] != S['OB_TRAF']: break
    maxy = max(maxy, m[S['OYH'] + sl] - S['MARGIN'])
    if m[S['OH'] + sl] == 12: turned = True
print('    down the stub: furthest y', maxy, 'turned', turned)
ok(turned and maxy <= 85 and tile_at(b, 63, maxy) != S['T_WATER'], 'at the end of the road it turns round (never into the sea)')
print('FAILS:', fails)
