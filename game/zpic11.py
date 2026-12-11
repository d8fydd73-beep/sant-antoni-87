exec(open('tsa.py').read().split("b, r = t87.start()")[0])
t87.SKIP_OPENING = False
b, r = t87.start(); S = b.S; m = b.m; SC = b.SC
hold(b, 20)
def put(x, y):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80
put(S["BARX"] + 1, S["BARY"] - 2); hold(b, 200)
t87.tv_picture(b, 'out/sa11-mariano.png')
put(S['BARX'], S['BARY'] - 1); hold(b, 10)
put(30, 70); hold(b, 10); hold(b, 30, 'F1'); hold(b, 4); put(31, 70); hold(b, 150)
t87.tv_picture(b, 'out/sa11-dropped.png')
m[S['story']] = 1; m[SC['mstep']] = 2; m[S['mode']] = 1; m[S['pcol']] = 0
put(SC['MEETX'], SC['MEETY'] + 1); m[S["ps"]] = 0; hold(b, 250)
t87.tv_picture(b, 'out/sa11-gang.png')
