exec(open('tsa.py').read().split("fails = 0")[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
cx0 = v(b, 'camxl') + 256 * v(b, 'camxh'); cy0 = v(b, 'camy') + 256 * m[S['camyh']]
start_ = 0x3000 + ((cy0 % 32) * 640 + cx0 * 8) % 20480
print('cam', cx0, cy0, 'ncamy', v(b,'ncamy'), m[S['ncamyh']])
found=0
for r_ in range(31):
    for c in range(0,80,4):
        wx, wy = cx0 + c, cy0 + r_
        ad = start_ + r_ * 640 + c * 8
        if ad >= 0x8000: ad -= 0x5000
        got=list(m[ad:ad+8])
        tx,ty=wx//4-1, wy//2-4
        t=tile_at(b,tx,ty)
        data=G.tile_bytes(TILES[t]); want=data[(wy%2)*32+(wx%4)*8:(wy%2)*32+(wx%4)*8+8]
        if got!=want and found<6:
            found+=1
            # which tile matches?
            cand=[(k,dy) for dy in range(-140,141,2) for k in [tile_at(b,tx,ty+dy//2)] if G.tile_bytes(TILES[k])[(wy%2)*32+(wx%4)*8:(wy%2)*32+(wx%4)*8+8]==got][:3]
            print('row',r_,'col',c,'tile',(tx,ty),t,'cands',cand)
