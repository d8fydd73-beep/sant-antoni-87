"""Vice87 0.6 tests: cash machines, rank-locked jobs, police and wanted stars,
BUSTED, and the heist."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
t87.KEY.update({'D': 51, 'W': 34})
SB = None
def vb(n): return b.m[SB[n]]
def wb16(n): return b.m[SB[n]] + 256 * b.m[SB[n] + 1]
def cops():
    return [i for i in range(1, 24) if b.m[b.S['OTYPE'] + i] == 5]
def peds():
    return [i for i in range(1, 24) if b.m[b.S['OTYPE'] + i] == 4]
def objtile(i):
    return (b.m[b.S['OXH'] + i] - 1, b.m[b.S['OYH'] + i] - 4)
def nocops():
    for i in range(1, 24):
        if b.m[b.S['OTYPE'] + i] in (5, 6): b.m[b.S['OTYPE'] + i] = 0
def officers():
    return [i for i in range(1, 24) if b.m[b.S['OTYPE'] + i] == 6]

b, r = t87.start()
SB = b.SB
hold(b, 80)
PL = dict(D.PLACES)

# --- cash machines
atm = D.ATMS[0]
set16(b, 'money', 500)
put(b, *atm); hold(b, 5)
show(b, 'at the ATM')
ok('BANK `' in panel(b, 1) and 'D/W' in panel(b, 1), 'cash machine shows the bank balance')
t87.hold(b, 4, 'D'); hold(b, 3)
show(b, 'paid in')
ok(w16(b, 'money') == 0 and wb16('bankl') == 500, 'D pays in all the cash')
ok('BANK `500' in panel(b, 1), 'new balance shown')
t87.hold(b, 4, 'W'); hold(b, 3)
ok(w16(b, 'money') == 100 and wb16('bankl') == 400, 'W takes out 100')
t87.hold(b, 30, 'W'); hold(b, 3)
ok(w16(b, 'money') == 200 and wb16('bankl') == 300, 'held down: only once')
put(b, atm[0] + 2, atm[1]); hold(b, 10)
ok('BANK' not in panel(b, 1), 'message goes when you walk off')
put(b, *atm, car=True); hold(b, 5)
ok('BANK' not in panel(b, 1), 'not from a car')

# --- rank-locked job
ph1 = D.PHONES[1]
b.m[b.S['phonejob'] + 1] = 3; b.m[b.S['rank']] = 0
put(b, ph1[0] + 1, ph1[1]); hold(b, 3); put(b, *ph1); hold(b, 5)
show(b, 'need rank')
ok(v(b, 'jstate') == 0 and 'NEED RANK: FIXER' in panel(b, 1), 'heist needs FIXER')

# --- wanted: stars and police
put(b, 40, 18, car=True); hold(b, 5)
b.m[b.S['wanted']] = 2
hold(b, 10)
show(b, 'two stars')
ok(panel(b, 0)[7:14] == 'SS     ', 'two stars where the rank was')
hold(b, 60)
c = cops()
ok(len(c) == 1, 'a police car comes (%d)' % len(c))
ok(t87.check_sprites(b) == 0 if hasattr(t87, 'check_sprites') else True, 'sprites right')
# it comes for you
if c:
    d0 = max(abs(objtile(c[0])[0] - 40), abs(objtile(c[0])[1] - 18))
    hold(b, 100)
    d1 = max(abs(objtile(c[0])[0] - 40), abs(objtile(c[0])[1] - 18)) if b.m[b.S['OTYPE'] + c[0]] == 5 else 99
    print('    police distance', d0, '->', d1)
    ok(d1 < d0, 'the police car closes in')
# busted: stopped with the police right by you
set16(b, 'money', 700)
hold(b, 400)
show(b, 'busted?')
ok(w16(b, 'money') == 0 and v(b, 'wanted') == 0, 'BUSTED: the cash on you is gone, stars gone')
ok(wb16('bankl') == 300, 'money in the bank is safe')
ok(v(b, 'pxh') == 33 and v(b, 'pyh') == 24 and v(b, 'mode') == 0, 'out of jail at the police station')
ok(cops() == [], 'no police after')
ok(v(b, 'lives') == 3, 'no life lost')
hold(b, 80)
ok(panel(b, 0)[7:13] in ('ROOKIE',), 'rank back on the panel')
ok(check_map(b) == 0, 'map right after')

# ramming the police
put(b, 40, 18, car=True); hold(b, 5)
b.m[b.S['wanted']] = 1; hold(b, 2)
nocops()
OT = b.S['OTYPE']
slot = 9
for k, val in (('OTYPE', 5), ('OXH', 41 + 1), ('OXL', 0x80), ('OYH', 18 + 4), ('OYL', 0x80), ('OH', 8), ('ODMG', 0), ('ODRAWN', 0)):
    b.m[b.S[k] + slot] = val
b.m[b.S['OSPD'] + slot] = 0
b.m[b.S['ph']] = 0
hold(b, 20, ':')
show(b, 'rammed')
ok(v(b, 'wanted') == 2, 'ramming a police car: another star (%d)' % v(b, 'wanted'))
# a police car ramming you at three stars damages your car
b.m[b.S['wanted']] = 3; b.m[b.S['pdmg']] = 0; b.m[SB['ramt']] = 0
b.m[b.S['OTYPE'] + slot] = 5; b.m[b.S['OSPD'] + slot] = 80
b.m[b.S['copbump']] = slot; hold(b, 1)
ok(v(b, 'pdmg') >= 2, 'rammed by the police at three stars: damage (%d)' % v(b, 'pdmg'))

# stars fade with no police near
put(b, 10, 50, car=True); hold(b, 2)
b.m[b.S['wanted']] = 1
for i in range(9):
    nocops(); b.m[SB['spawnt']] = 50; hold(b, 20)
ok(v(b, 'wanted') == 0, 'one star fades quickly with no police about')

# a respray clears the stars
b.m[b.S['wanted']] = 3; set16(b, 'money', 400); nocops()
put(b, *D.GARAGES[0], car=True); hold(b, 10)
ok(v(b, 'wanted') == 0 and w16(b, 'money') == 100, 'respray at three stars: £300, stars gone')
put(b, D.GARAGES[0][0], D.GARAGES[0][1] - 3, car=True); hold(b, 5)
b.m[b.S['wanted']] = 5; set16(b, 'money', 900); nocops()
put(b, *D.GARAGES[0], car=True); hold(b, 12)
ok(v(b, 'wanted') == 5 and w16(b, 'money') == 900 and 'TOO HOT' in panel(b, 1), 'five stars: no respray')
b.m[b.S['wanted']] = 0; nocops()
hold(b, 70)
nocops()

# --- officers on foot
put(b, 40, 18); hold(b, 5)
b.m[b.S['wanted']] = 1; nocops(); set16(b, 'money', 300)
seen_off = False
for i in range(600):
    b.m[SB['wantedt']] = 0; b.m[SB['wantedt'] + 1] = 0     # (no fading while we wait)
    hold(b, 1)
    if officers(): seen_off = True
    if v(b, 'wanted') == 0: break
show(b, 'officer')
ok(seen_off, 'an officer gets out and comes after you on foot')
ok(w16(b, 'money') == 0 and v(b, 'pxh') == 33 and v(b, 'pyh') == 24, 'caught on foot: BUSTED')
# rammed at two stars: a moment to get away (not BUSTED on the spot)
put(b, 40, 18, car=True); hold(b, 5)
b.m[b.S['wanted']] = 2; nocops(); set16(b, 'money', 300)
slot = [i for i in range(1, 24) if b.m[b.S['OTYPE'] + i] == 0 and b.m[b.S['ODRAWN'] + i] == 0][0]
for k, val in (('OTYPE', 5), ('OXH', 42 + 1), ('OXL', 0x10), ('OYH', 18 + 4), ('OYL', 0x80), ('OH', 8), ('ODMG', 0), ('ODRAWN', 0), ('OSPD', 0)):
    b.m[b.S[k] + slot] = val
b.m[SB['OLINK'] + slot] = 0xFF
for i in range(38):
    b.m[SB['wantedt']] = 0; b.m[SB['wantedt'] + 1] = 0; b.m[b.S['ps']] = 0
    hold(b, 1)
ok(w16(b, 'money') == 300 and v(b, 'mode') == 1, 'stopped by a police car at two stars: not BUSTED at once')
t87.hold(b, 40, ':')
ok(w16(b, 'money') == 300 and v(b, 'mode') == 1, 'and you can drive off')
for i in range(1, 24):
    if b.m[b.S['OTYPE'] + i] in (5, 6): b.m[b.S['OTYPE'] + i] = 0
# dragged out of a stopped car
put(b, 40, 18, car=True); hold(b, 5)
b.m[b.S['wanted']] = 1; nocops(); set16(b, 'money', 300)
for i in range(600):
    b.m[SB['wantedt']] = 0; b.m[SB['wantedt'] + 1] = 0
    hold(b, 1)
    if v(b, 'wanted') == 0: break
show(b, 'dragged')
ok(w16(b, 'money') == 0 and v(b, 'mode') == 0, 'sitting still in the car: dragged out, BUSTED')
# fading out of sight: one star goes in about 6 seconds with no police about
put(b, 10, 50, car=True); hold(b, 2)
b.m[b.S['wanted']] = 1
for i in range(6):
    nocops(); b.m[SB['spawnt']] = 50; hold(b, 20)
ok(v(b, 'wanted') == 0, 'one star fades in about 4 seconds out of sight')

# --- the heist: phone 0's 4th job
b.m[b.S['wanted']] = 0; nocops()
b.m[b.S['rank']] = 2; set16(b, 'cred', 140); set16(b, 'money', 0)
ph0 = D.PHONES[0]
b.m[b.S['phonejob']] = 3
put(b, ph0[0] + 1, ph0[1]); hold(b, 3); put(b, *ph0); hold(b, 5)
show(b, 'heist')
ok(v(b, 'jstate') == 1 and v(b, 'job') == 3 and 'HEIST' in panel(b, 1), 'heist taken')
hold(b, 70); show(b, 'heist line')
ok(panel(b, 1).startswith('WAREHSE  P') and panel(b, 1)[13:15] == '  ', 'WAREHSE P, no clock')
wh = PL['WAREHSE']; bank = PL['BANK']; docks = PL['DOCKS']
put(b, *wh); hold(b, 10)
ok(v(b, 'jstate') == 1 and 'GET A CAR' in panel(b, 1), 'on foot: get a car for them')
put(b, *wh, car=True); hold(b, 5)
ok(v(b, 'jstate') == 5, 'stopped on the square: the crew come out')
seen = 0; n = 0
for i in range(200):
    hold(b, 1)
    if peds(): seen += 1
    if v(b, 'jstate') != 5: n = i; break
show(b, 'crew in')
print('    crew boarding took', n, 'frames; a person walking in', seen)
ok(v(b, 'jstate') == 4 and (v(b, 'jx'), v(b, 'jy')) == bank, 'all in: to the bank')
ok(seen > 10 and peds() == [], 'the crew walked to the car')
hold(b, 75); show(b, 'bank line')
ok(panel(b, 1).startswith('BANK     B'), 'BANK B on the panel')
put(b, *bank, car=True); hold(b, 3)
for i in range(120):
    hold(b, 1)
    if v(b, 'jstate') == 7: break
hold(b, 5); show(b, 'waiting')
ok(v(b, 'jstate') == 7 and ('WAIT' in panel(b, 1) or 'SAFE' in panel(b, 1)), 'crew in the bank: wait (or the safe)')
w = wb16('hwait'); print('    wait', w, 'frames')
ok(180 <= w <= 330, 'a wait of 8 to 13 seconds')
for i in range(400):
    hold(b, 1)
    if v(b, 'jstate') != 7: break
show(b, 'alarm')
ok(v(b, 'jstate') == 8 and v(b, 'wanted') == 3, 'the alarm: three stars')
for i in range(200):
    nocops(); hold(b, 1)
    if v(b, 'jstate') != 8: break
show(b, 'getaway')
gar = D.GARAGES[b.roms[t87.BANKB][b.SB['jobgar'] - 0x8000 + 3]]
ok(v(b, 'jstate') == 3 and (v(b, 'jx'), v(b, 'jy')) == gar, 'crew back in: lose the police at the garage')
put(b, *gar, car=True); hold(b, 10)
ok(v(b, 'jstate') == 2 and v(b, 'wanted') == 0 and (v(b, 'jx'), v(b, 'jy')) == docks, 'resprayed: stars gone, to the hideout')
ok(w16(b, 'money') == 0, 'the respray was free')
nocops()
put(b, *docks, car=True); hold(b, 10)
show(b, 'heist done')
ok(v(b, 'jstate') == 0 and w16(b, 'money') == 2300, 'heist paid £2300 (%d)' % w16(b, 'money'))
hold(b, 80)
ok(check_map(b) == 0, 'map right')

# leaving the crew behind
b.m[b.S['phonejob']] = 3
put(b, ph0[0] + 1, ph0[1]); hold(b, 3); put(b, *ph0); hold(b, 5)
put(b, *wh, car=True); hold(b, 5)
for i in range(200):
    hold(b, 1)
    if v(b, 'jstate') != 5: break
put(b, *bank, car=True)
for i in range(120):
    hold(b, 1)
    if v(b, 'jstate') == 7: break
c0 = s16(b, 'cred')
put(b, bank[0], bank[1] + 3, car=True); hold(b, 5)
show(b, 'left them')
ok(v(b, 'jstate') == 0 and 'LEFT THE CREW' in panel(b, 1) and s16(b, 'cred') == c0 - 10, 'drove off: heist lost, cred -10')
ok(peds() == [], 'no one left walking about')

# busted during a heist loses it
b.m[b.S['phonejob']] = 3
put(b, ph0[0] + 1, ph0[1]); hold(b, 3); put(b, *ph0); hold(b, 5)
set16(b, 'money', 50); b.m[b.S['wanted']] = 1
b.m[SB['bustt']] = b.roms[t87.BANKB][SB['bqtime'] + 1 - 0x8000] - 1
put(b, 40, 18, car=True)
slot = 9
for k, val in (('OTYPE', 5), ('OXH', 41 + 1), ('OXL', 0x80), ('OYH', 18 + 4), ('OYL', 0x80), ('OH', 8), ('ODMG', 0), ('ODRAWN', 0)):
    b.m[b.S[k] + slot] = val
hold(b, 12); show(b, 'busted job')
ok(v(b, 'jstate') == 0 and w16(b, 'money') == 0 and 'BUSTED' in panel(b, 1), 'busted on a job: job lost, cash gone')
print('FAILS:', fails)
