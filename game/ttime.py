from t87 import *
import random
from crtc import simulate
b, r = start()
ml = b.S['main']; marks = []; work = []; pdone = []
dp9 = b.S['dp9']
o2 = b.step
def st(op):
    if b.pc == ml + 3: marks.append(b.cycles)
    if b.pc == ml and marks: work.append(b.cycles - marks[-1])
    if b.pc == dp9 and marks and b.cycles - marks[-1] < 60000: pdone.append(b.cycles - b.vs_times[-1])
    o2(op)
b.step = st
# walk to the car and get in (as in tplay), then drive about the car parks
m = b.m; S = b.S
m[S['pxh']] = 33 + 1; m[S['pyh']] = 21 + 4; m[S['ph']] = 0
hold(b, 6, 'RET'); hold(b, 2)
assert v(b, 'mode') == 1
random.seed(4)
for i in range(120):
    hold(b, random.randint(4, 16), *random.choice([[':'], [':', 'Z'], [':', 'X'], ['/'], [':']]))
srt=sorted(range(len(work)), key=lambda i:-work[i])[:8]; print('worst', [(i, work[i]) for i in srt])
print('frames', len(work), 'work per frame: max', max(work), 'avg', sum(work) // len(work), 'over 80000:', sum(w > 80000 for w in work))
print('player finished drawing after vsync: max %d cycles (%d lines), avg %d' % (max(pdone), max(pdone) // 128, sum(pdone) // len(pdone)))
import tgame_chk
print('rom writes', b.rom_writes, 'map bad', tgame_chk.check_map(b), 'sprite bad', check_sprites(b))
# frame structure over the last 100 TV frames
DEF = {1: 80, 4: 38, 5: 0, 6: 32, 7: 34, 8: 0, 9: 7, 12: 6, 13: 0}
t0 = b.vs_times[-102]
rr = [0] * 32
for k, val in DEF.items(): rr[k] = val
for (c, reg, val) in b.crtc_log:
    if c < t0: rr[reg] = val
out = simulate(b, t0, 312 * 100, rr, 4, 0x2B00 // 8)
vsl = [L for (L, a, vs) in out if vs]
print('lines between vsyncs', set(vsl[i + 1] - vsl[i] for i in range(len(vsl) - 1)))
