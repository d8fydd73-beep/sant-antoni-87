exec(open('tsa.py').read().split("b, r = t87.start()")[0])
t87.SKIP_OPENING = False
b, r = t87.start(); S = b.S; m = b.m; SC = b.SC
hold(b, 20)
m[SC['gmet']] = 1; m[SC['trust']] = 52; m[S['inv']+2] = 6
def raw(n, *k):
    b.keys = set(t87.KEY[q] for q in k); b.run(until_vsync=b.vsync + n, max_cycles=(n + 4) * 300000)
raw(6, 'F0'); raw(20)
t87.tv_picture(b, 'out/sa12-status.png')
raw(6, 'F0'); hold(b, 40)
t87.tv_picture(b, 'out/sa12-after.png')
