"""Police chase: cars drawn right while the police chase you (3 stars).
One-picture differences where a police car meets new map strips are expected."""
import sys, os; sys.path.insert(0, '.')
import t87, tgame_chk, random
b, r = t87.start(); S = b.S; m = b.m
random.seed(7); m[S['mode']] = 1
b.verbose=False
snap={}
o=b.step
ARR=['OXL','OXH','OYL','OYH','OH','OFRM']
def st(op):
    if b.pc==S['drawmovers']:
        snap.clear(); snap.update({k: bytes(m[S[k]:S[k]+24]) for k in ARR})
    o(op)
b.step=st
def chk():
    cur={k: bytes(m[S[k]:S[k]+24]) for k in ARR}
    for k in ARR:
        if k in snap:
            for j in range(1,24):
                if m[S['OTYPE']+j]>=4: m[S[k]+j]=snap[k][j]
    n=t87.check_sprites(b)
    for k in ARR: m[S[k]:S[k]+24]=cur[k]
    return n
for (x, y, h) in ((10, 21, 0), (70, 22, 8), (29, 50, 12), (30, 8, 4), (21, 14, 2), (50, 40, 10), (35, 35, 14), (60, 20, 6)):
    m[S['pxh']] = x + 1; m[S['pyh']] = y + 4; m[S['ph']] = h; m[S['ps']] = 0
    for j in range(24):
        if m[S['OTYPE']+j]==5: m[S['OTYPE']+j]=0
    t87.hold(b, 60)
    for i in range(60):
        m[S['wanted']]=3
        t87.hold(b, 2, *random.choice([[':'], [':'], [':', 'Z'], [':', 'X'], ['/']]))
        n=chk()
        if n and i > 0:
            if 0: print('frame',i,'altf',hex(m[S['altf']]), [(j,m[S['OTYPE']+j],m[S['ODRAWN']+j], m[S['OXH']+j],m[S['OYH']+j]) for j in range(24) if m[S['OTYPE']+j]>=4], 'player', m[S['pxh']], m[S['pyh']])
            cnt=globals().get('cnt',0)+1; globals()['cnt']=cnt
print('bad frames', globals().get('cnt',0))
