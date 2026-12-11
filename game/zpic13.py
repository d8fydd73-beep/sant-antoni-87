exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
m[S['mode']] = 0
m[S['pxh']] = 13 + S['XMARGIN']; m[S['pyh']] = 97 + S['MARGIN']; hold(b, 250)
t87.tv_picture(b, 'out/sa13-wall.png')
