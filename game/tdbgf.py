import t87, random
b, r = t87.start()
random.seed(3)
for i in range(40):
    t87.hold(b, random.randint(2, 6), *random.choice([[':'], [':', 'Z'], ['/'], [':', 'X']]))
for k in (95, 96):
    t0 = b.vs_times[k]
    print('frame', k, 'vsync at', t0)
    for (c, reg, val) in b.crtc_log:
        if t0 - 2000 <= c < t0 + 312 * 128:
            print('   line %6.1f  R%d = %d' % ((c - t0) / 128, reg, val))
