"""Tearing: a newly scrolled-in map strip must be drawn before the beam shows it.
Records every byte written by the map-strip code (drawcell/drawrow/drawcol, not the
player's restore) and checks, with the crtc model, that no such byte lands on a
screen line in the same TV frame after that line was shown."""
import t87, bisect
from crtc import simulate
b, r = t87.start()
S = b.S; m = b.m
names = sorted((v, k) for k, v in S.items() if 0x8000 <= v < 0xC000 and not k.startswith('_'))
keys = [n[0] for n in names]
def rname(pc):
    i = bisect.bisect_right(keys, pc) - 1
    return names[i][1] if i >= 0 else '?'
STRIP = {'colrows', 'cw1', 'cw2', 'cw3', 'exposerows', 'ex5', 'ex7', 'expose', 'ex1', 'ex2', 'ex3', 'ex3a', 'ex4', 'ex4a',
         'drawrow', 'dro1', 'dro1a', 'dro2', 'dro3', 'dro4', 'dro5', 'drawcol', 'dco1', 'dco2', 'dco4'}
writes = []
ow = b.wr
def wr(a, v):
    if 0x3000 <= a < 0x8000 and v != m[a]:
        stk = [m[0x100 + j] + 256 * m[0x101 + j] for j in range(b.sp + 1, min(b.sp + 12, 0xFF))]
        callers = {rname(x) for x in stk if 0x8000 <= x < 0xC000} | {rname(b.pc)}
        if (callers & STRIP or any(c.startswith('cw') for c in callers)) and not callers & {'restorebox', 'rb1', 'rb2', 'rb3', 'redraw', 'rd1'}:
            # rows drawn at the end of a frame are for the next frame; columns for this one
            writes.append((b.cycles, a, 'next' if callers & {'strips', 'sq1', 'sq2', 'colfollow', 'cg1', 'cg2', 'cg9'} else 'now', tuple(sorted(callers))))
    ow(a, v)
b.wr = wr
import collections
CR = {}; PL = []; CNT = {}; DBG = []; TL = {}
o2 = b.step
def st(op):
    if b.pc == S['colrows'] and b.vs_times:
        CR.setdefault(len(b.vs_times) - 1, []).append((b.cycles - b.vs_times[-1], b.a, m[S['crow']], m[S['ncols']]))
    if b.pc in (S['cellsrc'], S['gettile'], S['copy8'], S['celladdr'], S['gto1']) and b.vs_times:
        CNT.setdefault(len(b.vs_times) - 1, collections.Counter())[rname(b.pc)] += 1
    if b.pc in (S['setcrtc'], S['strips'], S['stripfix'], S['waitframe'], S['colfollow'], S['game']) and b.vs_times:
        TL.setdefault(len(b.vs_times) - 1, []).append((rname(b.pc), b.cycles - b.vs_times[-1], m[S['stage']]))
    if b.pc == S['dp9'] and b.vs_times:
        ncl = m[S['ncll']] + 256 * m[S['nclh']]
        spy = m[S['spyl']] + 256 * m[S['spyh']]
        if spy > 32767: spy -= 65536
        sl = m[S['sline']]
        due = (40 - sl + spy - ncl) * 128          # beam at the top of the player's picture
        PL.append((len(b.vs_times) - 1, b.cycles - b.vs_times[-1], due))
    if b.pc in (S['clipdraw'], S['restorebox'], S['markover'], S['drawneeded']) and b.vs_times:
        CR.setdefault(len(b.vs_times) - 1, []).append((rname(b.pc), b.cycles - b.vs_times[-1], m[S['oi']]))
    o2(op)
b.step = st
# drive: get into the car, then flat out left/right and up/down on straight roads
m[S['mode']] = 1
CHECK = []; RUNS = []
import os
WANT = int(os.environ.get('WANTED', 0))
TOW = int(os.environ.get('TOW', 0))
TAXI = int(os.environ.get('TAXI', 0))
def run(x, y, h, frames):
    if WANT: m[S['wanted']] = WANT
    m[S['pxh']] = x + 1; m[S['pyh']] = y + 4; m[S['ph']] = h; m[S['ps']] = 0
    if TAXI: m[S['pcol']] = 5      # in the taxi (its pictures from bank B)
    if TOW:     # in the tow truck, a car on the hook
        m[S['pcol']] = 4; m[S['mh']] = h
        if m[S['towobj']] > 23:
            sl = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
            m[S['OTYPE'] + sl] = 10; m[S['OCOL'] + sl] = 1; m[S['ODRAWN'] + sl] = 0; m[S['ONEED'] + sl] = 0
            m[S['towobj']] = sl
        m[S['OH'] + m[S['towobj']]] = h
    t87.hold(b, 200)                         # let the camera catch up (not checked)
    k0 = len(b.vs_times)
    for q in range(frames):
        if WANT: m[S['wanted']] = WANT
        t87.hold(b, 2, ':')
    CHECK.extend(range(k0, len(b.vs_times) - 1)); RUNS.append(k0)
