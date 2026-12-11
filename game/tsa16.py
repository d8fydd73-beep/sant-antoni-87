"""Sant Antoni: run Mariano over and he's taken to the Centre de Salut - cred
lost, his gang turn on you - fetch him in a car, take him home (his gang calm
down, a little trust back) and carry on.  The west wall's footpath and the
lighthouse platform: pedestrians only, motorbikes too."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
import gendata87 as GD
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
hold(b, 20)
m[S['marin']] = 1; m[S['gangin']] = 1     # (about: they come and go now)
import builtins
_hold = hold
def hold(b, f, *k):
    m[S['marin']] = 1; m[S['gangin']] = 1
    _hold(b, f, *k)
def put(x, y, xl=0x80, yl=0x80):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = xl; m[S['pyl']] = yl
    m[S['ps']] = 0
def at(): return (m[S['pxh']] - S['XMARGIN'], m[S['pyh']] - S['MARGIN'])
def of(i): return (m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN'])
def cred(): return m[S['cred']] + 256 * m[S['cred'] + 1]
BX, BY = S['BARX'], S['BARY']
m[S['cred']] = 100; m[S['cred'] + 1] = 0; m[SC['lastcred']] = 100; m[SC['lastcred'] + 1] = 0
m[S['mode']] = 0
put(BX, BY - 6); hold(b, 20)
mar = [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_WALKER'] and of(i) == (BX, BY)]
ok(len(mar) == 1, 'Mariano outside his bar')
# run him over (as runover does: left lying, the ambulance can take him)
c0 = cred()
m[S['OTYPE'] + mar[0]] = S['OB_HURT']; hold(b, 8)
print('    run over: story', v(b, 'story'), 'mstep', m[SC['mstep']], 'cred', c0, '->', cred(), 'trust', m[S['trust']])
ok(v(b, 'story') == 1 and m[SC['mstep']] == SC['MHOSP'], 'Mariano run over: to the hospital to fetch him')
ok(cred() <= c0 - 20 and m[S['trust']] == 30, 'cred lost (20), his gang\'s trust down 30')
P = dict(GD.PLACES); HX, HY = P['HOSPITAL']
hold(b, 4)
ok((v(b, 'jx'), v(b, 'jy')) == (HX, HY), 'the arrow at the Centre de Salut')
# phones closed meanwhile
px, py = GD.PHONES[0]; put(px, py); hold(b, 6)
ok(v(b, 'jstate') == 0, 'no phone work till he\'s home')
put(px + 3, py); hold(b, 70)
# fetch him
m[S['mode']] = 1; m[S['pcol']] = 0
put(HX, HY - 1); hold(b, 6)
ok(m[SC['mstep']] == SC['MHOME'], 'at the hospital: he gets in')
ok((v(b, 'jx'), v(b, 'jy')) == (BX, BY), 'the arrow at his bar')
hold(b, 70)
put(BX, BY - 1); hold(b, 8)
print('    home:', repr(ptext(b, 1)), 'story', v(b, 'story'), 'trust', m[S['trust']], 'ghost', m[S['ghost']])
ok(v(b, 'story') == 2 and m[S['trust']] == 40 and 'GRACIAS' in ptext(b, 1), 'home: back to the phones, trust +10')
hold(b, 10)
ok(m[S['ghost']] == 0, 'his gang calm down')
m[S['mode']] = 0; put(BX, BY - 20); hold(b, 30); put(BX, BY - 6); hold(b, 20)
ok([i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_WALKER'] and of(i) == (BX, BY)], 'Mariano at his bar again')
# the footpath along the west wall: no vehicles, a motorbike neither; on foot yes
def onpath(col):
    m[S['mode']] = 1; m[S['pcol']] = col; m[S['wanted']] = 0
    put(15, 90); m[S['ph']] = 8; m[S['mh']] = 8
    for k in range(40): hold(b, 1, ':')
    return at()
put(15, 80); hold(b, 40)
pc = onpath(0); print('    a car turned onto the footpath: at', pc)
ok(pc[0] >= 14, 'a car can\'t go onto the footpath')
m[S['mode']] = 0; hold(b, 70)
pb = onpath(S['BIKECOL']); print('    a motorbike: at', pb)
ok(pb[0] <= 13, 'a motorbike can (it goes anywhere)')
m[S['mode']] = 0; m[S['ps']] = 0; hold(b, 10)
put(13, 90); hold(b, 6)
ok(at() == (13, 90), 'on foot: fine')
print('FAILS:', fails)
