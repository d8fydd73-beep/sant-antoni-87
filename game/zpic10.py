exec(open('tsa.py').read().split("b, r = t87.start()")[0])
t87.SKIP_OPENING = False
b, r = t87.start(); S = b.S; m = b.m
hold(b, 70)
t87.tv_picture(b, 'out/sa10-quay.png')
m[S['pxh']] = S['BARX'] + S['XMARGIN']; m[S['pyh']] = S['BARY'] + 1 + S['MARGIN']
hold(b, 30)
t87.tv_picture(b, 'out/sa10-mariano-before.png')
m[S['pyh']] = S['BARY'] + S['MARGIN']; hold(b, 8)
t87.tv_picture(b, 'out/sa10-mariano-sold.png')
