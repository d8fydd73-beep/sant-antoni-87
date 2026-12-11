"""The TV picture, frame by frame (crtc model): after vsync only black RAM until the
playfield; then the playfield; an 8-line black gap; the 16 panel lines; black again."""
import t87, random
from crtc import simulate
b, r = t87.start()
random.seed(3)
m = b.m; S = b.S
m[S['pxh']] = 33 + 1; m[S['pyh']] = 21 + 4; m[S['ph']] = 0
t87.hold(b, 6, 'RET'); t87.hold(b, 2)
# up and down a vertical road (x = 29), so the fine scroll keeps changing
m[S['mode']] = 1; m[S['pxh']] = 29 + 1; m[S['pyh']] = 30 + 4; m[S['ps']] = 0
for rep in range(3):
    m[S['ph']] = 12
    for i in range(12): t87.hold(b, random.randint(2, 8), *random.choice([[':'], [':'], ['/'], []]))
    m[S['ph']] = 4
    for i in range(12): t87.hold(b, random.randint(2, 8), *random.choice([[':'], [':'], ['/'], []]))
DEF = {1: 80, 4: 38, 5: 0, 6: 32, 7: 34, 8: 0, 9: 7, 12: 6, 13: 0}
PANEL, CYCA = b.S['PANEL'], b.S['CYCA']
def kind(a):
    if a is None: return 'off'
    if PANEL <= a < PANEL + 1280: return 'panel'
    if CYCA <= a < 0x3000: return 'black'
    return 'pf'
starts, gaps, bad, counts = [], [], 0, set()
SL = set()
for k in range(25, len(b.vs_times) - 2):
    t0 = b.vs_times[k]
    rr = [0] * 32
    for kk, val in DEF.items(): rr[kk] = val
    for (c, reg, val) in b.crtc_log:
        if c < t0: rr[reg] = val
    out = simulate(b, t0, 312, rr, b.S.get('VSROW', 4), CYCA // 8)
    ks = [kind(a) for (L, a, v_) in out]
    # runs
    runs = []
    for x in ks:
        if runs and runs[-1][0] == x: runs[-1][1] += 1
        else: runs.append([x, 1])
    names = [n for n, c in runs]
    if names != ['black', 'pf', 'black', 'panel', 'black']:
        bad += 1; print(k, len(b.vs_times), runs); continue
    starts.append(runs[0][1]); gaps.append(runs[2][1]); counts.add(runs[3][1])
    vs = [L for (L, a, v_) in out if v_]
print('playfield starts %d-%d lines after vsync; gap above the panel %d-%d lines; panel lines %s; odd frames %d'
      % (min(starts), max(starts), min(gaps), max(gaps), counts, bad))
