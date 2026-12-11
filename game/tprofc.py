import t87, collections
b, r = t87.start(); S = b.S; m = b.m
m[S['mode']] = 1
m[S['pxh']] = 71; m[S['pyh']] = 26; m[S['ph']] = 8; m[S['ps']] = 0
t87.hold(b, 200)
names = sorted((v, k) for k, v in S.items() if 0x8000 <= v < 0xC000 and not k.startswith('_'))
import bisect
keys = [n[0] for n in names]
def rname(pc):
    i = bisect.bisect_right(keys, pc) - 1
    return names[i][1]
# routine owning each pc: map labels to their enclosing routine (labels without digits suffix heuristics)
ROUT = ['colrows', 'cellsrc', 'gettile', 'overtile', 'celladdr', 'copy8']
starts = sorted((S[n], n) for n in ROUT)
cnt = collections.Counter(); inside = [False]
o = b.step
st_cycles = [0]
def st(op):
    c0 = b.cycles
    o(op)
    if inside[0]:
        # attribute by innermost routine start <= pc
        pc = b.pc
        best = None
        for a, n in starts:
            if a <= pc: best = n
        cnt[rname(pc)] += b.cycles - c0
b.step = st
o2 = b.step
calls = []
def st2(op):
    if b.pc == S['colrows']: inside[0] = True; calls.append(b.cycles)
    if b.pc == S['sprites'] or b.pc == S['stripfix']: inside[0] = False
    o2(op)
b.step = st2
m[S['ph']] = 8
t87.hold(b, 120, ':')
tot = sum(cnt.values())
print('total', tot, 'calls', len(calls))
for k, v in cnt.most_common(25): print('%-10s %6d %4.1f%%' % (k, v, 100 * v / tot))
