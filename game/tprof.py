from t87 import *
import random
b, r = start()
S=b.S; m=b.m
ml = S['main']; frames=[]; cur={}
watch = {S['game']:'game', S['camera']:'camera', S['sprites']:'sprites', S['expose']:'expose', S['stripfix']:'stripfix', S['player']:'player', S['readkeys']:'keys', S['syncplayer']:'sync', S['setcrtc']:'crtc'}
rets = {}
o2 = b.step
state={'name':None,'t':0}
def st(op):
    pc=b.pc
    if pc == ml:
        frames.append(dict(cur)); cur.clear()
    # calls from main: JSR at main+... we time by entry and return to main region
    if pc in watch:
        state['name']=watch[pc]; state['t']=b.cycles
    elif state['name'] and S['main'] <= pc < S['main']+40:
        cur[state['name']] = cur.get(state['name'],0) + b.cycles-state['t']; state['name']=None
    o2(op)
b.step = st
m[S['pxh']] = 33 + 1; m[S['pyh']] = 21 + 4; m[S['ph']] = 0
hold(b, 2, 'RET'); hold(b, 2)
random.seed(4)
for i in range(120):
    hold(b, random.randint(4, 16), *random.choice([[':'], [':', 'Z'], [':', 'X'], ['/'], [':']]))
tot=[sum(f.values()) for f in frames]
for i in sorted(range(len(frames)), key=lambda i:-tot[i])[:6]: print(i, tot[i], frames[i])
g=[f.get('game',0) for f in frames]; print('game max', max(g), 'avg', sum(g)//len(g))
