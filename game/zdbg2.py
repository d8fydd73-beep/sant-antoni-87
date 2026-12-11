exec(open('tsa.py').read().split("fails = 0")[0])
from beeb import Halt
b, r = t87.start(); S = b.S; m = b.m
def call_gettile(x,y):
    m[S['gx']]=x; m[S['gy']]=y
    m[0x0D3F]=0
    sp=b.sp; b.push(0x0D); b.push(0x3E); b.pc=S['gettile']
    b.run(max_cycles=5000, stop_pc=0x0D3F) if False else None
    for i in range(400):
        if b.pc==0x0D3F: break
        b.step(m[b.pc])
    return b.a
bad=0
for y in (0,10,62,63,64,100,125,126,127,150,188,189,190,213,240,245):
    for x in (10,80,100,150):
        g=call_gettile(x,y); w=tile_at(b,x,y)
        if g!=w: bad+=1; print('x',x,'y',y,'got',g,'want',w)
print('bad',bad)
