"""Sant Antoni (test 23): traffic in the north - no car turning back and forth
across the Cala Salada road (put in a north-south lane where that road, off
the town's grid, crosses it), none on a road closed to cars off the top of the
map; the fincas' modules have terracotta roofs."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
NY = t87.NY
def put(x, y):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y - NY + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80; m[S['ps']] = 0
def cars():
    return [(i, m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN'] + NY) for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_TRAF'] and m[S['OCOL'] + i] != S['TRACTCOL']]   # (not a tractor ploughing: it stops for you)
for spot in ((70, 13), (95, 14), (64, 13)):
    put(*spot); m[S['mode']] = 0
    hist = {}; inclosed = 0
    for f in range(400):
        hold(b, 1); m[S['wanted']] = 0
        for (i, x, y) in cars():
            if 98 <= x <= 99 and 4 <= y <= 10: inclosed += 1
            hist[(i, x, y)] = hist.get((i, x, y), 0) + 1
    worst = max(hist.values()) if hist else 0
    print('   ', spot, 'longest on one square', worst, 'in the closed road', inclosed)
    ok(worst < 100 and inclosed == 0, 'traffic by %s: none stuck turning on the spot, none up the closed road' % (spot,))
ok(D['t'][40][64] == 33 and mkmap.TILE[33] == S['T_FINCA'], "Pepe's farmhouse: a finca's terracotta roofs")
print('FAILS:', fails)
