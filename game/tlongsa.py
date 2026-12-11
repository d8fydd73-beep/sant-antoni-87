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
import json
D = json.load(open(__import__('os').environ.get('SAMAP', 'tiles_town.json')))
road = [(x, y) for y in range(min(40, D['h'] // 4), min(140, D['h'])) for x in range(D['w']) if D['t'][y][x] == 2]
x, y = road[len(road) // 2]
x, y = 15, 63 + D.get('north', 0)   # (the start it has always had: the wall road lanes, 7 Dec, moved the middle road square; the north, 8 Dec, moved the town down)
print('    start on the main road at', x, y)
m[S['mode']] = 1; m[S['pcol']] = 0
m[S['pxh']] = x + 1; m[S['pyh']] = y + 4; m[S['ph']] = 12; m[S['mh']] = 12
hold(b, 20)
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
print('setcrtc after the playfield started (after cycle A):', sum(1 for f, c in sc if c > ((8 - b.S.get('VSROW', 4)) * 8 + 1) * 128), 'of', len(sc), 'latest', max(c for f, c in sc) // 128, 'lines')
for i, (f, c) in enumerate(sc):
    if c > ((8 - b.S.get('VSROW', 4)) * 8 + 1) * 128:
        print('late switch at TV frame', f, c // 128, 'lines; events before:', [e for e in ev if f - 2 <= e[1] <= f][:20])
