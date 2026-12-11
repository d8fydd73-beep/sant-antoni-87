"""Vice87 0.14: traffic goes round you; road rage; abandoned cars go home."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
hold(b, 40)
def objs(t): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == t]
def pos(i): return (m[S['OXH'] + i] * 256 + m[S['OXL'] + i], m[S['OYH'] + i] * 256 + m[S['OYL'] + i])
def clear_traffic():
    for i in range(1, 24):
        if m[S['OTYPE'] + i] in (7, 8): m[S['OTYPE'] + i] = 0
def mk(t, x, y, h, col=1):
    sl = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
    for k, val in (('OTYPE', t), ('OXH', x + 1), ('OXL', 0x80), ('OYH', y + 4), ('OYL', 0x80), ('OH', h), ('OCOL', col), ('ODMG', 0), ('ODRAWN', 0), ('ONEED', 1), ('OSPD', 0), ('OFRM', 0)):
        m[S[k] + sl] = val
    for k in ('OPLAN',): m[SB[k] + sl] = 0xFF
    for k in ('OTIM', 'ORV', 'OLAST'): m[SB[k] + sl] = 0
    return sl
# ---- going round: you stopped in the east lane (row 21), a car behind ----
put(b, 24, 21, car=True); m[S['ph']] = 0; m[S['mh']] = 0; hold(b, 30)
clear_traffic(); hold(b, 3)
c = mk(7, 21, 21, 0)
m[SB['OLAST'] + c] = 21
passed = False; out = False
for f in range(140):
    hold(b, 1); m[S['ps']] = 0
    clear = [i for i in objs(7) if i != c]
    for i in clear: m[S['OTYPE'] + i] = 0
    if m[SB['ORV'] + c] == 2: out = True
    if pos(c)[0] > (25 + 1) * 256 + 0x80 + 256: passed = True
    if passed and m[SB['ORV'] + c] == 0: break
print('    car at', [hex(v) for v in pos(c)], 'state', m[SB['ORV'] + c], 'type', m[S['OTYPE'] + c])
ok(out, 'held up behind you, it pulls out into the other lane')
ok(passed and m[SB['ORV'] + c] == 0 and m[S['OYH'] + c] == 21 + 4 and m[S['OH'] + c] == 0, 'it passes you and pulls back in')
hold(b, 4)
ok(t87.check_sprites(b) == 0, 'drawn right')
# ---- road rage ----
clear_traffic(); hold(b, 3)
c = mk(7, 27, 21, 0); hold(b, 3)
m[S['bumpobj']] = c; m[S['lasthit']] = 60
hold(b, 6)
ok(v(b, 'angry') == c and 'RAGE' in panel(b, 1), 'ram a car: ROAD RAGE')
d0 = v(b, 'pdmg'); m[S['pdmg']] = 0
m[S['pxh']] = 24 + 1; m[S['pyh']] = 21 + 4
for f in range(300):
    hold(b, 1); m[S['ps']] = 0
    if v(b, 'pdmg') >= 4: break
print('    damage', v(b, 'pdmg'), 'after', f, 'frames; car', [hex(v) for v in pos(c)])
ok(v(b, 'pdmg') >= 2, 'the angry driver rams you')
ok(t87.check_sprites(b) == 0, 'drawn right')
m[S['angryt']] = 0; hold(b, 10)
ok(v(b, 'angry') == 255 and m[SB['OPLAN'] + c] == 0xFE, 'calmed down: pulls over and stops')
hold(b, 20)
ok(m[S['OSPD'] + c] == 0 and m[S['OTYPE'] + c] == 7, 'and stays put')
m[S['pdmg']] = 0
# ---- abandoned cars go home ----
clear_traffic()
homes = {i: (m[S['OXH'] + i], m[S['OYH'] + i]) for i in objs(1)}
pc = [i for i in homes if m[S['OCOL'] + i] < 4][0]
hx, hy = homes[pc]; hcol = m[S['OCOL'] + pc]; hh = m[S['OH'] + pc]
ok(m[SC['OHOME'] + pc] if 'OHOME' in SC else m[0x460 + pc], 'parked cars know their homes')
m[S['pxh']] = hx; m[S['pxl']] = 0x40; m[S['pyh']] = hy; m[S['pyl']] = 0x80; m[S['mode']] = 0; hold(b, 40)
clear_traffic(); hold(b, 2)
t87.hold(b, 2, 'RET'); hold(b, 3)
ok(v(b, 'mode') == 1 and m[S['OTYPE'] + pc] == 0, 'into a parked car')
# drive it off somewhere far and leave it
put(b, hx - 1 + 20 if hx < 50 else hx - 1 - 20, 21, car=True); m[S['pcol']] = hcol; hold(b, 30)
t87.hold(b, 2, 'RET'); hold(b, 3)
left = [i for i in objs(1) if m[S['OCOL'] + i] == hcol and m[0x5E0 + i]]
ok(v(b, 'mode') == 0 and len(left) == 1, 'left parked, the clock running')
lc = left[0]
ok(m[0x460 + lc] == m[0x460 + pc] or m[0x460 + lc] > 0, 'it remembers home')
# out of sight for 40 seconds (sped up)
put(b, 70 if hx < 40 else 8, 50); hold(b, 30)
m[0x5E0 + lc] = 39
hold(b, 60)
back = [i for i in objs(1) if (m[S['OXH'] + i], m[S['OYH'] + i]) == (hx, hy)]
ok(m[S['OTYPE'] + lc] != 1 or (m[S['OXH'] + lc], m[S['OYH'] + lc]) == (hx, hy), 'gone from where you left it')
ok(len(back) == 1 and m[S['OCOL'] + back[0]] == hcol and m[S['OH'] + back[0]] == hh, 'back home, as it was')
# a car you pulled from the traffic just goes
put(b, 30, 21, car=True); m[S['pcol']] = 2; hold(b, 20)
m[S['lastcar']] = 255
t87.hold(b, 2, 'RET'); hold(b, 3)
jk = [i for i in objs(1) if m[S['OCOL'] + i] == 2 and abs(m[S['OXH'] + i] - 31) < 2 and abs(m[S['OYH'] + i] - 25) < 2]
ok(len(jk) == 1 and m[0x460 + jk[0]] == 0, 'a car from the traffic, left (no home)')
put(b, 70, 50); hold(b, 20); m[0x5E0 + jk[0]] = 40; hold(b, 40)
ok(m[S['OTYPE'] + jk[0]] != 1 or m[S['OCOL'] + jk[0]] != 2, 'out of sight long enough: gone')
# a wrecked one: a new one at home later
homes = {i: (m[S['OXH'] + i], m[S['OYH'] + i]) for i in objs(1)}
pc = [i for i in homes if m[S['OCOL'] + i] < 4 and m[0x460 + i]][0]
hx, hy = homes[pc]
m[S['pxh']] = hx; m[S['pxl']] = 0x40; m[S['pyh']] = hy; m[S['pyl']] = 0x80; m[S['mode']] = 0; hold(b, 40)
clear_traffic(); hold(b, 2)
t87.hold(b, 2, 'RET'); hold(b, 3)
m[S['pdmg']] = 40; hold(b, 5)
ok(v(b, 'mode') == 0 and v(b, 'hpend') > 0, 'wrecked: a new one is due at its home')
put(b, 70 if hx < 40 else 8, 50); hold(b, 60)
back = [i for i in objs(1) if (m[S['OXH'] + i], m[S['OYH'] + i]) == (hx, hy)]
ok(len(back) == 1 and v(b, 'hpend') == 0, 'a new car at its home')
hold(b, 4)
ok(t87.check_sprites(b) == 0 and check_map(b) == 0, 'all drawn right')
print('FAILS:', fails)
