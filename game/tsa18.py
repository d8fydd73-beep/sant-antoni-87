"""Sant Antoni: Mariano's own missions, given when he trusts you enough and
he's about: the door (three men down in a minute), the flyers (five drops
on a motorbike, against the clock), the rival bar (crowbar in hand, the till,
the takings to him), his Merc (lifted, locked, back with no stars and barely
a scratch)."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
_hold = hold
def hold(b, f, *k):
    m[S['marin']] = 1; _hold(b, f, *k)
hold(b, 20)
m[S['okstate']] = 2                  # (the okupas done: Pepita won't call in the middle - tsa21)
for k in range(6): m[S['inv'] + k] = 0
def put(x, y, xl=0x80, yl=0x80):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = xl; m[S['pyl']] = yl
    m[S['ps']] = 0
def money(): return m[S['money']] + 256 * m[S['money'] + 1]
BX, BY = S['BARX'], S['BARY']
def to_mariano():
    m[S['mode']] = 0; put(BX, BY - 20); hold(b, 20); put(BX, BY - 6); hold(b, 12); put(BX, BY - 1); hold(b, 8)
m[S['mode']] = 0
# 1: the door
m[S['trust']] = 60
to_mariano()
print('    1:', repr(ptext(b, 1)), 'mstep', m[S['mstep']], 'clock', m[S['mtim']])
ok(v(b, 'story') == 1 and m[S['mstep']] == S['MDOOR'], 'Mariano: trouble on the door')
put(SC['BRAWLX'] if 'BRAWLX' in SC else 34, 64); hold(b, 30)
ms = [m[S['mslot'] + k] for k in range(3)]
ok(all(m[S['OTYPE'] + s] == S['OB_THUG'] for s in ms), 'three of them, fists up')
hold(b, 50); pt = ptext(b, 1); print('    clock on the panel:', repr(pt))
ok(pt[13:15].strip().isdigit(), 'the clock on the panel')
for s in ms: m[S['ODMG'] + s] |= 0x80
hold(b, 4)
ok(m[S['mstep']] == S['MBARBACK'], 'all three down: back to him')
mo = money(); to_mariano()
print('    paid:', repr(ptext(b, 1)), money() - mo, 'trust', m[S['trust']], 'mchain', m[S['mchain']])
ok(money() - mo == 400 and m[S['mchain']] == 1 and v(b, 'story') == 2, 'paid 400, the next one')
hold(b, 80)
# 1b: too slow - fails (no mission), a star
m[S['trust']] = 70; to_mariano()
ok(m[S['mstep']] == S['MFLY'], 'the flyers')
m[S['mtim']] = 1; m[S['msub']] = 24; m[S['mode']] = 0; hold(b, 4)
ok(v(b, 'story') == 2, 'out of time: the job\'s off')
hold(b, 80)
# 2: the flyers on a bike
to_mariano()
ok(m[S['mstep']] == S['MFLY'], 'the flyers again')
m[S['mode']] = 0; m[S['msgt']] = 0; hold(b, 4)
ok('GET A MOTOR' in ptext(b, 1), 'on foot: told to get a motorbike (33.10), %r' % ptext(b, 1))
m[S['mode']] = 1; m[S['pcol']] = 0; put(30, 64); hold(b, 8)
ok(m[S['mcnt']] == 0, 'not in a car: on a motorbike')
m[S['pcol']] = S['BIKECOL']
for (x, y) in ((30, 65), (41, 65), (41, 76), (30, 76), (37, 72)):
    put(x, y); hold(b, 6)
ok(m[S['mstep']] == S['MBARBACK'], 'five drops on the bike: back to him')
m[S['mode']] = 0; mo = money(); to_mariano()
ok(money() - mo == 500 and m[S['mchain']] == 2, 'paid 500')
hold(b, 80)
# 3: the rival bar
m[S['trust']] = 80; to_mariano()
ok(m[S['mstep']] == S['MBAR'], 'the rival bar')
put(37, 71); hold(b, 8)
ok(m[S['mstep']] == S['MBAR'] and 2 not in list(m[S['inv']:S['inv'] + 6]), 'no crowbar in hand: nothing')
m[S['inv']] = 3; m[S['wield']] = 1; hold(b, 4)
print('    smashed:', repr(ptext(b, 1)), 'wanted', v(b, 'wanted'))
ok(m[S['mstep']] == S['MBARBACK'] and 2 in list(m[S['inv']:S['inv'] + 6]) and v(b, 'wanted') >= 2, 'the till smashed: the takings, two stars')
m[S['wanted']] = 0; mo = money(); hold(b, 60); to_mariano()
ok(money() - mo == 600 and m[S['mchain']] == 3 and 2 not in list(m[S['inv']:S['inv'] + 6]), 'the takings to him: 600')
hold(b, 80)
# 4: his Merc
m[S['trust']] = 90; to_mariano()
ok(m[S['mstep']] == S['MMERC'], 'his Merc lifted')
import gendata87 as GD
FX, FY = dict(GD.PLACES)['FACTORY']
put(FX, FY - 8); hold(b, 10)
car = m[S['mslot']]
ok(m[S['OTYPE'] + car] == S['OB_CAR'] and m[S['OLOCK'] + car] == 1, 'there, by the factory, locked')
m[S['OLOCK'] + car] = 0
put(FX, FY, 0x50); hold(b, 2, 'RET'); hold(b, 6)
ok(v(b, 'mode') == 1 and m[S['mstep']] == S['MMERCBACK'], 'in it: home with it')
m[S['pdmg']] = 0; m[S['wanted']] = 0
mo = money(); put(BX, BY - 1); m[S['ps']] = 0; hold(b, 8)
print('    home:', repr(ptext(b, 1)), money() - mo, 'mchain', m[S['mchain']])
ok(money() - mo == 1000 and m[S['mchain']] == 4 and 'XAVI' in ptext(b, 1), 'his Merc home: 1000, and on to Xavi')
print('FAILS:', fails)
