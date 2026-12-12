"""Sant Antoni: the gangs.  Three of Mariano's gang stand at the finca; hit
one and they all turn on you (trust down 30, against you for a while), then
calm down; jobs win trust back; with trust under 20 they're against you when
you turn up.  f0 shows the status screen (the gangs you've met, trust, what
you carry); f0 again goes back to the game."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
hold(b, 20)
m[S['marin']] = 1; m[S['gangin']] = 1     # (about: they come and go now)
import builtins
_hold = hold
def hold(b, f, *k):
    m[S['marin']] = 1; m[S['gangin']] = 1
    _hold(b, f, *k)
def put(x, y):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80
    m[S['ps']] = 0
def of(i): return (m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN'])
MX, MY = SC['MEETX'], SC['MEETY']
gate = {(MX + 1, MY - 1), (MX + 1, MY), (MX + 1, MY + 1)}
def standing(): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_WALKER'] and of(i) in gate and m[SB['OPLAN'] + i] == 0xFE]
def thugs(): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_THUG']]
TR = SC['trust']
m[S['mode']] = 0
put(MX - 1, MY - 6); hold(b, 30)
st = standing()
ok(len(st) == 3, 'three of the gang at the finca gate (%d)' % len(st))
# punch the middle one
mid = [i for i in st if of(i) == (MX + 1, MY)][0]
put(MX, MY); m[S['ph']] = 0
m[S['pxl']] = 0xF8
hold(b, 2, 'SPC'); hold(b, 4)
print('    after the punch: types', [m[S['OTYPE'] + i] for i in st], 'trust', m[TR], 'ghost', m[SC['ghost']])
ok(len(thugs()) == 3 and m[TR] == 30 and m[SC['ghost']] > 0, 'hit one: all three turn on you, trust 60 -> 30')
print('    panel:', repr(ptext(b, 1)))
ok('TURN' in ptext(b, 1), 'the panel says so')
def raw(n, *k):
    b.keys = set(t87.KEY[q] for q in k); b.run(until_vsync=b.vsync + n, max_cycles=(n + 4) * 300000)
put(MX - 1, MY - 12); hold(b, 10)
raw(6, 'F0'); raw(20)
t87.tv_picture(b, 'out/sa12-against.png')
raw(6, 'F0'); raw(20); raw(6, 'F0'); raw(20); raw(6, 'F0'); hold(b, 30)   # (test 33: the story page; 33.11: the job now; then back)
ok(v(b, 'msgt') < 60, 'f0 again: back to the game')
# calm down
m[SC['ghost']] = 1; hold(b, 8)
ok(m[SC['ghost']] == 0 and m[SC['hthug']] == 0, 'after a while they calm down')
# a job done: trust back up
c = m[S['cred']] + 256 * m[S['cred'] + 1]
m[S['cred']] = (c + 1) & 255; hold(b, 4)
ok(m[TR] == 35, 'a job done: +5 trust (%d)' % m[TR])
# trust under 20: Mariano comes at you when you turn up
for i in range(1, 24):
    if m[S['OTYPE'] + i] in (S['OB_THUG'], S['OB_WALKER']): m[S['OTYPE'] + i] = 0
for k in range(4): m[SC['gslot'] + k] = 0xFF
m[TR] = 10
put(S['BARX'], S['BARY'] - 20); hold(b, 20)
put(S['BARX'], S['BARY'] - 6); hold(b, 12)
mt = [i for i in thugs() if abs(of(i)[0] - S['BARX']) < 3 and abs(of(i)[1] - S['BARY']) < 3]
ok(len(mt) == 1, 'trust under 20: Mariano comes at you outside his bar')
# trust back over 20: he stands there again
m[TR] = 40
for i in range(1, 24):
    if m[S['OTYPE'] + i] == S['OB_THUG']: m[S['OTYPE'] + i] = 0
SCcal = SC['calmed']
m[SC['hthug']] = 0
for k in range(4): m[SC['gslot'] + k] = 0xFF
put(S['BARX'], S['BARY'] - 20); hold(b, 20); put(S['BARX'], S['BARY'] - 6); hold(b, 12)
ms = [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_WALKER'] and of(i) == (S['BARX'], S['BARY'])]
ok(len(ms) == 1, 'trusted again: Mariano stands outside his bar')
print('FAILS:', fails)
