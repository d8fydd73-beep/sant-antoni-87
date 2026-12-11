from t87 import *
b, r = start()
def pos():
    return ((v(b,'pxh') - 1) + v(b,'pxl') / 256, (v(b,'pyh') - 4) + v(b,'pyl') / 256)
print('start', pos(), 'heading', v(b,'ph'), 'mode', v(b,'mode'))
for i in range(6):
    hold(b, 2, ':')
print('walked down', pos())
while v(b,'ph') != 0:
    hold(b, 2, 'Z')
print('turned to heading', v(b,'ph'))
for i in range(4):
    hold(b, 2, ':')
hold(b, 4)
print('walked right', pos(), 'map bad', check_map(b))
b.screenshot('w1.png')
hold(b, 2, 'RET'); hold(b, 2)
print('after RETURN: mode', v(b,'mode'), 'pos', pos(), 'heading', v(b,'ph'), 'panel', panel_text(b,0))
# drive right then down
for i in range(30): hold(b, 2, ':')
print('drove', pos(), 'speed', v(b,'ps'), 'map bad', check_map(b))
for i in range(40):
    if v(b,'ps') == 0 or v(b,'ps') > 127: break
    hold(b, 2, '/')
hold(b, 4)
print('braked', pos(), 'speed', v(b,'ps'))
hold(b, 2, 'RET'); hold(b, 4)
print('got out: mode', v(b,'mode'), 'pos', pos(), 'panel', panel_text(b,0))
cars = [(i, b.m[b.S['OXH']+i]-1, b.m[b.S['OYH']+i]-4) for i in range(24) if b.m[b.S['OTYPE']+i]==1]
print('parked cars now', cars)
print('rom writes', b.rom_writes, 'map bad', check_map(b))
b.screenshot('w2.png')
for i in range(3): hold(b, 2, 'X')
for i in range(3): hold(b, 2, ':')
hold(b, 6)
tv_picture(b, 'tv87.png')
