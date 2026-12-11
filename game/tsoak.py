from t87 import *
import random, sys
random.seed(int(sys.argv[1]))
b, r = start()
modes = set(); ins = 0; outs = 0; last = 0; badmap = 0
for i in range(500):
    k = random.choice([[':'], [':', 'Z'], [':', 'X'], ['/'], [], ['RET'], [':'], ['Z'], ['X']])
    hold(b, random.randint(2, 14), *k)
    md = v(b, 'mode')
    if md != last: (ins := ins + 1) if md else (outs := outs + 1)
    last = md
    assert b.sp > 0x80, 'stack'
    assert 1 <= v(b, 'pxh') <= 80 and 4 <= v(b, 'pyh') <= 63, ('off map', v(b, 'pxh'), v(b, 'pyh'))
    if i % 50 == 0: badmap += check_map(b)
print('seed', sys.argv[1], 'vsyncs', b.vsync, 'got in', ins, 'got out', outs, 'rom writes', b.rom_writes, 'map bad', badmap,
      'cars parked', sum(1 for j in range(12) if b.m[b.S['OTYPE'] + j] == 1))
