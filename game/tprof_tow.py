import t87, os, collections
b, r = t87.start(); S = b.S; m = b.m
TOW = int(os.environ.get('TOW', 0))
marks = ['waitframe','setcrtc','sprites','drawplayer','drawmovers','colrest','player','camera','game','strips','colsetup','colfollow','stripfix','dp9']
mk = {S[n]: n for n in marks}
ev = []
o = b.step
def st(op):
    if b.pc in mk and b.vs_times: ev.append((len(b.vs_times)-1, b.cycles - b.vs_times[-1], mk[b.pc]))
    o(op)
b.step = st
m[S['mode']] = 1
def run(x, y, h, frames):
    m[S['pxh']] = x + 1; m[S['pyh']] = y + 4; m[S['ph']] = h; m[S['ps']] = 0
    if TOW:
        m[S['pcol']] = 4; m[S['mh']] = h
        if m[S['towobj']] > 23:
            sl = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
            m[S['OTYPE'] + sl] = 10; m[S['OCOL'] + sl] = 1; m[S['ODRAWN'] + sl] = 0; m[S['ONEED'] + sl] = 0
            m[S['towobj']] = sl
        m[S['OH'] + m[S['towobj']]] = h
    t87.hold(b, 200)
    del ev[:]
    for q in range(frames): t87.hold(b, 2, ':')
run(10, 21, 0, 40)
# per picture (pair of TV frames starting at waitframe)
pics = []; cur = None
for k, c, n in ev:
    if n == 'waitframe':
        if cur: pics.append(cur)
        cur = {'k': k}
    elif cur is not None:
        cur.setdefault(n, (k - cur['k']) * 39936 + c)
for n in marks[1:]:
    vals = sorted(p[n] for p in pics if n in p)
    if vals: print('%-11s median %6d max %6d' % (n, vals[len(vals)//2], vals[-1]))
print('ps', m[S['ps']])
