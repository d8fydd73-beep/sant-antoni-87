"""Where the game logic (bank B 'game') spends its time, per routine."""
from t87 import *
import random, collections
b, r = start()
S = b.S; m = b.m; SB = b.SB
names = ['game', 'jobs', 'garages', 'atm', 'police', 'traffic', 'tow', 'taxi', 'cframe', 'gm1', 'wreckq', 'healthtick', 'sound', 'hud']
marks = {SB[n]: n for n in names}
ev = []
o = b.step
def st(op):
    if b.pc in marks and m[0xF4] == 5:
        ev.append((marks[b.pc], b.cycles))
    elif b.pc == SB['game'] and m[0xF4] == 5: pass
    o(op)
b.step = st
m[S['pxh']] = 33 + 1; m[S['pyh']] = 21 + 4; m[S['ph']] = 0
hold(b, 6, 'RET'); hold(b, 2)
random.seed(4)
for i in range(40):
    if i % 10 == 0: m[S['wanted']] = random.choice([0, 3])
    hold(b, random.randint(4, 16), *random.choice([[':'], [':', 'Z'], [':', 'X'], ['/'], [':']]))
tot = collections.defaultdict(list)
for (a, ta), (bb, tb) in zip(ev, ev[1:]):
    if a != 'hud' and tb - ta < 40000: tot[a].append(tb - ta)
for k in names:
    if tot[k]:
        v_ = sorted(tot[k]); print('%-10s median %5d  max %5d' % (k, v_[len(v_)//2], v_[-1]))