run(10, 21, 0, 60)     # right along a horizontal road (y = 21)
run(70, 22, 8, 60)     # left
run(29, 50, 12, 50)    # up a vertical road (x = 29)
run(30, 8, 4, 50)      # down
run(22, 14, 6, 50)     # diagonally down-left across the blocks (off road: it scrapes along)
run(40, 50, 14, 50)    # up-right
DEF = {1: 80, 4: 38, 5: 0, 6: 32, 7: 34, 8: 0, 9: 7, 12: 6, 13: 0}
tears = 0; frames = 0; late = []; margins = []
def frame_shown(k):
    t0 = b.vs_times[k]
    rr = [0] * 32
    for kk, val in DEF.items(): rr[kk] = val
    for (c, reg, val) in b.crtc_log:
        if c < t0: rr[reg] = val
    out = simulate(b, t0, 312, rr, b.S.get('VSROW', 4), S['CYCA'] // 8)
    shown = {}; pic = None
    for (L, a, v_) in out:
        if a is None or a < 0x3000: continue
        if pic is None: pic = a
        for c in range(80):
            ad = a + c * 8
            while ad >= 0x8000: ad -= 0x5000
            shown[ad] = t0 + L * 128 + c
    return shown, pic
SH = {}
def get(k):
    if k not in SH: SH[k] = frame_shown(k)
    return SH[k]
wi = 0
for k in CHECK:
    t0 = b.vs_times[k]; t1 = b.vs_times[k + 1]
    shown, pic = get(k)
    nxt_shown, nxt_pic = get(k + 1) if k + 2 < len(b.vs_times) else ({}, None)
    frames += 1
    while wi < len(writes) and writes[wi][0] < t0: wi += 1
    j = wi; bad = 0
    while j < len(writes) and writes[j][0] < t1:
        tw, ad, kind, cl = writes[j]
        if kind == 'now' and ad in shown:
            margins.append(shown[ad] - tw)
            if shown[ad] < tw: bad += 1; late.append(('late', k, tw - t0, shown[ad] - t0, cl))
        if kind == 'next':
            if ad in shown and shown[ad] > tw: bad += 1; late.append(('early', k, tw - t0, shown[ad] - t0, cl))
            elif nxt_pic == pic and ad in nxt_shown: bad += 1; late.append(('early-next-frame', k, tw - t0, nxt_shown[ad] - t0, cl))
        j += 1
    if bad:
        tears += 1
        for kk in (k - 1, k, k + 1): print('  TV frame', kk, [x for x in TL.get(kk, []) if x[0] != 'waitframe' or True][:12])
import collections
print(collections.Counter((x[0], x[4]) for x in late).most_common(8)); print([ (l[0], l[1], l[2], l[3]) for l in late[:6]])
_first = {}
for p in PL:
    _first.setdefault(p[0], p)
late_first = [p for p in _first.values() if p[0] in set(CHECK) and p[1] > p[2]]
print('first drawing of the player after the beam reached him:', len(late_first), 'of', sum(1 for p in _first.values() if p[0] in set(CHECK)))
late_p = [p for p in PL if p[0] in set(CHECK) and p[1] > p[2]]
print('player drawn after the beam reached him:', len(late_p), 'of', sum(1 for p in PL if p[0] in set(CHECK)), late_p[:4], 'closest margin (cycles):', min(p[2] - p[1] for p in PL if p[0] in set(CHECK)))
print('closest new-column margin (cycles):', min(margins) if margins else None)
print('strip bytes written', len(writes), 'frames checked', frames, 'frames with tearing', tears)
import tgame_chk
print('map wrong bytes now:', tgame_chk.check_map(b))

import bisect as _b
badk = sorted(set(x[1] for x in late))
print('runs', RUNS); print('bad per run', collections.Counter(_b.bisect_right(RUNS, k) for k in badk))
