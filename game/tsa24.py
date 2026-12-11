"""Sant Antoni (test 25): the traffic drives on the right; a car job delivered
damaged goes on - off to a garage, with time on the clock to get there, then
back to deliver it."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
from collections import Counter
c = Counter()
for f in range(500):
    hold(b, 1, ':' if f % 200 < 150 else 'Z'); m[S['wanted']] = 0
    for i in range(1, 24):
        if m[S['OTYPE'] + i] != S['OB_TRAF']: continue
        x = m[S['OXH'] + i] - S['XMARGIN']; y = m[S['OYH'] + i] - S['MARGIN']; h = m[S['OH'] + i]
        if h in (0, 8): lane, along = y % 7, x % 7
        elif h in (4, 12): lane, along = x % 7, y % 7
        else: continue
        if along >= 2: c[(h, lane)] += 1
print('   ', sorted(c.items()))
right = c[(0, 1)] + c[(8, 0)] + c[(4, 0)] + c[(12, 1)]
ok(right > 200 and right >= 0.95 * sum(c.values()), 'the traffic keeps to the right (%d of %d)' % (right, sum(c.values())))
# a car job delivered damaged
NY = t87.NY
def goto(p=None):
    x, y = p if p else (m[S['jx']], m[S['jy']])
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN'] - NY; m[S['pxl']] = m[S['pyl']] = 0x80; m[S['ps']] = 0
for i in range(1, 24):
    if m[S['OTYPE'] + i] in (S['OB_TRAF'], S['OB_COP']): m[S['OTYPE'] + i] = 0
m[S['job']] = 0; m[S['jstate']] = 1; m[S['pjob']] = 1; m[S['mode']] = 1; m[S['pcol']] = 0; m[S['wanted']] = 0
hold(b, 3)
drop = (m[S['jx']], m[S['jy']])
goto(); m[S['pdmg']] = 3; m[S['jtime']] = 3
hold(b, 3)
gar = (m[S['jx']], m[S['jy']])
print('    drop', drop, 'garage', gar, 'time', m[S['jtime']], 'state', m[S['jstate']])
ok(m[S['jstate']] == 3 and gar != drop and m[S['jtime']] > 20, 'delivered damaged: off to a garage, with time to get there')
for k in range(6): goto(gar); hold(b, 1)
ok(m[S['jstate']] == 2 and (m[S['jx']], m[S['jy']]) == drop and m[S['pdmg']] == 0, 'resprayed and mended: back to deliver it')
for k in range(10): goto(); hold(b, 1)
ok(m[S['jstate']] == 0, 'and delivered')
print('FAILS:', fails)
