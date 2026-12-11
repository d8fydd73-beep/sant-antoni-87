from t87 import *
import tgame_chk
check_map = tgame_chk.check_map
import random, sys
random.seed(int(sys.argv[1]))
b, r = start(); b.verbose = len(sys.argv) > 2
m = b.m; S = b.S
ins = outs = 0; last = 0; badmap = 0; badspr = 0
for i in range(400):
    if i % 25 == 0 and v(b, 'mode') == 0:
        cars = [j for j in range(1, 24) if m[S['OTYPE'] + j] == 1]
        j = random.choice(cars)
        m[S['pxh']] = m[S['OXH'] + j]; m[S['pxl']] = m[S['OXL'] + j]
        m[S['pyh']] = m[S['OYH'] + j]; m[S['pyl']] = (m[S['OYL'] + j] + 160) & 255
        if m[S['OYL'] + j] + 160 > 255: m[S['pyh']] += 1
        hold(b, 30)            # camera arrives
        hold(b, 2, 'RET'); hold(b, 2)
    k = random.choice([[':'], [':', 'Z'], [':', 'X'], ['/'], [], [':']])
    hold(b, random.randint(2, 12), *k)
    if i % 25 == 20:
        for t in range(30):
            if v(b, 'ps') == 0 or v(b, 'ps') > 200: break
            hold(b, 2, '/')
        hold(b, 4); hold(b, 2, 'RET'); hold(b, 2)
    md = v(b, 'mode')
    if md != last:
        if md: ins += 1
        else: outs += 1
    last = md
    assert b.sp > 0x80
    assert 1 <= v(b, 'pxh') <= 80 and 4 <= v(b, 'pyh') <= 63
    if i % 10 == 0:
        badmap += check_map(b); n_ = check_sprites(b); badspr += n_
        if n_: print('step', i, 'mode', v(b,'mode'), 'erow', v(b,'erow'), 'ecol', v(b,'ecol'), 'dmg', v(b,'pdmg'), 'health', v(b,'health'), 'msgt', v(b,'msgt'), 'objs', [(m[S['OTYPE']+j], m[S['ODRAWN']+j], m[S['ONEED']+j]) for j in range(14)])
print('seed', sys.argv[1], 'vsyncs', b.vsync, 'got in', ins, 'got out', outs, 'rom writes', b.rom_writes, 'map bad', badmap, 'sprite bad', badspr,
      'cars parked', sum(1 for j in range(14) if m[S['OTYPE'] + j] == 1))
