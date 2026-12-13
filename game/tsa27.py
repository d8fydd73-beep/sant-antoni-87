"""Sant Antoni (test 30): the eighth bank and the club money - Xavi at Es
Paraiso once Mariano's done; the DJ, the race, the guest."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
NY = t87.NY
def put(x, y, car=False):
    m[S['mode']] = 1 if car else 0
    if car: m[S['pcol']] = 0
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y - NY + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80; m[S['ps']] = 0
def stay(x, y, n, car=False):
    for k in range(n): put(x, y, car); m[S['wanted']] = 0; hold(b, 1)
ok(b.roms[t87.BANKE][:7] == b'VICE87E', 'the eighth bank, VICE87E, is there')
m[S['mchain']] = 4; m[S['okstate']] = 2; m[S['story']] = 2; m[S['job']] = 0xFF; m[S['jstate']] = 0
stay(97, 150, 10)                                     # (walking up: away first)
stay(97, 156, 10)
xs = m[S['xslot']]
print('    xavi slot', xs, 'mstep', m[S['mstep']], repr(ptext(b, 1)))
ok(xs < 24 and m[S['OTYPE'] + xs] == S['OB_WALKER'], 'Xavi stands at Es Paraiso')
ok(m[S['gmet']] & 4 and m[S['mstep']] == S['MCL0'] and m[S['story']] == 1, 'beside him: met the club money, the DJ job')
# the DJ
stay(103, 129, 15, True)
print('    at the DJ: mstep', m[S['mstep']], 'time', m[S['mtim']], repr(ptext(b, 1)))
ok(m[S['mstep']] == S['MCL0'] + 1 and m[S['mtim']] > 20, 'stopped beside the DJ: he is in, the clock is on')
money = m[S['money']] + 256 * m[S['money'] + 1]
stay(97, 158, 10, True)
ok(m[S['cchain']] == 1 and m[S['money']] + 256 * m[S['money'] + 1] > money, 'at the door in time: paid')
# the race
stay(97, 150, 10); stay(97, 156, 10)
print('    race offered: mstep', m[S['mstep']], repr(ptext(b, 1)))
ok(m[S['mstep']] == S['MCL0'] + 2, 'Xavi again: the race')
stay(97, 158, 6, True)
ok(m[S['mstep']] == S['MCL0'] + 3 and m[S['mtim']] > 30, 'in a car at the door: the clock starts')
print('    race: the first checkpoint', m[S['jx']], m[S['jy']], 'marked', m[S['mark']], repr(ptext(b, 1)))
ok(m[S['mark']] == 1 and (m[S['jx']], m[S['jy']]) == (97, 128), 'the first checkpoint: on the pavement at the corner, flashing')
for (x, y) in ((98, 127), (64, 127), (64, 154), (91, 154)):
    stay(x, y, 4, True); print('    checkpoint', (x, y), m[S['cpt']], repr(ptext(b, 1)))
    if m[S['cpt']] == 1:
        stay(71, 127, 3, True)
        ok(check_map(b) == 0, 'the next checkpoint flashing, the screen right')
        m[S['ps']] = 0; hold(b, 30); print('    player', m[S['ptx']], m[S['pty']], 'cam', m[S['camxl']], m[S['camy']])
stay(97, 158, 4, True)
ok(m[S['cchain']] == 2, 'round the four corners and back: won')
# the guest - bumped on the way: off
stay(97, 150, 10); stay(97, 156, 10)
ok(m[S['mstep']] == S['MCL0'] + 4, 'Xavi again: the guest')
stay(23, 102, 15, True)
ok(m[S['mstep']] == S['MCL0'] + 5, 'the guest is in')
m[S['pdmg']] = m[S['pdmg']] + 4; stay(60, 140, 3, True)
print('    bumped:', repr(ptext(b, 1)), m[S['mstep']])
ok(m[S['mstep']] == 0 and m[S['story']] == 2, 'a scratch on the guest: off')
m[S['pdmg']] = 0
stay(97, 150, 10); stay(97, 156, 10); stay(23, 102, 15, True); stay(90, 151, 6, True)
ok(m[S['cchain']] == 3, 'the guest to Glory\'s without a scratch')
# (test 32) 4: the police car from the lock-up
stay(97, 150, 10); stay(97, 156, 10)
print('    then:', repr(ptext(b, 1)), 'mstep', m[S['mstep']], 'trust', m[S['trust'] + 2])
ok(m[S['mstep']] == S['MCL0'] + 6, 'Xavi again: the police car')
stay(34, 124, 10)
cs = m[S['mslot']]
print('    at the lock-up:', repr(ptext(b, 1)), 'slot', cs, 'col', m[S['OCOL'] + cs] if cs < 24 else None, 'lock', m[S['OLOCK'] + cs] if cs < 24 else None)
ok(cs < 24 and m[S['OTYPE'] + cs] == S['OB_CAR'] and m[S['OCOL'] + cs] == S['COPCOL'] and m[S['OLOCK'] + cs] == 1 and (m[S['jx']], m[S['jy']]) == (34, 129), 'a police car outside the lock-up, locked, marked')
# in it (as if picked and got in)
m[S['OTYPE'] + cs] = S['OB_NONE']; put(34, 129, True); m[S['pcol']] = S['COPCOL']; m[S['lastcar']] = cs; hold(b, 2)
print('    in it:', repr(ptext(b, 1)), m[S['mstep']])
ok(m[S['mstep']] == S['MCL0'] + 7, 'in the police car: to Paraiso')
m[S['wanted']] = 0; hold(b, 4)
ok(m[S['wanted']] == 0, 'Xavi\'s police car: no five stars - the patrols take it for one of theirs (33.18)')
m[S['pcol']] = 1; hold(b, 2)
ok(m[S['mstep']] == 0 and m[S['cchain']] == 3, 'resprayed: no use to Xavi (off)')
stay(97, 150, 10); stay(97, 156, 10); stay(34, 124, 10)
cs = m[S['mslot']]; m[S['OTYPE'] + cs] = S['OB_NONE']
for k in range(4):
    put(34, 129, True); m[S['pcol']] = S['COPCOL']; m[S['lastcar']] = cs; m[S['wanted']] = 0; hold(b, 1)
for k in range(6):
    put(97, 158, True); m[S['pcol']] = S['COPCOL']; m[S['lastcar']] = cs; m[S['wanted']] = 0; hold(b, 1)
ok(m[S['cchain']] == 4, 'the police car to the door: paid')
# 5: the takings
stay(97, 150, 10); stay(97, 156, 10); hold(b, 2)
inv = [m[S['inv'] + i] for i in range(6)]
print('    takings:', repr(ptext(b, 1)), m[S['mstep']], inv, 'stars', m[S['wanted']])
ok(m[S['mstep']] == S['MCL0'] + 9 and S['IT_CASH'] in inv and (m[S['jx']], m[S['jy']]) == (58, 137), 'the takings in your pocket, to the bank')
stay(58, 136, 6, True)
inv = [m[S['inv'] + i] for i in range(6)]
ok(m[S['cchain']] == 5 and S['IT_CASH'] not in inv, 'paid in at the bank')
# 6: the ledger
stay(97, 150, 10); stay(97, 156, 10)
ok(m[S['mstep']] == S['MCL0'] + 10, 'Xavi again: Glory\'s books')
stay(90, 151, 4)
print('    at Glory\'s:', repr(ptext(b, 1)), m[S['mstep']], 'lpobj', m[S['lpobj']])
ok(m[S['mstep']] == S['MCL0'] + 11 and m[S['lpobj']] == 0xFE, 'on foot at Glory\'s door: the safe')
m[S['saferes']] = 1; stay(90, 151, 2)
print('    safe open:', repr(ptext(b, 1)), m[S['mstep']])
ok(m[S['mstep']] == S['MCL0'] + 12, 'the safe open: the books, back to Xavi')
stay(97, 156, 4)
ok(m[S['cchain']] == 6, 'the books to Xavi: paid')
# (test 33) the takeover night - (33.3) once £20000's in the bank
BL = b.SB['bankl']
m[BL] = 0; m[BL + 1] = 0
stay(97, 150, 10); stay(97, 156, 10)
print('    not enough banked:', repr(ptext(b, 1)), m[S['mstep']])
ok(m[S['mstep']] != S['MCL0'] + 13 and 'ANK' in ptext(b, 1), 'Glory\'s needs £20000 in the bank first')
m[BL] = 25000 & 255; m[BL + 1] = 25000 >> 8
stay(97, 150, 10); stay(97, 156, 10)
ok(m[BL] + 256 * m[BL + 1] == 5000, '£20000 out of the bank for Glory\'s')
# (33.4) a bust on the night: the next try doesn't cost it again
m[S['mstep']] = 0; m[S['story']] = 2; m[S['mtim']] = 0
stay(97, 150, 10); stay(97, 156, 10)
ok(m[BL] + 256 * m[BL + 1] == 5000 and m[S['mstep']] == S['MCL0'] + 13, 'the night again: paid once, not twice')
print('    then:', repr(ptext(b, 1)), m[S['mstep']], 'clock', m[S['mtim']])
ok(m[S['mstep']] == S['MCL0'] + 13 and m[S['mtim']] > 200, 'all six done: Xavi starts the takeover night, the clock on')
stay(90, 151, 3)
ok(m[S['mstep']] == S['MCL0'] + 14, '1: Glory\'s bouncers')
stay(23, 102, 12, True)
print('    Laurent:', repr(ptext(b, 1)), m[S['mstep']])
ok(m[S['mstep']] == S['MCL0'] + 15, '2: Laurent picked up')
stay(90, 151, 6, True)
ok(m[S['mstep']] == S['MCL0'] + 16, '... to Glory\'s')
stay(103, 129, 12, True)
ok(m[S['mstep']] == S['MCL0'] + 17, '3: the DJ picked up')
stay(90, 151, 6, True)
print('    dawn:', repr(ptext(b, 1)), m[S['mstep']], m[S['cchain']])
ok(m[S['mstep']] == S['MCL0'] + 18 and m[S['cchain']] == 7, 'dawn: Glory\'s is yours; the boat next')
stay(35, 10, 8)
bs = m[S['mslot']]
print('    the cove:', repr(ptext(b, 1)), 'slot', bs, (m[S['jx']], m[S['jy']]))
ok(bs < 24 and m[S['OCOL'] + bs] == S['BOATCOL'], 'a boat off the beach at Cala Salada')
pass
for k in range(3):
    put(35, 5, True); m[S['pcol']] = S['BOATCOL']; m[S['lastcar']] = bs; m[S['wanted']] = 0; hold(b, 1)
ok(m[S['mstep']] == S['MCL0'] + 19, 'on the boat: out to sea')
put(35, 1, True); m[S['pcol']] = S['BOATCOL']; m[S['lastcar']] = bs   # (33.22: row 1, where the sea stops it - carried off the top from there)
def raw(n, *k):
    b.keys = set(t87.KEY[q] for q in k); b.run(until_vsync=b.vsync + n, max_cycles=(n + 4) * 300000)
raw(150)
t87.tv_picture(b, 'out/sa33-end.png')
ok(m[S['cchain']] == 8, 'the north edge in the boat: THE END')
raw(6, 'F0'); raw(10); hold(b, 10)
print('    after:', repr(ptext(b, 1)), m[S['story']])
ok(m[S['story']] == 2, 'f0: back to the town')
print('FAILS:', fails)
