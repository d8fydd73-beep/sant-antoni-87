import t87
b, r = t87.start()
S = b.S; m = b.m
ev = []
o = b.step
pcs = {S['colsetup']: 'setup', S['colrows']: 'colrows', S['sprites']: 'sprites', S['stripfix']: 'stripfix', S['waitframe']: 'wait', S['setcrtc']:'setcrtc'}
def st(op):
    if b.pc in pcs and b.vs_times:
        if not (ev and ev[-1][0] == 'wait' and pcs[b.pc] == 'wait'): ev.append((pcs[b.pc], b.cycles - b.vs_times[-1], m[S['ncols']] if b.pc == S['colrows'] else b.a, len(b.vs_times)))
    o(op)
b.step = st
m[S['mode']] = 1
m[S['pxh']] = 11; m[S['pyh']] = 25; m[S['ph']] = 0; m[S['ps']] = 0
t87.hold(b, 40); ev.clear()
t87.hold(b, 30, ':')
for e in ev[-40:]: print(e)
