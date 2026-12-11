"""A frame that runs long: setcrtc happens after the second split interrupt.
The panel must still be shown in the panel rows on the next TV frame."""
import t87
from crtc import simulate
b, r = t87.start()
t87.hold(b, 20)
S = b.S
done = []
o = b.step
def st(op):
    if b.pc == S['setcrtc'] and not done and b.vsync > b.vsync0 + 10:
        done.append(b.vsync)
        # a busy loop of about 200 lines, then on into setcrtc (interrupts carry on as normal)
        sc = S['setcrtc']
        code = [0xA2, 22, 0xA0, 0, 0x88, 0xD0, 0xFD, 0xCA, 0xD0, 0xF8, 0x4C, sc & 255, sc >> 8]
        b.m[0x1000:0x1000 + len(code)] = bytes(code)
        b.pc = 0x1000
    o(op)
b.vsync0 = b.vsync
b.step = st
t87.hold(b, 30)
print('late setcrtc at vsync', done, 'stage now', b.m[S['stage']])
# which CRTC start addresses were used for the panel rows in each TV frame since
DEF = {1: 80, 4: 38, 5: 0, 6: 32, 7: 34, 8: 0, 9: 7, 12: 6, 13: 0}
bad = 0
for k in range(len(b.vs_times) - 30, len(b.vs_times) - 2):
    t0 = b.vs_times[k]
    rr = [0] * 32
    for kk, val in DEF.items(): rr[kk] = val
    for (c, reg, val) in b.crtc_log:
        if c < t0: rr[reg] = val
    out = simulate(b, t0, 312, rr, b.S.get('VSROW', 4), 0x1700 // 8)
    panel = [a for (L, a, vs) in out if a is not None and 0x1980 <= a < 0x1E80]
    if len(panel) < 16: bad += 1
print('TV frames without the whole panel:', bad)
