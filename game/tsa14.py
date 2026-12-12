"""Sant Antoni: the crowbar in hand smashes straight into a locked car (a
star) and fells a fighter in one blow; the west harbour wall's road and the
lighthouse platform at its end (no cars, a motorbike yes); a crew left behind
brings the police at once and the next phone gives the jail break; jobs and
taxi fares go further afield."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
import gendata87 as GD
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
hold(b, 20)
def put(x, y, xl=0x80, yl=0x80):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = xl; m[S['pyl']] = yl
    m[S['ps']] = 0
def of(i): return (m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN'])
# the crowbar in hand at a locked car: in at once, a star
m[S['inv']] = 3; m[S['wield']] = 1; m[S['wanted']] = 0; m[S['mode']] = 0
sl = 20
for i in range(1, 24):
    if m[S['OTYPE'] + i] == S['OB_CAR']: m[S['OTYPE'] + i] = 0
put(40, 66); hold(b, 4)
m[S['OTYPE'] + sl] = S['OB_CAR']; m[S['OCOL'] + sl] = 1; m[S['OH'] + sl] = 0
m[S['OXH'] + sl] = 41 + S['XMARGIN']; m[S['OXL'] + sl] = 0x80; m[S['OYH'] + sl] = 66 + S['MARGIN']; m[S['OYL'] + sl] = 0x80
m[S['OLOCK'] + sl] = 1; m[S['ODRAWN'] + sl] = 0
put(41, 66, 0x10)
hold(b, 2, 'RET'); hold(b, 6)
print('    smash:', repr(ptext(b, 1)), 'lock', m[S['OLOCK'] + sl], 'wanted', v(b, 'wanted'), 'lpobj', v(b, 'lpobj'))
ok(m[S['OLOCK'] + sl] == 0 and v(b, 'wanted') >= 1 and 'SMASHED' in ptext(b, 1), 'crowbar in hand: the window smashed, the door open, a star')
hold(b, 2, 'RET'); hold(b, 6)
ok(v(b, 'mode') == 1, 'and in')
m[S['mode']] = 0; m[S['wanted']] = 0; hold(b, 70)
# a fighter: down in one with the crowbar
for i in range(1, 24):
    if m[S['OTYPE'] + i] not in (0, S['OB_CAR']): m[S['OTYPE'] + i] = 0
put(40, 70)
m[S['OTYPE'] + sl] = S['OB_THUG']; m[S['OTIM'] + sl] = 200; m[S['ODMG'] + sl] = 0x40
m[S['OXH'] + sl] = 41 + S['XMARGIN']; m[S['OXL'] + sl] = 0x40; m[S['OYH'] + sl] = 70 + S['MARGIN']; m[S['OYL'] + sl] = 0x80
m[S['OSPD'] + sl] = 0; m[SB['OKEYS'] + sl] = 0
put(40, 70, 0xF0)
hold(b, 2, 'SPC'); hold(b, 2)
print('    hit: ODMG %02X OTIM %d' % (m[S['ODMG'] + sl], m[S['OTIM'] + sl]))
ok(m[S['ODMG'] + sl] & 0x80, 'a fighter hit with the crowbar: down, and he\'s had enough')
m[S['OTYPE'] + sl] = 0; m[S['wield']] = 0; m[S['inv']] = 0
hold(b, 20)
# the west harbour wall: a road along it, the lighthouse platform at the end
D = __import__('json').load(open('tiles_design.json'))
ROADS = {S[n] for n in ('T_ROADJ', 'T_ROADV0', 'T_ROADV1', 'T_ROADH0', 'T_ROADH1')}
ok(all(tile_at(b, 15, y) in ROADS for y in range(79, 100)), 'a road down the west harbour wall')
ok(tile_at(b, 12, 103) == S['T_HOUSE'], 'the lighthouse at its end')
def drive_down(col):
    m[S['mode']] = 1; m[S['pcol']] = col; m[S['wanted']] = 0
    put(16, 96); m[S['ph']] = 4; m[S['mh']] = 4
    for k in range(60):
        hold(b, 1, ':')
        if m[S['pyh']] - S['MARGIN'] >= 101: break
    return m[S['pyh']] - S['MARGIN']
put(16, 80); hold(b, 30)
ycar = drive_down(0)
print('    a car down the wall: as far as row', ycar, repr(ptext(b, 1)))
ok(ycar <= 99, 'a car stops where the road ends')
m[S['mode']] = 0; hold(b, 70)
# (the bike: down the footpath beside the road to the platform)
m[S['mode']] = 1; m[S['pcol']] = S['BIKECOL']; put(13, 95, xl=0x20); m[S['ph']] = 4; m[S['mh']] = 4
for k in range(90):
    if m[S['ps']] < 80: hold(b, 1, ':')        # (33.11: not flat out - a bike crash at that speed is WASTED)
    else: hold(b, 1)
    if m[S['pyh']] - S['MARGIN'] >= 101: break
ybike = m[S['pyh']] - S['MARGIN']
print('    a motorbike down the footpath: row', ybike)
ok(ybike >= 101, 'a motorbike rides down the footpath to the lighthouse (it goes anywhere)')
m[S['mode']] = 0; m[S['ps']] = 0; hold(b, 10)
put(13, 101); hold(b, 10)
ok(m[S['pyh']] - S['MARGIN'] == 101, 'on foot to the lighthouse')
# a crew job: leave them inside, the police at once, the next phone breaks them out
m[S['wanted']] = 0; put(40, 66); hold(b, 30)
m[S['job']] = 3; m[S['pjstate']] = 7                 # (the crew in the bank, seen last frame)
m[S['jstate']] = 0; hold(b, 4)                       # (you drove off: the job's off)
print('    left them:', repr(ptext(b, 1)), 'wanted', v(b, 'wanted'), 'jailnx', m[S['jailnx']])
ok(v(b, 'wanted') >= 2 and m[S['jailnx']] == SC['JAILJOB'] + 1 and 'NICKED' in ptext(b, 1), 'crew left: two stars at once, they\'re in the cells')
m[S['wanted']] = 0; hold(b, 70)
m[S['rank']] = 5
px, py = GD.PHONES[2]
put(px, py); hold(b, 6)
print('    next phone: job', v(b, 'job'), 'jstate', v(b, 'jstate'), repr(ptext(b, 1)))
ok(v(b, 'job') == SC['JAILJOB'] and v(b, 'jstate') == 1 and m[S['jailnx']] == 0, 'the next phone: the jail break')
m[S['jstate']] = 0
# jobs further afield
P = dict(GD.PLACES)
d = [GD.dist(P[j[1]], P[j[2]]) for ph in GD.JOBS for j in ph if j[0] in (GD.PACKAGE, GD.TAXI)]
print('    narcotics and fares by road:', sorted(d))
ok(min(d) >= 50, 'narcotics and people jobs: 50 squares or more by road')
print('FAILS:', fails)
