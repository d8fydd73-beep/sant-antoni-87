import t87
b, r = t87.start()
S = b.S; m = b.m
m[S['mode']] = 1
m[S['pxh']] = 11; m[S['pyh']] = 25; m[S['ph']] = 0; m[S['ps']] = 0
t87.hold(b, 40)
o = b.step; log = []
def st(op):
    if b.pc == S['colrows']:
        log.append((len(b.vs_times), b.cycles - b.vs_times[-1], b.a, m[S['crow']], m[S['ncols']], m[S['camy']], m[S['spyl']] + 256*m[S['spyh']]))
    o(op)
b.step = st
t87.hold(b, 30, ':')
for l in log[-12:]: print(l)
print('pos', m[S['pxh']], m[S['pyh']], 'ps', m[S['ps']])
