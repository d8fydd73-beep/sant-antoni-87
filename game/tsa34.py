"""Sant Antoni (33.18): a mission's vehicle followed in and out.  Getting in
empties its object slot and getting out parks it in a new one - the boat
at Cala Salada took the first for "gone" (a new boat each time you got in:
you could never sail off), Xavi's police car and the customs man's car lost
track of the second."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
NY = t87.NY
MCL0 = S['MCL0']; MCPOL, MCPOLGO, MCSAIL, MCSAILGO = MCL0 + 6, MCL0 + 7, MCL0 + 18, MCL0 + 19
def put(x, y, car=None):
    if car is not None: m[S['mode']] = 1; m[S['pcol']] = car
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y - NY + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80; m[S['ps']] = 0
def of(i): return (m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN'] + NY)
def vehicles(col): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_CAR'] and m[S['OCOL'] + i] == col and (col != S['BOATCOL'] or of(i)[1] < 40)]   # (boats: Cala Salada's, not the marina's)
def beside(i, dy=-1):       # on foot, just off its end
    m[S['mode']] = 0
    y = m[S['OYH'] + i] * 256 + m[S['OYL'] + i] + dy * 0xA0
    m[S['pxh']] = m[S['OXH'] + i]; m[S['pxl']] = m[S['OXL'] + i]; m[S['pyh']] = y >> 8; m[S['pyl']] = y & 255
m[S['mchain']] = 4; m[S['okstate']] = 2; m[S['job']] = 0xFF; m[S['jstate']] = 0; m[S['wanted']] = 0

# ---- the boat at Cala Salada, at the very end ----
m[S['story']] = 1; m[S['mstep']] = MCSAIL; m[S['cchain']] = 7; m[S['mslot']] = 0xFF; m[S['ccar']] = 0xFF; m[S['cpt']] = 1
m[S['mode']] = 0; put(35, 9); hold(b, 20)
bs = vehicles(S['BOATCOL'])
print('    the boat:', bs, [of(i) for i in bs], 'mslot', m[S['mslot']])
ok(len(bs) == 1 and m[S['mslot']] == bs[0], 'the boat is there off the beach')
beside(bs[0], 1); hold(b, 2); t87.hold(b, 2, 'RET'); hold(b, 6)
print('    aboard:', m[S['mode']], m[S['pcol']], 'mstep', m[S['mstep']] - MCL0, 'boats left', vehicles(S['BOATCOL']), repr(ptext(b, 1)))
ok(m[S['mode']] == 1 and m[S['mstep']] == MCSAILGO, 'aboard: out to sea')
ok(vehicles(S['BOATCOL']) == [], 'no second boat left under you (33.18)')
for k in range(10): hold(b, 2)
ok(vehicles(S['BOATCOL']) == [], '... nor later')
# off it again on the beach, and back on
m[S['pyh']] = 7 - NY + S['MARGIN']; m[S['pyl']] = 0x10; m[S['ps']] = 0; hold(b, 2)
t87.hold(b, 2, 'RET'); hold(b, 6)
bs = vehicles(S['BOATCOL'])
print('    off it:', m[S['mode']], 'mstep', m[S['mstep']] - MCL0, 'boats', bs, 'mslot', m[S['mslot']])
ok(m[S['mode']] == 0 and len(bs) == 1 and m[S['mslot']] == bs[0], 'off it: the same boat, followed to its new slot (no new one)')
hold(b, 20)
ok(len(vehicles(S['BOATCOL'])) == 1, '... and still just the one')
beside(bs[0], 1); hold(b, 2); t87.hold(b, 2, 'RET'); hold(b, 6)
ok(m[S['mode']] == 1 and m[S['mstep']] == MCSAILGO and vehicles(S['BOATCOL']) == [], 'back on: out to sea again')
m[S['mode']] = 0; m[S['pcol']] = 0; m[S['story']] = 2; m[S['mstep']] = 0
for i in range(1, 24): m[S['OTYPE'] + i] = 0
hold(b, 10)

# ---- Xavi's police car: in, out (a new slot), still the job ----
m[S['story']] = 1; m[S['mstep']] = MCPOL; m[S['cchain']] = 3; m[S['mslot']] = 0xFF; m[S['ccar']] = 0xFF
put(34, 124); m[S['mode']] = 0; hold(b, 10)
cs = m[S['mslot']]
ok(cs < 24 and m[S['OCOL'] + cs] == S['COPCOL'], 'the police car at the lock-up')
m[S['OLOCK'] + cs] = 0
beside(cs); hold(b, 2); t87.hold(b, 2, 'RET'); hold(b, 4)
ok(m[S['mode']] == 1 and m[S['mstep']] == MCPOLGO, 'in it: to Paraiso')
for k in range(8): t87.hold(b, 2, '/')
t87.hold(b, 4); m[S['ps']] = 0; hold(b, 2)
for k in range(4): m[S['OTYPE'] + cs] = 0     # (its old slot taken by something else, as it can be)
t87.hold(b, 2, 'RET'); hold(b, 6)
cops = vehicles(S['COPCOL'])
print('    out of it:', m[S['mode']], 'mstep', m[S['mstep']] - MCL0, 'ccar', m[S['ccar']], 'police cars', cops, repr(ptext(b, 1)))
ok(m[S['mode']] == 0 and m[S['mstep']] == MCPOLGO and len(cops) == 1 and m[S['ccar']] == cops[0], 'out of it: still the job, the car followed to its new slot (33.18)')
beside(cops[0]); hold(b, 2); t87.hold(b, 2, 'RET'); hold(b, 4)
ok(m[S['mode']] == 1 and m[S['mstep']] == MCPOLGO and m[S['lastcar']] == m[S['ccar']], 'back in: still the job')
# (33.20) SHIFT-CTRL-f9: straight to the end - the boat waiting, and sailing off finishes it
m[S['mode']] = 0; m[S['pcol']] = 0; m[S['story']] = 2; m[S['mstep']] = 0; m[S['cchain']] = 0; m[S['mchain']] = 0
for i in range(1, 24): m[S['OTYPE'] + i] = 0
put(60, 140); hold(b, 10)
t87.KEY['CTRL'] = 2
t87.hold(b, 4, 'SHIFT', 'CTRL', 'F9'); hold(b, 20)
bs = vehicles(S['BOATCOL'])
print('    skipped to the end:', 'story', m[S['story']], 'mstep', m[S['mstep']] - MCL0, 'at', (m[S['ptx']], m[S['pty']] + NY), 'boats', bs, repr(ptext(b, 1)))
ok(m[S['story']] == 1 and m[S['mstep']] == MCSAIL and m[S['mchain']] == 4 and m[S['cchain']] == 7 and len(bs) == 1, 'SHIFT-CTRL-f9: on the beach, the boat waiting')
ok(check_map(b) == 0, 'the screen drawn there')
beside(bs[0], 1); hold(b, 2); t87.hold(b, 2, 'RET'); hold(b, 6)
ok(m[S['mstep']] == MCSAILGO, 'aboard')
m[S['pyh']] = 3 - NY + S['MARGIN']; hold(b, 4)
print('    at the top of the map: pyh', m[S['pyh']], 'cchain', m[S['cchain']])
ok(m[S['cchain']] == 7, '(33.22) at the top of the map it sails on - not the end yet')
m[S['pyh']] = 1 - NY + S['MARGIN']; m[S['pyl']] = 0x80    # (row 1: where the sea stops it - carried on from there)
b.run(until_vsync=b.vsync + 160, max_cycles=170 * 300000)    # (THE END stops the game: no frame end to wait for)
print('    out to sea: cchain', m[S['cchain']])
ok(m[S['cchain']] == 8, 'north off the map: THE END')
# (33.21) a phone NARCOTICS job's pick-up: GOT THE GEAR, not page <job> of memory
b.keys = {t87.KEY['F0']}; b.run(until_vsync=b.vsync + 6, max_cycles=10 * 300000)   # (f0: on from THE END)
b.keys = set(); hold(b, 10)
m[S['story']] = 2; m[S['mstep']] = 0; m[S['mode']] = 1; m[S['pcol']] = 1; m[S['wanted']] = 0
PX = [67,90,46,65,14,25,44,79,16,50,25,58,54,102,46,51,69]; PY = [156,116,128,130,176,93,116,130,137,178,149,137,90,111,149,116,109]
JP = {1: 2, 5: 8, 12: 13, 17: 5, 18: 12, 20: 9}
bad = []
for j, p in JP.items():
    x, y = PX[p], PY[p]
    put(x, y - 3, 1); hold(b, 10)
    m[S['job']] = j; m[S['jstate']] = 1; m[S['jx']] = x; m[S['jy']] = y; m[S['jtime']] = 60; m[S['msgt']] = 0
    put(x, y, 1); hold(b, 3)
    w = bytes(m[0x0F40 + 20:0x0F40 + 40])
    if m[S['jstate']] != 2 or not w.startswith(b'GOT THE GEAR'): bad.append((j, w))
print('    narcotics pick-ups:', bad or 'all GOT THE GEAR')
ok(bad == [], 'every narcotics pick-up: GOT THE GEAR: GO! (33.21)')
print('FAILS:', fails)
