exec(open('tsa.py').read().split("fails = 0")[0])
b, r = t87.start(); S = b.S; m = b.m
for name,(x,y) in (('harbour',(53,104)),('westend',(43,73)),('church',(87,56)),('arenal',(118,107)),('coast',(22,40)),('newtown',(100,25))):
    m[S['mode']] = 1; m[S['pcol']] = 1; m[S['pxh']] = x+1; m[S['pyh']] = y+4; m[S['ps']]=0; m[S['ph']]=12
    hold(b, 300)
    print(name, check_map(b))
    t87.tv_picture(b, 'out/sa-%s.png' % name)
