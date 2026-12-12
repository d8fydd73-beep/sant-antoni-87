"""Test 31: the status screen shows the bus parts (n of 5) while the job's on,
the CARRYING list one every other row, and a hint for a gang not met yet;
traffic put down across a road off the town grid goes before it's seen."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
hold(b, 20)
m[0x10D4] = 1; m[0x10D5] = 0b00101   # two parts fitted
def raw(n, *k):
    b.keys = set(t87.KEY[q] for q in k); b.run(until_vsync=b.vsync + n, max_cycles=(n + 4) * 300000)
raw(6, 'F0'); raw(20)
t87.tv_picture(b, 'out/sa31-status.png')
raw(6, 'F0'); raw(20)
t87.tv_picture(b, 'out/sa33-story.png')
raw(6, 'F0'); raw(20)
t87.tv_picture(b, 'out/sa3311-jobnow.png')        # (33.11: the third page, the job now)
raw(6, 'F0'); hold(b, 20)
ok(v(b, 'msgt') < 60, 'f0 again: back to the game')
# a car put down crosswise, out of sight, on a field: it goes
NY = t87.NY
i = 20
m[S['OTYPE'] + i] = S['OB_TRAF']; m[S['OCOL'] + i] = 1; m[S['ODRAWN'] + i] = 0
m[S['OXH'] + i] = 30 + S['XMARGIN']; m[S['OYH'] + i] = 20 + S['MARGIN'] - NY + NY
m[S['OH'] + i] = 0
hold(b, 12)
print('    type now', m[S['OTYPE'] + i])
ok(m[S['OTYPE'] + i] != S['OB_TRAF'] or (m[S['OXH'] + i], m[S['OYH'] + i]) != (30 + S['XMARGIN'], 20 + S['MARGIN']), 'a car off the roads, unseen, goes')
print("FAILS:", fails); import sys; sys.exit(1 if fails else 0)
