"""Vice87 0.17: people knocked down get up and fight; SPACE punches on foot;
the lock is a touch slower."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
t87.KEY['SPACE'] = 99
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 40)
def clear():
    for i in range(1, 24):
        if m[S['OTYPE'] + i] in (5, 6, 7, 8, 11, 12): m[S['OTYPE'] + i] = 0
def slot():
    return [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
def person(t, dx, dy, otim=0, dmg=0):
    """a person of type t, dx/dy (1/256 tile) from you"""
    c = slot()
    x = m[S['pxh']] * 256 + m[S['pxl']] + dx; y = m[S['pyh']] * 256 + m[S['pyl']] + dy
    for k, val in (('OTYPE', t), ('OXH', x >> 8), ('OXL', x & 255), ('OYH', y >> 8), ('OYL', y & 255),
                   ('OH', 8), ('ODRAWN', 0), ('OFRM', 0), ('OSPD', 0), ('OKEYS', 0), ('ODMG', dmg), ('ONEED', 0)):
        m[S[k] + c] = val
    for k in ('ORV', 'OSTUCK'): m[SB[k] + c] = 0
    m[S['OTIM'] + c] = otim; m[SB['OLINK'] + c] = 255; m[SB['OPLAN'] + c] = 255
    return c
def ty(c): return m[S['OTYPE'] + c]
def tim(c): return m[S['OTIM'] + c]
def dmg(c): return m[S['ODMG'] + c]
LY = S['LYINGSPR']
def drawn_lying(c):
    return m[SB['ODSRCH'] + c] * 256 + m[SB['ODSRC'] + c] in (LY, LY + 64)
def punch():
    m[S['pwind']] = 0
    t87.hold(b, 3, 'SPACE'); hold(b, 2)

# ---- knocked down by a car going steadily: flat, then up ----
put(b, 24, 21, car=True); hold(b, 20); clear(); hold(b, 3)
m[S['wanted']] = 0
c0 = s16(b, 'cred')
w = person(8, 0, 0, otim=24)
m[S['ps']] = 40; hold(b, 1); m[S['ps']] = 0
ok(ty(w) == 12 and tim(w) >= 240 and dmg(w) & 0x40, 'hit at 40: knocked flat (a fighter now)')
ok(s16(b, 'cred') == c0, 'no cred lost for knocking him down')
hold(b, 6)
ok(drawn_lying(w), 'drawn lying on the ground')
ok(t87.check_sprites(b) == 0, 'drawn right')
m[S['ps']] = 40; hold(b, 1); m[S['ps']] = 0
ok(ty(w) == 12, 'not killed driving over him while he\'s down')
# ---- run down at speed: killed, cred ----
clear(); hold(b, 3)
w = person(8, 0, 0, otim=24)
m[S['ps']] = 70; hold(b, 1); m[S['ps']] = 0
ok(ty(w) == 13 and s16(b, 'cred') == c0 - 2, 'hit at 70: killed (left lying), 2 cred')
# ---- a runner (knocked down, half of them) runs off when he gets up ----
clear(); hold(b, 3)
w = person(12, 0x300, 0, otim=227, dmg=0xC0)
hold(b, 6)
ok(ty(w) == 8, 'a runner: gets up and runs off')
# ---- a fighter off the street: drags you out of a stopped car ----
clear(); put(b, 24, 21, car=True); m[S['pcol']] = 2; hold(b, 10)
w = person(12, 0x80, 0x80, otim=200, dmg=0x40)
for i in range(30):
    hold(b, 1)
    if v(b, 'mode') == 0: break
md = v(b, 'mode'); hold(b, 8)
cars = [i for i in range(1, 24) if ty(i) == 1 and m[S['OCOL'] + i] == 2]
ok(md == 0 and 'DRAGGED OUT' in panel(b, 1) and ty(w) == 12, 'he drags you out (%d frames)' % i)
ok(len(cars) >= 1, 'your car stays there')
ok(v(b, 'wanted') == 0, 'no star for it (no police)')
# and fights on: punches you
m[S['punt']] = 0; h0 = v(b, 'health')
for i in range(60):
    hold(b, 1)
    if v(b, 'health') < h0: break
ok(v(b, 'health') == h0 - 1, 'then punches you: a heart')
m[S['health']] = 4
# ---- your punches ----
clear(); put(b, 24, 21); hold(b, 10); clear(); hold(b, 3)
w = person(8, 0x60, 0, otim=24)
punch()
ok(ty(w) == 12 and tim(w) >= 240 and dmg(w) & 0xC0 == 0x40, 'SPACE: a walker punched flat (he\'ll fight)')
w2 = person(12, -0x60, 0, otim=200, dmg=0x40)
punch(); a = (ty(w2), tim(w2) < 226)
hold(b, 12); punch()
ok(a == (12, True) and ty(w2) == 12 and tim(w2) >= 240 and dmg(w2) & 0x80, 'a fighter: two punches and he\'s down, had enough')
m[S['OTIM'] + w2] = 227; hold(b, 4)
ok(ty(w2) == 8, '... and runs off when he gets up')
clear(); hold(b, 3)
w = person(8, 0x60, 0, otim=24); w3 = person(8, 0x60, 0x40, otim=24)
m[S['pwind']] = 0
t87.hold(b, 40, 'SPACE'); hold(b, 1)
ok([ty(w), ty(w3)].count(12) == 1, 'holding SPACE down: one punch, not a stream')
clear(); hold(b, 3)
m[S['wanted']] = 1; m[SB['wantedt']] = 0; m[SB['wantedt'] + 1] = 0; o = person(6, 0x98, 0)
punch()
ok(v(b, 'wanted') == 2, 'punch a policeman: a star')
clear(); m[S['wanted']] = 0; hold(b, 3)
ok(t87.check_sprites(b) == 0, 'drawn right')
print('FAILS:', fails)
