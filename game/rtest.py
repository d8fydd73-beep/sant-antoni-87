import sys
sys.path.insert(0, 'tools')
exec(open('test.py').read().split("hold(80)")[0])
from crtc import simulate, LINE
DEF = {1: 80, 4: 38, 5: 0, 6: 32, 7: 34, 8: 0, 9: 7, 12: 6, 13: 0}

def regs_at(t):
    r = [0] * 32
    for k, v in DEF.items(): r[k] = v
    for (c, reg, val) in b.crtc_log:
        if c < t: r[reg] = val
    return r

vs_times = []
orig_irq = b.vsync_irq
def vi():
    vs_times.append(b.cycles); orig_irq()
b.vsync_irq = vi

def check_frames(keys, n=40, show=False):
    hold(4, *keys)
    t0 = vs_times[-1]
    cam = (v('ncll') + 256 * v('nclh'), v('ncamxl') + 256 * v('ncamxh'))
    hold(n, *keys)
    # state at t0: in cycle A at its vsync row (4), line 0, MA = panel
    r = regs_at(t0)
    out = simulate(b, t0, 312 * (n - 2), r, 4, 0x1700 // 8)
    vsl = [L for (L, a, vs) in out if vs]
    gaps = [vsl[i + 1] - vsl[i] for i in range(len(vsl) - 1)]
    return out, vsl, gaps

print('irq count before', b.irq_count)
out, vsl, gaps = check_frames([':'], 30)
print('vsyncs at lines', vsl[:6], 'gaps', set(gaps), 'user irqs', b.irq_count)
t0 = vs_times[-6]
print('writes in one frame (line after vsync: reg=val):')
for (c, reg, val) in b.crtc_log:
    if t0 <= c < t0 + 312 * LINE:
        print('  %5.1f R%d=%d' % ((c - t0) / LINE, reg, val))
import crtc
r = regs_at(t0)
print('regs at t0', {k: r[k] for k in (4,5,6,7,8,12,13)})
c = crtc.CRTC(r, 4, 0x560)
log = [w for w in b.crtc_log if w[0] >= t0]; k = 0
prev = None
for L in range(330):
    t = t0 + L * LINE
    while k < len(log) and log[k][0] < t:
        c.r[log[k][1]] = log[k][2]; k += 1
    st = (c.row, c.adj is not None)
    a, vs = c.line()
    if c.row == 0 and c.ra == 0 and c.adj is None: print('  new cycle starts after line', L, 'ma', hex(c.ma))
    if vs: print('  VSYNC at line', L)
