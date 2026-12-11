exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
m[S['mode']] = 0
m[S['pxh']] = 50 + S['XMARGIN']; m[S['pyh']] = 82 + S['MARGIN']; hold(b, 60)
m[S['pxh']] = 50 + S['XMARGIN']; m[S['pyh']] = 97 + S['MARGIN']; hold(b, 200)
t87.tv_picture(b, 'out/sa14-pier.png')
m[S['mode']] = 1; m[S['pcol']] = S['BOATCOL']; m[S['ph']] = 4
m[S['pxh']] = 30 + S['XMARGIN']; m[S['pyh']] = 104 + S['MARGIN']; hold(b, 200)
t87.tv_picture(b, 'out/sa14-sea.png')
