import sys, random
sys.path.insert(0, 'tools'); sys.path.insert(0, '.')
from asm import Assembler
from beeb import Beeb
import gen_data as G
sys.path.insert(0, '../gta'); import preview as P

a = Assembler().assemble_file('scroll.6502')
n, s, e, x = a.saves[0]
b = Beeb(); b.load(s, a.mem[s:e]); b.pc = x; b.sp = 0xFD
S = a.syms; m = b.m
KEY = {'Z': 98, 'X': 67, ':': 73, '/': 105}
def hold(f, *k):
    b.keys = set(KEY[q] for q in k); b.run(until_vsync=b.vsync + f, max_cycles=f * 300000)
    # finish the frame in progress: run on until the game waits for the next one
    wf = S['waitframe']
    for i in range(200000):
        if b.pc == wf: break
        if b.cycles >= b.next_vs: b.next_vs += 39936; b.vsync_irq()
        if b.t1_due is not None and b.cycles >= b.t1_due and not b.i and (b.uier & 0x40):
            b.t1_due = None; b.user_irq()
        b.step(m[b.pc])
def v(n): return m[S[n]]
def cam(): return v('camxl') + 256 * v('camxh'), v('camy')

def check(tag):
    """compare the displayed screen with the map at the camera, ignoring the car"""
    cx0, cy0 = cam()
    start = ((v('pfh') << 8) | v('pfl')) * 8
    exp_start = 0x3000 + ((cy0 % 32) * 640 + cx0 * 8) % 20480
    assert start == exp_start, (hex(start), hex(exp_start))
    sbx = v('sbxl') + 256 * v('sbxh'); spy = v('spyl') + 256 * v('spyh')
    dbx = v('dbxl') + 256 * v('dbxh'); dpy = v('dpyl') + 256 * v('dpyh')
    bad = 0
    for r in range(31):
        for c in range(80):
            wx, wy = cx0 + c, cy0 + r
            if sbx <= wx < sbx + 4 and spy // 8 <= wy <= (spy + 15) // 8:
                continue
            if v('drawn') and dbx <= wx < dbx + 4 and dpy // 8 <= wy <= (dpy + 15) // 8:
                continue
            tx_, ty_ = wx // 4 - 1, wy // 2 - 4
            t = P.tile(tx_, ty_) if (0 <= tx_ < 80 and 0 <= ty_ < 60) else 8
            data = G.tile_bytes(G.TILES[t])
            want = data[(wy % 2) * 32 + (wx % 4) * 8:(wy % 2) * 32 + (wx % 4) * 8 + 8]
            ad = start + r * 640 + c * 8
            if ad >= 0x8000: ad -= 0x5000
            got = list(m[ad:ad + 8])
            if got != want: bad += 1
    print(tag, 'cam', (cx0, cy0), 'car', (v('pxh'), v('pyh')), 'head', v('ph'), 'spd', v('ps'), 'bad cells', bad)
    return bad

hold(80); check('start'); b.screenshot('p0.png')
random.seed(3)
total = 0
for i in range(60):
    k = random.choice([[':'], [':', 'Z'], [':', 'X'], ['/'], [], ['/', 'Z']])
    hold(random.randint(10, 60), *k)
    total += check('step %d %s' % (i, ''.join(k)))
b.screenshot('p1.png')
print('TOTAL BAD', total)
