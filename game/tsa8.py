"""Sant Antoni: up by the farms a farmer ploughs the red earth on his tractor
(up and down the furrows, never off the field); pull him off and drive it
away - slowly; its picture comes from bank D, the vehicle bank."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
ok(m[S['bankD']] == t87.BANKD, 'the vehicle bank found (bank %d)' % m[S['bankD']])
TR = S['TRACTCOL']; OB_TRAF = S['OB_TRAF']
m[S['mode']] = 0
m[S['pxh']] = 52 + S['XMARGIN']; m[S['pyh']] = 14 + S['MARGIN']        # on the track through the farms
def tractor():
    for i in range(1, 24):
        if m[S['OTYPE'] + i] == OB_TRAF and m[S['OCOL'] + i] == TR: return i
t = None
for k in range(150):
    hold(b, 1)
    t = tractor()
    if t: break
ok(t is not None, 'a farmer out ploughing')
offsoil = 0; turns = 0; rows = set(); lasth = None; bad = 0
for k in range(800):
    hold(b, 1)
    if tractor() != t: print('    (gone)'); break
    if k % 20 == 0:                               # keep up with it (far-off traffic is cleared away)
        m[S['pxh']] = m[S['OXH'] + t]; m[S['pyh']] = m[S['OYH'] + t] - 3
    x, y = m[S['OXH'] + t] - S['XMARGIN'], m[S['OYH'] + t] - S['MARGIN']
    rows.add(y)
    if tile_at(b, x, y) != S['T_GRASS']: offsoil += 1
    h = m[S['OH'] + t]
    if lasth is not None and h != lasth: turns += 1
    lasth = h
    if k % 20 == 15:
        n = t87.check_sprites(b)
        if n: bad += 1; print('      sprites wrong', n, 'at frame', k)
print('    tractor', t, 'rows', sorted(rows), 'turns', turns)
ok(offsoil == 0, 'always on the red earth')
ok(turns >= 1 and len(rows) >= 2, 'turning at the furrow ends onto the next')
ok(bad == 0, 'drawn right (bank D picture)')
# in its way on foot: it waits, it doesn't drive over you
m[S['mode']] = 0
ahead = 1 if m[S['OH'] + t] == 0 else -1
px = (m[S['OXH'] + t] * 256 + m[S['OXL'] + t]) + ahead * 0x120; py = m[S['OYH'] + t] * 256 + m[S['OYL'] + t]
closest = 99
for k in range(100):
    m[S['pxh']], m[S['pxl']] = px >> 8, px & 255; m[S['pyh']], m[S['pyl']] = py >> 8, py & 255
    hold(b, 1)
    if tractor() != t: break
    d = abs(m[S['OXH'] + t] * 256 + m[S['OXL'] + t] - px) / 256
    closest = min(closest, d)
ok(closest > 0.8, 'waits for you in its way (closest %.2f squares)' % closest)
# knocked askew (as when the farmer takes it back): straight onto its furrow again
m[S['pxh']] = m[S['OXH'] + t]; m[S['pyh']] = m[S['OYH'] + t] - 4
m[S['OH'] + t] = 5; m[S['OYL'] + t] = 0x30
hold(b, 4)
ok(m[S['OH'] + t] in (0, 8) and m[S['OYL'] + t] == 0x80, 'back straight on its furrow (heading %d)' % m[S['OH'] + t])
# pull the farmer off and drive away
for k in range(16):
    dx, dy, face = [(0, 0xB0, 12), (0, -0xB0, 4), (0xB0, 0, 8), (-0xB0, 0, 0)][k % 4]   # beside it, facing it
    tx = m[S['OXH'] + t] * 256 + m[S['OXL'] + t] + dx; ty = m[S['OYH'] + t] * 256 + m[S['OYL'] + t] + dy
    m[S['pxh']], m[S['pxl']] = tx >> 8, tx & 255; m[S['pyh']], m[S['pyl']] = ty >> 8, ty & 255; m[S['ph']] = face
    hold(b, 2, 'RET'); hold(b, 2)
    if v(b, 'mode') == 1: break
print('    mode', v(b, 'mode'), 'pcol', v(b, 'pcol'), 'tries', k)
ok(v(b, 'mode') == 1 and v(b, 'pcol') == TR, 'pulled the farmer off: driving the tractor')
top = 0; x0, y0 = v(b, 'pxh'), v(b, 'pyh')
# (off across open earth: if the farmer was in an orchard, out onto an open field first)
spot = next((x, y) for y in range(2, 13) for x in range(16, 70)
            if all(tile_at(b, x + d, y) == S['T_GRASS'] for d in range(0, 8)))
m[S['pxh']] = spot[0] + S['XMARGIN']; m[S['pyh']] = spot[1] + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80
m[S['ph']] = 0; m[S['mh']] = 0; hold(b, 2)
x0, y0 = v(b, 'pxh'), v(b, 'pyh')
for k in range(80):
    hold(b, 1, ':'); top = max(top, v(b, 'ps') if v(b, 'ps') < 128 else 0)
moved = abs(v(b, 'pxh') - x0) + abs(v(b, 'pyh') - y0)
ok(moved >= 3, 'drives off across the field (%d squares)' % moved)
ok(0 < top <= S['TRACTMAX'], 'slow: top speed %d (a car: 112)' % top)
ok(t87.check_sprites(b) == 0, 'the player on the tractor drawn right')
t87.tv_picture(b, 'out/sa-tractor.png')
print('FAILS:', fails)
