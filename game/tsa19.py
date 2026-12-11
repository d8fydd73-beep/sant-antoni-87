"""Sant Antoni: the harbour family's own missions, from Neus at the pier end
once they trust you enough: fresh fish (the crate off Tio Vicent's quay to
the Mercat in time, unbruised), the night landing (the packages at Cala
Gracio to Mariano's bar; seen, so a star), the customs man (his car at the
ferry into the crusher) and the boat (out to the ship and back to the marina
before the patrol boat)."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
from asm import Assembler
SD = t87.oldsyms(Assembler().assemble_file('bankd.6502').syms)
hold(b, 20)
m = b.m; m[b.S['okstate']] = 2                  # (the okupas done: Pepita won't call in the middle - tsa21)
for k in range(6): m[S['inv'] + k] = 0
def put(x, y, xl=0x80, yl=0x80):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = xl; m[S['pyl']] = yl
    m[S['ps']] = 0
def of(i): return (m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN'])
def money(): return m[S['money']] + 256 * m[S['money'] + 1]
def inv(): return list(m[S['inv']:S['inv'] + 6])
def mt(): return m[SC['mstep']]
NX, NY = SC['NEUSX'], SC['NEUSY']
m[S['gmet']] |= 2
m[SC['mchain']] = 4                  # (Mariano's own done: not in the way at his bar)
def to_neus():
    m[S['mode']] = 0; m[S['wanted']] = 0
    put(NX, NY - 20); hold(b, 30); put(NX, NY - 4); hold(b, 20); put(NX, NY - 1); hold(b, 8)
import gendata87 as GD
P = dict(GD.PLACES)

# below the first threshold: just a boat run
m[S['trust'] + 1] = 55; to_neus()
ok(mt() == SC['MBOAT'], 'trust 55: her usual boat run')
m[S['story']] = 2; m[SC['mstep']] = 0; hold(b, 10)

# 1: fresh fish
m[S['trust'] + 1] = 60; to_neus()
print('    1:', repr(ptext(b, 1)), 'mstep', mt())
ok(v(b, 'story') == 1 and mt() == SC['MHFISH'], 'trust 60: fresh fish')
FX, FY = SD['HFISHX'], SD['HFISHY']
put(FX, FY - 6); hold(b, 10)
s = m[SC['mslot']]
ok(s < 24 and m[S['OTYPE'] + s] == S['OB_ITEM'] and m[S['OH'] + s] == 7 and of(s) == (FX, FY), 'the crate on Tio Vicent\'s quay')
ok(t87.check_sprites(b) == 0, 'drawn right')
put(FX, FY); hold(b, 10)
print('    picked:', repr(ptext(b, 1)), 'mstep', mt(), 'clock', m[SC['mtim']], inv())
ok(mt() == SC['MHFISHGO'] and 7 in inv() and m[SC['mtim']] == SD['FISHTIME'], 'the crate in hand: 40 seconds to the Mercat')
ok((v(b, 'jx'), v(b, 'jy')) == P['MARKET'], 'the arrow at the Mercat')
# a knock in a car: bruised
m[S['mode']] = 1; m[S['pcol']] = 0; m[S['pdmg']] = 2; hold(b, 3)
m[S['pdmg']] = 4; hold(b, 3)
ok(mt() == SC['MHFISHGO'], 'a small knock: still fine')
m[S['pdmg']] = 5; hold(b, 3)
print('    knocked:', repr(ptext(b, 1)), 'story', v(b, 'story'), inv())
ok(v(b, 'story') == 2 and 7 not in inv() and 'BRUISED' in ptext(b, 1).replace('8', 'B'), 'knocked about: the fish bruised, off')
hold(b, 60)
# again: in time this time
to_neus()
ok(mt() == SC['MHFISH'], 'fresh fish again')
put(FX, FY - 6); hold(b, 10); put(FX, FY); hold(b, 10)
ok(mt() == SC['MHFISHGO'], 'the crate again')
m[SC['mtim']] = 1; m[SC['msub']] = 24; hold(b, 3)
ok(v(b, 'story') == 2 and 7 not in inv(), 'too slow: the fish went off')
hold(b, 60); to_neus()
put(FX, FY - 6); hold(b, 10); put(FX, FY); hold(b, 10)
mo = money()
put(*P['MARKET']); hold(b, 6)
print('    Mercat:', repr(ptext(b, 1)), money() - mo, 'hchain', m[SC['hchain']], 'trust', m[S['trust'] + 1])
ok(money() - mo == 500 and m[SC['hchain']] == 1 and v(b, 'story') == 2 and 7 not in inv(), 'at the Mercat in time: paid 500')
hold(b, 60)

# 2: the night landing
m[S['trust'] + 1] = 72; to_neus()
ok(mt() == SC['MHLAND'], 'the night landing')
CX, CY = SD['CALAX'], SD['CALAY']
put(CX + 1, CY + 8); hold(b, 12)
s = m[SC['mslot']]; bt = m[SC['mslot'] + 1]
print('    cala:', of(s) if s < 24 else s, of(bt) if bt < 24 else bt)
ok(s < 24 and m[S['OTYPE'] + s] == S['OB_ITEM'] and of(s) == (CX, CY), 'the packages on the shore')
ok(bt < 24 and m[S['OCOL'] + bt] == S['BOATCOL'] and of(bt) == (SD['CALABX'], CY), 'the boat in the cove')
put(CX, CY); hold(b, 10)
print('    landed:', repr(ptext(b, 1)), 'wanted', v(b, 'wanted'), inv())
ok(mt() == SC['MHLANDGO'] and 1 in inv() and v(b, 'wanted') >= 1, 'picked up: seen, a star; to Mariano\'s')
BX, BY = S['BARX'], S['BARY']
mo = money(); t0 = m[S['trust']]
put(BX, BY - 1); hold(b, 6)
ok(mt() == SC['MHLANDGO'], 'with a star on you: not yet')
m[S['wanted']] = 0; hold(b, 6)
print('    bar:', repr(ptext(b, 1)), money() - mo, 'Mariano trust', t0, m[S['trust']])
ok(money() - mo == 700 and m[SC['hchain']] == 2 and 1 not in inv() and m[S['trust']] > t0, 'the packages to Mariano: 700')
hold(b, 60)

# 3: the customs man
m[S['trust'] + 1] = 82; to_neus()
ok(mt() == SC['MHCUST'], 'the customs man')
DX, DY = P['DOCKS']
put(DX, DY - 8); hold(b, 10)
car = m[SC['mslot']]
ok(car < 24 and m[S['OTYPE'] + car] == S['OB_CAR'] and m[S['OCOL'] + car] == S['COPCOL'] and of(car) == (DX, DY), 'his car at the ferry')
put(DX, DY, 0x50); hold(b, 2, 'RET'); hold(b, 6)
print('    in it:', repr(ptext(b, 1)), 'mode', v(b, 'mode'), 'wanted', v(b, 'wanted'))
ok(v(b, 'mode') == 1 and mt() == SC['MHCUSTGO'] and v(b, 'wanted') >= 2, 'in his car: two stars, to the crusher')
ok((v(b, 'jx'), v(b, 'jy')) == tuple(GD.CRUSHERS[0]), 'the arrow at the crusher')
m[S['wanted']] = 0; m[S['pdmg']] = 0
mo = money(); put(*GD.CRUSHERS[0]); hold(b, 10)
print('    crushed:', repr(ptext(b, 1)), 'mode', v(b, 'mode'), money() - mo, 'hchain', m[SC['hchain']])
ok(v(b, 'mode') == 0 and m[SC['hchain']] == 3 and money() - mo >= 800, 'crushed: paid 800 (and the scrap)')
hold(b, 60)

# 4: the boat
m[S['trust'] + 1] = 92; to_neus()
ok(mt() == SC['MHSHIP'], 'the boat')
MX, MY = SD['MARINAX'], SD['MARINAY']
ok((v(b, 'jx'), v(b, 'jy')) == (MX, MY), 'the arrow at the marina')
m[S['mode']] = 1; m[S['pcol']] = S['BOATCOL']; put(MX, MY + 3); hold(b, 4)
ok(mt() == SC['MHSHIPGO'] and m[SC['mtim']] == SD['SHIPTIME'], 'in a boat: out to the ship, the clock on')
m[SC['mtim']] = 1; m[SC['msub']] = 24; hold(b, 3)
print('    patrol:', repr(ptext(b, 1)), 'wanted', v(b, 'wanted'))
ok(v(b, 'story') == 2 and v(b, 'wanted') >= 2, 'too slow: the patrol boat, two stars')
hold(b, 60); to_neus()
m[S['mode']] = 1; m[S['pcol']] = S['BOATCOL']; put(MX, MY + 3); hold(b, 4)
ok(mt() == SC['MHSHIPGO'], 'out again')
SX, SY = SD['SHIPX'], SD['SHIPY']
import json, os; _D = json.load(open(os.environ.get('SAMAP', '../tiles_design.json')))
_RY = SY + t87.NY
ok(_RY + 4 < _D['h'] and all(_D['t'][y][x] == 0 for y in range(_RY - 2, _RY + 3) for x in range(SX - 2, SX + 3)), 'the ship on open sea, inside the map (33.7)')
put(SX, SY - 10); hold(b, 8)
sh = m[SC['mslot']]
ok(sh < 24 and m[S['OCOL'] + sh] == S['BOATCOL'] and of(sh) == (SX, SY), 'the ship out past the pier')
put(SX, SY - 1); hold(b, 6)
print('    ship:', repr(ptext(b, 1)), inv())
ok(mt() == SC['MHSHIPBACK'] and 2 in inv(), 'beside the ship: the stock aboard')
mo = money(); put(MX, MY + 2); hold(b, 6)
print('    marina:', repr(ptext(b, 1)), money() - mo, 'hchain', m[SC['hchain']])
ok(money() - mo == 1500 and m[SC['hchain']] == 4 and 2 not in inv() and 'MARINA' in ptext(b, 1), 'back in the marina: 1500, the marina\'s yours')
hold(b, 40); to_neus()
ok(mt() == SC['MBOAT'], 'all four done: her boat runs again')
print('FAILS:', fails)
