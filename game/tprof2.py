"""Sprite timing: cycles per restorebox / clipdraw and the sprite phase (driving with traffic)."""
from t87 import *
import random, collections
b, r = start()
S = b.S; m = b.m
ev = []
o = b.step
ENTRY = {S['restorebox']: 'rbox', S['clipdraw']: 'clip', S['sprites']: 'sprites', S['colrest']: 'colrest'}
EXIT = {S['rb9']: 'rbox', S['rb9x']: 'rbox'}
def st(op):
    if b.vs_times and m[0xF4] == 4:
        if b.pc in ENTRY: ev.append(('in', ENTRY[b.pc], b.cycles))
        if b.pc in EXIT: ev.append(('out', EXIT[b.pc], b.cycles))
    o(op)
b.step = st
m[S['pxh']] = 33 + 1; m[S['pyh']] = 21 + 4; m[S['ph']] = 0
hold(b, 6, 'RET'); hold(b, 2)
random.seed(4)
for i in range(40):
    hold(b, random.randint(4, 16), *random.choice([[':'], [':', 'Z'], [':', 'X'], ['/'], [':']]))
rb = []; last = None
for e in ev:
    if e[0] == 'in' and e[1] == 'rbox': last = e[2]
    if e[0] == 'out' and e[1] == 'rbox' and last: rb.append(e[2] - last); last = None
sp = []; last = None
for e in ev:
    if e[1] == 'sprites': last = e[2]
    if e[1] == 'colrest' and last: sp.append(e[2] - last); last = None
rb.sort(); sp.sort()
print('restorebox: median', rb[len(rb)//2], 'max', rb[-1], 'n', len(rb))
print('sprite phase: median', sp[len(sp)//2], 'max', sp[-1])
