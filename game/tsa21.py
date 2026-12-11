"""Sant Antoni: the okupas and the old bus.  Pepita calls once you've done two
of Mariano's or the harbour's jobs; at the finca (top-left) she sets you on
the five parts, each with its catch (the battery bought or lifted, the
radiator behind a lock that wants the crowbar, a patrol at the marina, Pepe
after you on his tractor for his fan belt); fitted at the bus in more than
one trip, the okupas walk over and get on, you drive it to the Ibiza road
(slowly), and Pepe pays."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m; SC = b.SC
from asm import Assembler
SD = t87.oldsyms(Assembler().assemble_file('bankd.6502').syms)
hold(b, 20)
for k in range(6): m[S['inv'] + k] = 0
def put(x, y, xl=0x80, yl=0x80):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = xl; m[S['pyl']] = yl
    m[S['ps']] = 0
def of(i): return (m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN'])
def money(): return m[S['money']] + 256 * m[S['money'] + 1]
def inv(): return list(m[S['inv']:S['inv'] + 6])
def mt(): return m[S['mstep']]
def msg(): return ptext(b, 1).replace('8', 'B')
def ents(): return [m[S['okent'] + k] for k in range(5)]
def calm(): m[S['wanted']] = 0
BX, BY = SD['BUSX'], SD['BUSY']; PX, PY = SD['PEPX'], SD['PEPY']
def to_finca():
    m[S['mode']] = 0; calm()
    put(PX + 1, PY - 10); hold(b, 30); put(PX + 1, PY - 5); hold(b, 30)    # (down the finca's track from the Cala Salada road)

# not before two jobs
m[S['mchain']] = 1; m[S['hchain']] = 0; hold(b, 20)
ok(m[S['okstate']] == 0 and v(b, 'story') == 2, 'one job done: Pepita hasn\'t called')
m[S['hchain']] = 1; hold(b, 6)
print('    call:', repr(msg()), 'mstep', mt(), 'story', v(b, 'story'))
ok(mt() == S['MOKCALL'] and v(b, 'story') == 1 and 'PEPITA' in msg(), 'two jobs done: Pepita calls')
ok((v(b, 'jx'), v(b, 'jy')) == (PX, PY), 'the arrow at the finca\'s gate')

to_finca()
e = ents(); print('    at the finca:', e, [(of(s), m[S['OTYPE'] + s]) for s in e if s < 24])
ok(all(s < 24 for s in e), 'Pepita, the okupas, Pepe and the bus about')
ok(m[S['OTYPE'] + e[4]] == S['OB_CAR'] and m[S['OCOL'] + e[4]] == S['BUSCOL'] and of(e[4]) == (BX, BY), 'the old bus in the yard')
ok(t87.check_sprites(b) == 0, 'drawn right')
put(PX, PY + 1); hold(b, 6)
m[S['msgt']] = 0
# in the old bus before it's mended: it won't start (and no second bus turns up)
bs = e[4]
m[S['pxh']] = m[S['OXH'] + bs]; m[S['pxl']] = (m[S['OXL'] + bs] - 0x60) & 255
m[S['pyh']] = m[S['OYH'] + bs]; m[S['pyl']] = m[S['OYL'] + bs]; m[S['ph']] = 0
hold(b, 2, 'RET'); hold(b, 4)
p0 = (v(b, 'pxh'), v(b, 'pxl'))
for k in range(30): hold(b, 1, ':')
print('    in the old bus:', p0, (v(b, 'pxh'), v(b, 'pxl')), v(b, 'mode'), v(b, 'pcol'), repr(msg()), 'speed', m[S['ps']], 'buses', sum(1 for i in range(1, 24) if m[S['OTYPE'] + i] == 1 and m[S['OCOL'] + i] == S['BUSCOL']))
ok(v(b, 'mode') == 1 and v(b, 'pcol') == S['BUSCOL'] and m[S['ps']] == 0 and (v(b, 'pxh'), v(b, 'pxl')) == p0 and 'START' in msg(), 'in the old bus: it won\'t start')
ok(sum(1 for i in range(1, 24) if m[S['OTYPE'] + i] == 1 and m[S['OCOL'] + i] == S['BUSCOL']) == 0, 'and no second bus in the yard')
hold(b, 2, 'RET'); hold(b, 8)
ok(v(b, 'mode') == 0 and m[S['okent'] + 4] < 24 and m[S['OCOL'] + m[S['okent'] + 4]] == S['BUSCOL'], 'out again: the bus is the bus again')
put(PX, PY + 1); hold(b, 4)
print('    Pepita:', repr(msg()), 'mstep', mt())
ok(mt() == S['MOKHUNT'] and m[S['okstate']] == 1, 'beside Pepita: the parts')
ok(3 in inv(), 'and her crowbar, for the lock-up')
for k in range(6):
    if m[S['inv'] + k] == 3: m[S['inv'] + k] = 0      # (dropped: the lock-up wants it)
print('    arrow', v(b, 'jx'), v(b, 'jy'), repr(bytes(m[S['mname']:S['mname'] + 8])))
FB = (65, 43 - t87.NY)                # the fan belt, behind the farmhouse (the north: the map's row 43)
ok((v(b, 'jx'), v(b, 'jy')) == FB, 'the arrow at the nearest: the fan belt behind the farmhouse')

# the fan belt: Pepe on his tractor
put(*FB); hold(b, 12)
an = m[S['angry']]
print('    fan belt:', repr(msg()), inv(), 'angry', an, m[S['OCOL'] + an] if an < 24 else None)
ok(12 in inv() and an < 24 and m[S['OCOL'] + an] == S['TRACTCOL'] and m[S['OTYPE'] + an] == S['OB_TRAF'], 'the fan belt: Pepe after you on his tractor')
hold(b, 20)
p0 = of(an); hold(b, 30); p1 = of(an)
print('    the tractor', p0, '->', p1)
ok(p0 != p1, 'and he drives at you')
put(BX + 1, BY + 1); hold(b, 8)
print('    fitted:', repr(msg()), 'parts', m[S['okparts']])
ok(m[S['okparts']] == 16 and 12 not in inv() and '1 OF 5' in msg(), 'at the bus: one fitted')
m[S['angry']] = 255

# the battery: bought
m[S['money']] = 0xF4; m[S['money'] + 1] = 1     # 500
put(41, 40); hold(b, 20); put(41, 48); hold(b, 12)
print('    battery:', repr(msg()), money(), inv())
ok(8 in inv() and money() == 300 and 'PAID' in msg(), 'the battery: bought, 200')
# the tyres
put(74, 26); hold(b, 20); put(74, 32); hold(b, 12)
ok(9 in inv() and 'TYRES' in msg(), 'the tyres off the heap')
# the radiator: no crowbar, no way in
put(34, 46); hold(b, 20); m[S['msgt']] = 0; put(34, 53); hold(b, 20)
print('    lock-up:', repr(msg()), inv())
ok(10 not in inv() and 'CROWBAR' in msg(), 'the lock-up: locked without the crowbar')
m[S['inv'] + 5] = 3; hold(b, 12)
print('    with the crowbar:', repr(msg()), inv(), 'wanted', v(b, 'wanted'))
ok(10 in inv() and v(b, 'wanted') >= 1, 'with the crowbar: forced, a star')
calm()
# the arrow: the fuel can still wanted
ok((v(b, 'jx'), v(b, 'jy')) == (38, 83), 'the arrow at the last part: the fuel can')
put(38, 76); hold(b, 20); put(38, 83); hold(b, 12)
print('    fuel:', repr(msg()), inv(), 'wanted', v(b, 'wanted'))
ok(11 in inv() and v(b, 'wanted') >= 1, 'the fuel can: a patrol saw you')
calm(); hold(b, 4)
ok((v(b, 'jx'), v(b, 'jy')) == (BX, BY), 'the lot on you: the arrow at the bus')

# called off on the way back (as a bust does): Pepita carries it on, what's fitted stays fitted
m[S['inv'] + 5] = 0
m[S['story']] = 2; m[S['mstep']] = 0
to_finca()
put(PX, PY + 1); hold(b, 8)
print('    Pepita again:', repr(msg()), 'mstep', mt(), 'parts', m[S['okparts']])
ok(mt() in (S['MOKHUNT'], S['MOKBOARD']) and v(b, 'story') == 1 and m[S['okparts']] & 16, 'called off: Pepita carries it on, the fan belt still fitted (and the rest, by the bus)')
put(BX + 1, BY + 1); hold(b, 8)
print('    all in:', repr(msg()), 'parts', m[S['okparts']], 'mstep', mt())
e = ents()
ok(m[S['okparts']] == 31 and mt() == S['MOKBOARD'], 'all five fitted: it runs')
ok(m[S['OTYPE'] + e[4]] == S['OB_CAR'], 'the bus is a vehicle now')
hold(b, 80)
print('    okupas:', m[S['okgone']], ents())
ok(m[S['okgone']] & 6 == 6, 'the okupas walk over and get on')
bs = e[4]
m[S['pxh']] = m[S['OXH'] + bs]; m[S['pxl']] = (m[S['OXL'] + bs] - 0x60) & 255
m[S['pyh']] = m[S['OYH'] + bs]; m[S['pyl']] = m[S['OYL'] + bs]; m[S['ph']] = 0
hold(b, 2, 'RET'); hold(b, 8)
print('    in the bus:', repr(msg()), 'mode', v(b, 'mode'), 'pcol', v(b, 'pcol'), 'mstep', mt())
ok(v(b, 'mode') == 1 and v(b, 'pcol') == S['BUSCOL'] and mt() == S['MOKDRIVE'], 'in the bus: to the Ibiza road')
ok((v(b, 'jx'), v(b, 'jy')) == (SD['EDGEX'], SD['EDGEY']), 'the arrow at the Ibiza road')
# flat out on the track: never quick
put(45, 14); m[S['ph']] = 0; m[S['mh']] = 0
for k in range(50): hold(b, 1, ':'); calm()
print('    the bus flat out:', m[S['ps']])
ok(m[S['ps']] <= 64 and m[S['ps']] > 30, 'the old bus tops out at 64')
# out of it on the way: back in
m[S['ps']] = 0; hold(b, 2); hold(b, 2, 'RET'); hold(b, 6)
print('    out:', repr(msg()), 'mode', v(b, 'mode'), 'arrow', v(b, 'jx'), v(b, 'jy'))
ok(v(b, 'mode') == 0 and 'BUS' in msg() and abs(v(b, 'jx') - (v(b, 'pxh') - S['XMARGIN'])) < 2 and abs(v(b, 'jy') - (v(b, 'pyh') - S['MARGIN'])) < 2, 'got out: back in the bus (the arrow at it)')
m[S['mode']] = 1; m[S['pcol']] = S['BUSCOL']
mo = money()
put(SD['EDGEX'], SD['EDGEY']); hold(b, 8)
print('    the Ibiza road:', repr(msg()), money() - mo, 'mode', v(b, 'mode'), 'okstate', m[S['okstate']])
ok(m[S['okstate']] == 2 and money() - mo == 2000 and '2000' in msg() and v(b, 'mode') == 0 and v(b, 'story') == 2, 'at the Ibiza road: off they go, Pepe pays 2000')
hold(b, 40)
to_finca(); hold(b, 20)
e = ents(); print('    the finca after:', e)
ok(e[0] < 24 and e[3] < 24 and e[1] == 255 and e[2] == 255 and e[4] == 255, 'Pepe and Pepita at home; the okupas and the bus gone')
ok(mt() == 0 and v(b, 'story') == 2, 'no more calls from Pepita')
print('FAILS:', fails)
