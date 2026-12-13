"""Sant Antoni: hard against the water at the bottom of the west wall road a
car can still turn away; a car onto the pavement and off is fine, but along
it, it crawls; a motorbike goes along it at speed (and onto the footpath), is
less bogged on the farmland but twitchy off the road; a boat moored at the
little pier at the farm track's end."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
def put(x, y, xl=0x80, yl=0x80):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = xl; m[S['pyl']] = yl; m[S['ps']] = 0
def at(): return (m[S['pxh']] - S['XMARGIN'] + m[S['pxl']] / 256, m[S['pyh']] - S['MARGIN'] + m[S['pyl']] / 256)
def go(n, *k):
    for _ in range(n): hold(b, 1, *k); m[S['wanted']] = 0
def drive(col, x, y, h, xl=0x80, yl=0x80):
    m[S['mode']] = 1; m[S['pcol']] = col; m[S['pdmg']] = 0; m[S['wanted']] = 0
    put(x, y, xl, yl); m[S['ph']] = h; m[S['mh']] = h; hold(b, 2)

# the bottom of the west wall road, hard against the water on the right
drive(0, 16, 86, 4, 0xE0)
go(120, ':')
p0 = at(); print('    the bottom:', p0)
ok(p0[1] > 98 and p0[1] < 100, 'down to the end of the wall road')
go(30, '/')
go(30, 'X', ':')
print('    backed up and turned:', at(), 'heading', m[S['ph']])
ok(m[S['ph']] != 4 and at()[0] < 16.5, 'backed up a bit: it can turn away from the water')

# a car along the pavement (row 79, x 17-27, beside the promenade)
drive(0, 17, 79, 0)
go(40, ':')
pc = at(); print('    a car along the pavement:', pc, 'speed', m[S['ps']])
ok(m[S['ps']] <= 40, 'along the pavement a car is held back (33.23: to 40, after 4 squares)')
drive(0, 17, 77, 0)
go(30, ':')
print('    on the road beside it:', at(), 'speed', m[S['ps']])
ok(m[S['ps']] > 60, 'on the road it goes')
# onto the pavement and off: full speed across it
drive(0, 30, 76, 4)
go(12, ':')
print('    across the pavement:', at(), 'speed', m[S['ps']])
ok(m[S['ps']] > 30, 'onto the pavement and off again: no crawl')

# a motorbike along the same pavement
drive(S['BIKECOL'], 17, 79, 0)
go(30, ':')
pb = at(); print('    a motorbike along the pavement:', pb, 'speed', m[S['ps']])
ok(m[S['ps']] > 40, 'a motorbike rides along the pavement')
# on the farmland: less bogged than a car, but it twitches
drive(0, 20, 5, 0)
go(40, ':')
cs = m[S['ps']]
drive(S['BIKECOL'], 20, 5, 0)
hs = set(); top = 0
for k in range(100):
    go(1, ':'); hs.add(m[S['ph']]); top = max(top, abs((m[S['ps']] ^ 0x80) - 0x80))
print('    farmland: a car', cs, 'a motorbike (top)', top, 'headings', sorted(hs))
ok(cs <= 24 and top > 40, 'on the red earth a motorbike beats a car')
ok(len(hs) > 1, 'off the road the motorbike twitches')

# the boat at the little pier at the farm track's end
m[S['mode']] = 0; put(16, 28); hold(b, 40); put(16, 15); hold(b, 10)
bt = [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_CAR'] and m[S['OCOL'] + i] == S['BOATCOL']]
pos = [(m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN']) for i in bt]
print('    boats:', pos)
ok((12, 15) in pos, 'a boat moored at the little pier')
put(13, 15, 0x50); m[S['ph']] = 8
hold(b, 2, 'RET'); hold(b, 6)
print('    in it?', v(b, 'mode'), v(b, 'pcol'), at())
ok(v(b, 'mode') == 1 and v(b, 'pcol') == S['BOATCOL'], 'from the pier into the boat')
# Cala Salada (the north): no cars down the last of the track to the beach; a motorbike goes on
NY = t87.NY
drive(0, 37, 13 - NY, 12)
go(60, ':')
pc = at(); print('    a car down to Cala Salada:', pc, repr(t87.panel_text(b, 1)))
ok(pc[1] + NY >= 11 and pc[1] + NY < 12, 'a car stops at the top of the track down to the beach')
drive(S['BIKECOL'], 37, 13 - NY, 12)
go(40, ':')
pb = at(); print('    a motorbike:', pb)
ok(pb[1] + NY < 9, 'a motorbike rides on down to the beach')
# the roads off the top of the map (Dafydd's restricted squares, 8 Dec): closed to cars
drive(0, 98, 14 - NY, 12, 0x80)
go(60, ':')
pr = at(); print('    a car up the road off the top:', pr, repr(ptext(b, 1)))
ok(pr[1] + NY >= 11 and pr[1] + NY < 12 and 'NO CARS' in ptext(b, 1), 'a car stops where the road off the top is closed')
drive(0, 58, 12 - NY, 12, 0x80)
go(40, ':')
pt = at(); print('    a car up the track off the top:', pt)
ok(pt[1] + NY >= 11 and pt[1] + NY < 12.5, 'and where the track off the top is closed')
print('FAILS:', fails)
