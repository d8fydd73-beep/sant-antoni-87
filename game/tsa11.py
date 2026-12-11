"""Sant Antoni: the opening and the inventory.  Off the ferry with the bag in
f1; the phones won't ring until it's sold at Mariano's; f keys show and drop
things; contraband shows a red ! and gets you stopped; busted with it you lose
it and your cash, clean it's half; one cop in four takes a bribe on f0."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
import gendata87 as GD
def ptext(b, row):
    out = ''
    for col in range(20):
        base = 0x1980 + row * 640 + col * 32
        best = '?'
        for ch in range(32, 127):
            if all(((b.m[0xC000 + (ch - 32) * 8 + r] >> (7 - k * 2)) & 1) == (1 if b.m[base + k * 8 + r] & 0xAA else 0) and
                   ((b.m[0xC000 + (ch - 32) * 8 + r] >> (6 - k * 2)) & 1) == (1 if b.m[base + k * 8 + r] & 0x55 else 0)
                   for r in range(8) for k in range(4)):
                best = chr(ch); break
        out += best
    return out
t87.SKIP_OPENING = False
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 20)
INV = S['inv']
def inv(): return list(m[INV:INV + 6])
def panel(row): return ptext(b, row).replace('8', 'B') if row == 1 else ptext(b, row)
def put(x, y):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80
    m[S['ps']] = 0
def clearcops():
    for i in range(1, 24):
        if m[S['OTYPE'] + i] in (S['OB_TRAF'], S['OB_COP'], S['OB_OFFICER']): m[S['OTYPE'] + i] = 0
sx, sy = v(b, 'pxh') - S['XMARGIN'], v(b, 'pyh') - S['MARGIN']
print('    start', (sx, sy), 'inv', inv(), 'money', v(b, 'money') + 256 * m[S['money'] + 1])
ok((sx, sy) == (S['STARTX'], S['STARTY']) and v(b, 'mode') == 0, 'on foot on the ferry quay')
ok(v(b, 'story') == 0 and inv() == [1, 0, 0, 0, 0, 0], 'the bag in f1, the opening not done')
hold(b, 70)
p0, p1 = panel(0), panel(1)
print('    panel', repr(p0), repr(p1))
ok(p1.startswith('MARIANO') and p0[6] == '!', 'the panel: MARIANO to go to, and the red ! (contraband)')
ok(p1[9:11].strip() != '', 'a distance to Mariano\'s')
# a phone: not yet
px, py = GD.PHONES[0]
put(px, py); hold(b, 6)
print('    phone:', repr(panel(1)))
ok('NOBODY' in panel(1) and v(b, 'jstate') == 0, 'the phones don\'t ring before you meet Mariano')
put(px + 3, py); hold(b, 70)
# f1: its name on the panel; a quick press doesn't drop it
hold(b, 3, 'F1'); hold(b, 3)
print('    f1:', repr(panel(1)))
ok(panel(1).startswith('F1 BAG OF DRUGS') and inv()[0] == 1, 'f1 shows what you carry (a press keeps it)')
hold(b, 70)
# Mariano standing outside his bar
put(S['BARX'], S['BARY'] - 3); hold(b, 6)
mar = [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_WALKER'] and m[S['OXH'] + i] - S['XMARGIN'] == S['BARX']
       and m[S['OYH'] + i] - S['MARGIN'] == S['BARY']]
ok(len(mar) == 1 and m[SB['OPLAN'] + mar[0]] == 0xFE, 'Mariano standing outside his bar')
# meet him: the sale
put(S['BARX'], S['BARY'] - 1); hold(b, 6)
money = v(b, 'money') + 256 * m[S['money'] + 1]
print('    sold:', repr(panel(1)), 'money', money, 'inv', inv())
ok(v(b, 'story') == 1 and money == 600 and inv()[0] == 3, 'sold: 500 paid, a crowbar for later, his job on')
ok('GET A CAR' in panel(1), 'he says to get a car')
hold(b, 70)
# hold f1: dropped on the ground; walk off and back: picked up
put(30, 70); hold(b, 4)
hold(b, 3, 'F1'); hold(b, 4); hold(b, 3, 'F1'); hold(b, 4)
print('    second press:', repr(panel(1)), 'wield', m[S['wield']])
ok(m[S['wield']] == 1 and 'IN HAND' in panel(1), 'f1 again: the crowbar in your hand')
hold(b, 8)
ok(panel(0)[14] == '/', 'the panel shows it in hand')
hold(b, 3, 'F1'); hold(b, 4)
items = [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_ITEM']]
print('    drop:', repr(panel(1)), inv(), 'items', [(m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN'], m[S['OH'] + i]) for i in items])
ok(inv()[0] == 0 and 'DROPPED' in panel(1) and len(items) == 1 and m[S['OH'] + items[0]] == 3 and m[S['wield']] == 0, 'f1 a third time drops it: the crowbar on the ground')
hold(b, 20)
ok(panel(0)[6] == ' ', 'no contraband: no !')
ok(t87.check_sprites(b) == 0, 'the crowbar drawn right (bank D picture)')
hold(b, 20)
ok(inv()[0] == 0, 'standing on it: not picked straight back up')
put(31, 70); hold(b, 8); put(30, 70); hold(b, 8)
print('    pick:', repr(panel(1)), inv())
ok(inv()[0] == 3 and not [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_ITEM']], 'walk off and back onto it: picked up')
hold(b, 70)
# drop it again, and pick it up with f2 standing on it
hold(b, 3, 'F1'); hold(b, 4); hold(b, 3, 'F1'); hold(b, 4); hold(b, 3, 'F1'); hold(b, 4)
ok(inv()[0] == 0, 'dropped again (show, hold, drop)')
hold(b, 70)
hold(b, 3, 'F2'); hold(b, 4)
ok(inv()[1] == 3, 'f2 on an empty hand, standing on it: picked up into f2')
hold(b, 70)
# f3 on an empty slot: says EMPTY
hold(b, 3, 'F3'); hold(b, 3)
ok(panel(1).startswith('F3 EMPTY'), 'f3: an empty hand')
hold(b, 70)
# carrying drugs by a police patrol: stopped
m[INV] = 1; m[S['wanted']] = 0; m[S['mode']] = 0
put(40, 70); clearcops()
sl = 20; got = False
for k in range(400):
    m[S['OTYPE'] + sl] = S['OB_TRAF']; m[S['OCOL'] + sl] = S['COPCOL']
    m[S['OXH'] + sl] = v(b, 'pxh') + 1; m[S['OYH'] + sl] = v(b, 'pyh'); m[S['OXL'] + sl] = m[S['OYL'] + sl] = 0x80
    m[S['OSPD'] + sl] = 0
    hold(b, 1)
    if v(b, 'wanted'): got = True; break
print('    stopped after', k, 'frames:', repr(panel(1)))
ok(got, 'carrying drugs by the police: they stop you (a star)')
m[S['OTYPE'] + sl] = 0
# busted: an officer's hand on you, until it's for real (a bent cop may ask first)
def bust_until(pay=False, want=1):
    """bust on foot; returns ('bent', frames) when a bent cop asks, or ('busted', _)"""
    for k in range(400):
        if v(b, 'wanted') == 0 and k: return 'busted', k
        m[S['wanted']] = want; m[S['mode']] = 0
        if m[S['bribet']] and not pay: pass
        elif m[S['bribet']] and pay: return 'bent', k
        clearcops(); sl = 21
        m[S['OTYPE'] + sl] = S['OB_OFFICER']; m[S['OCOL'] + sl] = S['COPCOL']
        m[S['OXH'] + sl] = v(b, 'pxh'); m[S['OYH'] + sl] = v(b, 'pyh'); m[S['OXL'] + sl] = 0x80; m[S['OYL'] + sl] = 0xA0
        hold(b, 1)
    return 'none', 0
m[S['money']] = 1000 & 255; m[S['money'] + 1] = 1000 >> 8
m[INV:INV + 6] = bytes([1, 4, 0, 3, 0, 6])
put(40, 70); res = bust_until()
money = v(b, 'money') + 256 * m[S['money'] + 1]
print('    contraband bust:', res, money, inv())
ok(res[0] == 'busted' and money == 0 and inv() == [0, 4, 0, 0, 0, 6], 'busted with contraband: it goes, and all your cash')
hold(b, 70)
m[S['money']] = 1000 & 255; m[S['money'] + 1] = 1000 >> 8
m[INV:INV + 6] = bytes([0, 4, 0, 0, 0, 0])
put(40, 70); res = bust_until()
money = v(b, 'money') + 256 * m[S['money'] + 1]
print('    clean bust:', res, money, inv())
ok(res[0] == 'busted' and money == 500 and inv()[1] == 4, 'busted clean: a fine, half your cash')
hold(b, 70)
# a bent cop: pay him on f0
asked = 0
for tries in range(16):
    m[S['money']] = 1000 & 255; m[S['money'] + 1] = 1000 >> 8
    put(40, 70); res = bust_until(pay=True, want=2)
    if res[0] == 'bent': asked = 1; hold(b, 4); break
    hold(b, 70)
print('    bent cop after', tries + 1, 'busts:', repr(panel(1)))
ok(asked and 'BENT COP' in panel(1) and '400' in panel(1), 'one in four is bent: he asks 200 a star')
hold(b, 3, 'F0'); hold(b, 4)
money = v(b, 'money') + 256 * m[S['money'] + 1]
print('    paid:', repr(panel(1)), money, 'wanted', v(b, 'wanted'))
ok(v(b, 'wanted') == 0 and money == 600 and 'PAID' in panel(1), 'f0 pays him off: no stars, 400 gone')
clearcops()
print('FAILS:', fails)
