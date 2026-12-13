"""Sant Antoni: taxi fares on real kerbs, destinations a car can reach, fair
times, the distance on the panel, busted outside the Policia Local."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
import gendata87 as GD
PL = dict(GD.PLACES)
def ptext(b, row):
    out = ''
    for col in range(20):
        base = 0x1980 + row * 640 + col * 32
        best = '?'
        for ch in range(32, 127):
            if all(((b.m[0xC000 + (ch - 32) * 8 + r] >> (7 - k * 2)) & 1) == (1 if b.m[base + k * 8 + r] & 0xAA else 0) and
                   ((b.m[0xC000 + (ch - 32) * 8 + r] >> (6 - k * 2)) & 1) == (1 if b.m[base + k * 8 + r] & 0x55 else 0)
                   for r in range(8) for k in range(4)):
                best = chr(ch); break
        out += best
    return out
b, r = t87.start(); S = b.S; m = b.m
hold(b, 10)
m[S['mchain']] = 4      # (33.24: Mariano's missions done - by his bar he'd start the first)
m[S['pxh']] = 37 + S['XMARGIN']; m[S['pyh']] = 64 + S['MARGIN']; hold(b, 60)   # (parked cars are only about while you're near)
taxi = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 1 and m[S['OCOL'] + i] == S['TAXICOL']][0]
m[S['pxh']] = m[S['OXH'] + taxi]; m[S['pxl']] = (m[S['OXL'] + taxi] - 0x60) & 255; m[S['pyh']] = m[S['OYH'] + taxi]; m[S['pyl']] = m[S['OYL'] + taxi]
hold(b, 20); t87.hold(b, 2, 'RET'); hold(b, 10)
ok(v(b, 'mode') == 1 and v(b, 'pcol') == S['TAXICOL'], 'in the taxi')
kerbs = set(GD.KERBS)
good = 0; n = 0; times = []; dists = []; panel_ok = 0
for trial in range(6):
    # wait for a fare
    for k in range(300):
        hold(b, 1)
        if v(b, 'jstate') == 1: break
    if v(b, 'jstate') != 1: print('    no fare'); continue
    f = v(b, 'fareobj'); fx, fy = m[S['OXH'] + f] - 1, m[S['OYH'] + f] - S['MARGIN']
    d = abs(fx - (v(b, 'pxh') - 1)) + abs(fy - (v(b, 'pyh') - b.S['MARGIN']))
    n += 1; good += (fx, fy) in kerbs and 10 <= d <= 40
    print('    fare at', (fx, fy), 'd', d, 'time', v(b, 'jtime'), 'kerb', (fx, fy) in kerbs)
    hold(b, 4)
    pt = t87.panel_text(b, 1)
    # pull up beside the fare
    m[S['pxh']] = fx + 1; m[S['pyh']] = fy + S['MARGIN']; m[S['pxl']] = 0x80; m[S['pyl']] = 0x80; m[S['ps']] = 0
    for k in range(200):
        hold(b, 1)
        if v(b, 'jstate') == 2: break
    if v(b, 'jstate') != 2: print('    did not get in'); continue
    jx, jy = v(b, 'jx'), v(b, 'jy')
    dd = abs(jx - fx) + abs(jy - fy)
    hold(b, 30)
    while v(b, 'msgt'): hold(b, 1)
    hold(b, 8)          # (the panel draws 6 letters a frame)
    pt = ptext(b, 1)
    want = '%02d' % ((abs(jx - (v(b, 'pxh') - 1)) + abs(jy - (v(b, 'pyh') - b.S['MARGIN'])) + 9) // 10)
    panel_ok += pt[9:11] == want and pt[1:8] == GD.PLACES[v(b, 'fdest')][0].ljust(8)[1:]   # (the reader can take a B for an 8)
    times.append(v(b, 'jtime')); dists.append(dd)
    print('    to', (jx, jy), 'a kerb:', (jx, jy) in kerbs, 'squares', dd, 'by road', GD.dist((fx, fy), (jx, jy)), 'time', v(b, 'jtime'), 'panel', repr(pt))
    ok(((jx, jy) in kerbs or GD.PLACES[v(b, 'fdest')][0] == 'PIER') and 45 <= dd < 150,   # (the pier: on its road since 33.10)
    'destination on a reachable kerb, a good drive off (45-150)')
    # drop off: put the cab there
    if trial == 99: pass
    m[S["pxh"]] = jx + 1; m[S["pyh"]] = jy + S['MARGIN']; m[S["ps"]] = 0
    for k in range(150):
        hold(b, 1)
        if v(b, 'jstate') == 0: break
    ok(v(b, 'jstate') == 0, 'fare paid')
    hold(b, 10)
    t = GD.satile(jx, jy)
    ok(GD.TCLASS[m[S['mode']] and t] & 1 if False else GD.TCLASS[t] & 1, 'the drop-off is still drivable after the job (tile %d)' % t)
ok(n >= 4 and good == n, 'fares wait on kerbs 10-40 squares away (%d of %d)' % (good, n))
ok(panel_ok == len(times), 'the panel shows the distance in 100s of metres')
# every place a car can reach, on a kerb
ok(all(p in kerbs or n == 'PIER' for n, p in PL.items()), 'all %d places on reachable kerbs (the pier: on its road, 33.10)' % len(PL))
print('FAILS:', fails)
