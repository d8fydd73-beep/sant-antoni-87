"""Sant Antoni: boats.  Moored at the long pier's end, the west wall and the
marina (only about while you're near); in one you go on the water and not the
land, and not off the map; out of it onto the quay.  Neus at the pier end:
her smuggling run - a boat, out to the drop off the west coast, the packages
aboard, back and on foot to her."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
hold(b, 20)
m = b.m; m[b.S['okstate']] = 2                  # (the okupas done: Pepita won't call in the middle - tsa21)
for k in range(6): m[S['inv'] + k] = 0
def put(x, y, xl=0x80, yl=0x80):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = xl; m[S['pyl']] = yl
    m[S['ps']] = 0
def at(): return (m[S['pxh']] - S['XMARGIN'], m[S['pyh']] - S['MARGIN'])
def of(i): return (m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN'])
def boats(): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_CAR'] and m[S['OCOL'] + i] == S['BOATCOL']]
m[S['mode']] = 0
put(50, 96); hold(b, 60)
bs = boats()
print('    boats near the pier:', [of(i) for i in bs])
ok((52, 99) in [of(i) for i in bs] and (47, 95) in [of(i) for i in bs], 'boats moored by the long pier')
ok(t87.check_sprites(b) == 0, 'drawn right (bank D pictures)')
put(30, 40); hold(b, 120)
ok(not [i for i in boats() if of(i) == (52, 99)], 'far off, the pier boats aren\'t about (slots free for traffic)')
put(50, 86); hold(b, 60); put(50, 96); hold(b, 20)
ok((52, 99) in [of(i) for i in boats()], 'back near: there again')
# Neus at the pier end: her run
hold(b, 20)
NX, NY = SC['NEUSX'], SC['NEUSY']
neus = [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_WALKER'] and of(i) == (NX, NY) and m[b.SB['OPLAN'] + i] == 0xFE]   # (33.15: standing there - not a passer-by on her square)
ok(len(neus) == 1, 'Neus at the end of the long pier')
put(NX, NY - 1); hold(b, 6)
print('    Neus:', repr(ptext(b, 1)), 'story', v(b, 'story'), 'mstep', m[SC['mstep']], 'met', m[S['gmet']], 'trust', m[S['trust'] + 1])
ok(v(b, 'story') == 1 and m[SC['mstep']] == SC['MBOAT'] and m[S['gmet']] & 2 and m[S['trust'] + 1] == 40, 'her run on; the harbour family met (trust 40)')
hold(b, 20)
ok((v(b, 'jx'), v(b, 'jy')) == (52, 99) or (v(b, 'jx'), v(b, 'jy')) == (47, 95), 'the arrow at a moored boat')
# get into the boat at (52, 99) from the quay
put(51, 99, 0xD0); m[S['ph']] = 0
hold(b, 2, 'RET'); hold(b, 6)
print('    in the boat?', v(b, 'mode'), v(b, 'pcol'), at())
ok(v(b, 'mode') == 1 and v(b, 'pcol') == S['BOATCOL'], 'from the quay into the boat')
ok(m[SC['mstep']] == SC['MSEA'], 'out to the drop')
# on the water: it goes; at the quay it stops
m[S['ph']] = 4; m[S['mh']] = 4
for k in range(30): hold(b, 1, ':')
p1 = at()
print('    sailing south:', p1, 'speed', m[S['ps']])
ok(p1[1] > 100 and tile_at(b, *p1) == S['T_WATER'], 'sails on the water')
m[S['ph']] = 8; m[S['mh']] = 8; m[S['ps']] = 0
for k in range(40): hold(b, 1, ':')
p2 = at()
print('    west into the pier:', p2)
ok(tile_at(b, *p2) == S['T_WATER'], 'never onto the land (the pier stops it)')
# not off the map
put(1, 60); m[S['ph']] = 8; m[S['mh']] = 8
for k in range(40): hold(b, 1, ':')
ok(at()[0] >= 1, 'not off the edge of the map (%d)' % at()[0])
# the drop
put(SC['SEAX'], SC['SEAY']); hold(b, 6)
print('    drop:', repr(ptext(b, 1)), m[S['inv']:S['inv'] + 6] if False else list(m[S['inv']:S['inv'] + 6]))
ok(m[SC['mstep']] == SC['MNEUS'] and 1 in list(m[S['inv']:S['inv'] + 6]), 'stopped at the drop: the packages aboard')
hold(b, 20)
ok(ptext(b, 0)[6] == '!', 'contraband on the panel')
# back: out of the boat onto the quay beside it, on foot to Neus
money = v(b, 'money') + 256 * m[S['money'] + 1]
put(52, 99, 0x30); m[S['ph']] = 12; m[S['ps']] = 0; hold(b, 4)
hold(b, 2, 'RET'); hold(b, 6)
print('    out:', v(b, 'mode'), at())
ok(v(b, 'mode') == 0 and tile_at(b, *at()) != S['T_WATER'], 'out of the boat onto the pier')
put(NX, NY - 1); hold(b, 6)
money2 = v(b, 'money') + 256 * m[S['money'] + 1]
print('    Neus paid:', repr(ptext(b, 1)), money2 - money, 'trust', m[S['trust'] + 1])
ok(v(b, 'story') == 2 and money2 - money == 600 and 1 not in list(m[S['inv']:S['inv'] + 6]) and m[S['trust'] + 1] == 60, 'Neus takes them: 600, trust 60')
hold(b, 80)
ok(v(b, 'story') == 2, 'standing by her still: no new run straight away')
m[SC['hchain']] = 4                  # (her family's own missions done: tsa19)
put(NX, NY - 8); hold(b, 10); put(NX, NY - 1); hold(b, 6)
ok(v(b, 'story') == 1 and m[SC['mstep']] == SC['MBOAT'], 'walk away and back: another run')
print('FAILS:', fails)
