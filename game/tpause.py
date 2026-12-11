"""Vice87 0.20.1: P pauses and un-pauses; the lorry pulls away slowly."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
t87.KEY['P'] = 56
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 40)
put(b, 29, 40, car=True); m[S['ph']] = 12; m[S['mh']] = 12; hold(b, 3)
t87.hold(b, 10, ':')
m[S['jtime']] = 50; m[S['jstate']] = 1
t87.hold(b, 3, 'P'); hold(b, 4)
ok(v(b, 'paused') == 1, 'P: paused')
hold(b, 8)
ok('PAUSED' in panel(b, 1), 'PAUSED: P TO GO ON')
x0 = (v(b, 'pxh'), v(b, 'pxl'), v(b, 'pyh'), v(b, 'pyl')); jt = v(b, 'jtime')
t87.hold(b, 120, ':', 'X')
ok((v(b, 'pxh'), v(b, 'pxl'), v(b, 'pyh'), v(b, 'pyl')) == x0, 'nothing moves while paused, keys or not')
ok(v(b, 'jtime') == jt, 'the clock stops (%d)' % jt)
ok(m[SB['engv']] == 15, 'quiet')
ok('PAUSED' in panel(b, 1), 'still PAUSED after 2.4 seconds')
t87.hold(b, 3, 'P'); hold(b, 4)
ok(v(b, 'paused') == 0, 'P again: going on')
t87.hold(b, 20, ':'); hold(b, 1)
ok((v(b, 'pxh'), v(b, 'pxl'), v(b, 'pyh'), v(b, 'pyl')) != x0, 'moving again')
hold(b, 70)
ok('PAUSED' not in panel(b, 1), 'the message gone')
m[S['jstate']] = 0
# the lorry: slow away
def away(col):
    put(b, 29, 44, car=True, col=col); m[S['ph']] = 12; m[S['mh']] = 12; hold(b, 3)
    t87.hold(b, 24, ':'); return v(b, 'ps')
pc = away(0); pl = away(S['LORRYCOL'])
ok(pl * 2 < pc, 'the lorry pulls away slowly: %d after 12 frames (a car %d)' % (pl, pc))
print('FAILS:', fails)
