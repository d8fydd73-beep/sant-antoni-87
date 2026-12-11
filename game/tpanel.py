"""Every TV frame must show the whole panel (the crtc model), through fast
driving, police, busts and respawns."""
import t87, random
from crtc import simulate
b, r = t87.start()
S = b.S; m = b.m
DEF = {1: 80, 4: 38, 5: 0, 6: 32, 7: 34, 8: 0, 9: 7, 12: 6, 13: 0}
def check(k0, k1):
    bad = []
    rr = [0] * 32
    for kk, val in DEF.items(): rr[kk] = val
    li = 0; log = b.crtc_log
    for k in range(k0, k1):
        t0 = b.vs_times[k]
        while li < len(log) and log[li][0] < t0:
            rr[log[li][1]] = log[li][2]; li += 1
        out = simulate(b, t0, 312, list(rr), b.S.get('VSROW', 4), 0x1700 // 8)
        panel = [a for (L, a, vs) in out if a is not None and 0x1980 <= a < 0x1E80]
        if len(panel) < 16: bad.append(k)
    return bad
random.seed(int(__import__('sys').argv[1]) if len(__import__('sys').argv) > 1 else 5)
k0 = len(b.vs_times)
m[S['mode']] = 1
for (x, y, h) in ((10, 21, 0), (70, 22, 8), (29, 50, 12), (30, 8, 4), (21, 14, 2), (50, 40, 10)):
    m[S['pxh']] = x + 1; m[S['pyh']] = y + 4; m[S['ph']] = h; m[S['ps']] = 0; m[S['mode']] = random.choice([0, 1])
    for i in range(70):
        if i % 25 == 0: m[S['wanted']] = random.choice([0, 2, 3, 5])
        t87.hold(b, 2, *random.choice([[':'], [':'], [':', 'Z'], [':', 'X'], [':'], ['/']]))
bad = check(k0 + 2, len(b.vs_times) - 2)
print('TV frames', len(b.vs_times) - k0, 'without the whole panel:', len(bad), bad[:10])
