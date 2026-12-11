import sys
exec(open('rtest.py').read().split("print('irq count before'")[0])
import random
random.seed(5)
for k in [[':'], [':', 'X'], [':'], [':', 'Z'], ['/'], [':']] * 2:
    hold(random.randint(20, 50), *k)
T0 = vs_times[-200]
NF = 190
r = regs_at(T0)
out = simulate(b, T0, 312 * NF, r, 4, 0x560)
vsl = [L for (L, a, vs) in out if vs]
gaps = set(vsl[i + 1] - vsl[i] for i in range(len(vsl) - 1))
print('frames', len(vsl), 'lines between vsyncs', gaps)
bad = 0; tops = set(); panels = set(); offsets = []
for f in range(NF - 1):
    lines = out[f * 312:(f + 1) * 312]
    shown = [(L - f * 312, a) for (L, a, vs) in lines if a is not None]
    pf = [(L, a) for (L, a) in shown if not (0x1980 <= a < 0x1E80)]
    pn = [L for (L, a) in shown if 0x1980 <= a < 0x1E80]
    if not pf: bad += 1; continue
    tops.add(pf[0][0]); panels.add((pn[0], pn[-1]) if pn else None)
    # world line of each playfield line (mod 256 within the ring) minus screen line: must be constant
    def wy(a):
        o = (a - 0x3000) % 20480
        return ((o // 640) * 8 + (o % 8))
    consts = set((wy(a) - L) % 256 for (L, a) in pf)
    if len(consts) != 1: bad += 1
    offsets.append(consts.pop())
moves = [((offsets[i + 1] - offsets[i] + 128) % 256) - 128 for i in range(len(offsets) - 1)]
print('frames with tearing/odd lines:', bad)
print('playfield top edge lines:', tops, ' panel lines:', panels)
print('map movement per TV frame (lines):', sorted(set(moves)))
f = 50
lines = out[f * 312:(f + 1) * 312]
runs = []
for (L, a, vs) in lines:
    L -= f * 312
    s = 'off' if a is None else ('panel' if 0x1980 <= a < 0x1E80 else 'pf')
    if not runs or runs[-1][0] != s: runs.append([s, L, L])
    else: runs[-1][2] = L
print(runs)
print([ (i,m) for i,m in enumerate(moves) if abs(m) > 8])
print(moves[:60])
