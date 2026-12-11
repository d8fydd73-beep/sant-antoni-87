exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
NY = t87.NY
def put(x, y):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y - NY + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80; m[S['ps']] = 0
def settle(y):
    for k in range(40):
        hold(b, 10)
        if abs(m[S['camy']] + 256 * m[S['camyh']] - 2 * (y + 4) + 15) < 3: break
m[S['mode']] = 0
put(84, 92); settle(92); hold(b, 20)
print(check_map(b)); t87.tv_picture(b, 'out/sa23-fincas.png', scale=2)
put(66, 41); settle(41); hold(b, 20)
print(check_map(b)); t87.tv_picture(b, 'out/sa23-pepe.png', scale=2)
