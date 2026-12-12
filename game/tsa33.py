"""Sant Antoni (33.17): the old wrecks.  One crushed is gone for good (not
put back at its home); one on the hook isn't doubled at its home while you
tow it; from Pepe's land or the gang's finca, a bonus once the crusher's
message is done; from anyone else's land, just the scrap price."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
R = dict(SB); R.update(SC); R.update(S)
import json
D = json.load(open('../tiles_design.json'))
CX, CY = D['crushers'][0]
PARK = D['parked']
hold(b, 20)
def put(x, y):      # (raw map squares)
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y - t87.NY + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80; m[S['ps']] = 0
def msg():
    a = m[0x84] + 256 * m[0x85]; return bytes(m[a:a + 20]).split(b'\0')[0].decode('latin-1')
def money(): return m[S['money']] + 256 * m[S['money'] + 1]
def home(i): return m[R['OHOME'] + i]
def wrecks(h): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_WRECK'] and home(i) == h]
def clear():
    for i in range(1, 24): m[S['OTYPE'] + i] = 0; m[S['ODRAWN'] + i] = 0
def hooked(h):
    """a wreck from home h on the tow truck's hook (slot 20), you in the truck"""
    m[S['mode']] = 1; m[S['pcol']] = S['TOWCOL']
    T = 20
    m[S['OTYPE'] + T] = S['OB_TOWED']; m[S['OCOL'] + T] = 0xFF; m[R['OHOME'] + T] = h; m[S['ODRAWN'] + T] = 0
    m[S['OXH'] + T] = m[S['pxh']]; m[S['OYH'] + T] = m[S['pyh']] - 1; m[S['OXL'] + T] = m[S['OYL'] + T] = 0x80
    m[R['towobj']] = T; m[R['towin']] = 1
homes = {}
for k, p in enumerate(PARK):
    if p[2] == 'WRECKCOL': homes[(p[0], p[1])] = k + 1
PEPE = homes[(66, 38)]; GANG = homes[(37, 93)]; NOBODY = homes[(56, 88)]
print('    homes: Pepe', PEPE, 'gang', GANG, 'nobody', NOBODY)
m[S['wanted']] = 0; m[S['jstate']] = 0

# a wreck at its home: there when you come by
clear(); m[S['mode']] = 0; put(66, 38 - 13); hold(b, 80)
print('    by Pepe\'s:', wrecks(PEPE))
ok(len(wrecks(PEPE)) == 1, 'Pepe\'s wreck is there')
# on the hook, out of sight of its home: no twin put back
clear(); put(66, 38 - 13); hooked(PEPE); hold(b, 80)
print('    towing it, its home near:', wrecks(PEPE))
ok(wrecks(PEPE) == [], 'towing it: no twin at its home')

# Pepe's: to the crusher - £25, then his bonus
for h, who, bonus in ((PEPE, 'PEPE', 50), (GANG, 'GANG', 50), (NOBODY, None, 0)):
    clear(); put(CX, CY - 1); hold(b, 4); hooked(h)
    m[S['garlock']] = 0; m[S['msgt']] = 0
    mo = money()
    put(CX, CY); hooked(h); hold(b, 3)
    print('    crushed home', h, ':', money() - mo, repr(msg()))
    ok(money() - mo == 25 and 'CRUSHED' in msg(), 'home %d crushed: scrap £25' % h)
    hold(b, 75)
    print('    after:', money() - mo, repr(msg()))
    if who:
        ok(money() - mo == 25 + bonus and who in msg(), 'from %s\'s land: a bonus £%d' % (who, bonus))
    else:
        ok(money() - mo == 25, 'from nobody\'s land: no bonus')
    m[R['garlock']] = 0
    # gone for good: back near its home, never put back
    m[S['mode']] = 0; m[S['pcol']] = 0; m[R['towobj']] = 0xFF
    x, y = [k for k, v in homes.items() if v == h][0]
    clear(); put(x, y - 13); hold(b, 120)
    ok(wrecks(h) == [], 'home %d: the crushed wreck doesn\'t come back' % h)
# the others still about
clear(); put(64, 36 - 13); hold(b, 80)
ok(len(wrecks(homes[(64, 36)])) == 1, 'Pepe\'s other wreck is still there')
print('FAILS:', fails)
