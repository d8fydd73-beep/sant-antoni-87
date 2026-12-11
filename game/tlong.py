from t87 import *
import random
b, r = start()
S = b.S; m = b.m
ev = []
o = b.step
W = {S['setcrtc']: 'setcrtc', S['main']: 'main', S['strips']: 'strips', S['colfollow']: 'colfollow', S['stripfix']: 'stripfix', S['game']: 'game', S['colrest']: 'colrest', S['camera']: 'camera'}
def st(op):
    if b.pc in W and b.vs_times:
        ev.append((W[b.pc], len(b.vs_times) - 1, b.cycles - b.vs_times[-1], m[S['vcount']] - m[S['lastv']] & 255))
    o(op)
b.step = st
m[S['pxh']] = 33 + 1; m[S['pyh']] = 21 + 4; m[S['ph']] = 0
hold(b, 6, 'RET'); hold(b, 2)
random.seed(4)
import os
WANT = int(os.environ.get('WANTED', 0))
for i in range(60):
    if WANT: m[S['wanted']] = WANT
    hold(b, random.randint(4, 16), *random.choice([[':'], [':', 'Z'], [':', 'X'], ['/'], [':']]))
# frames: main to main
mains = [i for i, e in enumerate(ev) if e[0] == 'main']
n = 0
for a, c in zip(mains, mains[1:]):
    seg = ev[a:c]
    dur = (b.vs_times[seg[-1][1]] + seg[-1][2]) - (b.vs_times[seg[0][1]] + seg[0][2])
    if dur > 80000 and n < 6:
        n += 1
        print(dur, seg)
# the real check: a new picture every 2 TV frames, set before the playfield starts
sc = [(e[1], e[2]) for e in ev if e[0] == 'setcrtc']
gaps = [b2[0] - a2[0] for a2, b2 in zip(sc, sc[1:])]
import collections
print('TV frames between pictures:', collections.Counter(gaps))
print('setcrtc after the playfield started (> 33 lines):', sum(1 for f, c in sc if c > 33 * 128), 'of', len(sc), 'latest', max(c for f, c in sc) // 128, 'lines')
for i, (f, c) in enumerate(sc):
    if c > 33 * 128:
        print('late switch at TV frame', f, c // 128, 'lines; events before:', [e for e in ev if f - 2 <= e[1] <= f][:20])
