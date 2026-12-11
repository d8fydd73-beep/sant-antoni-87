"""Sant Antoni: the police patrol the harbour; flat out past them is bad
driving (a star); a resprayed hot car spotted again has to be resprayed
again; a car to take by the start."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB
hold(b, 20)
# a car (not the taxi) near the start
sx, sy = v(b, 'pxh'), v(b, 'pyh')
near = [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_CAR'] and m[S['OCOL'] + i] < 4
        and abs(m[S['OXH'] + i] - sx) + abs(m[S['OYH'] + i] - sy) <= 14]
ok(len(near) >= 1, 'an ordinary car near the start (%d)' % len(near))
# patrols about the harbour: find one, stand where it can see you
COP = S['COPCOL']; OB_TRAF = S['OB_TRAF']
m[S['mode']] = 1; m[S['pcol']] = 0; m[S['wanted']] = 0
spots = [(40, 70), (56, 70), (70, 70), (63, 77), (84, 70)]
found = None; patrols = 0
for k in range(500):
    if k % 100 == 0 and found is None:
        tx, ty = spots[k // 100]; m[S['pxh']] = tx + S['XMARGIN']; m[S['pyh']] = ty + S['MARGIN']; m[S['ps']] = 0
    hold(b, 1)
    pl = [i for i in range(1, 24) if m[S['OTYPE'] + i] == OB_TRAF and m[S['OCOL'] + i] == COP]
    patrols = max(patrols, len(pl))
    if pl: found = pl[0]; break
seen = 0
if found is not None:
    for k in range(10):
        m[S['pxh']] = m[S['OXH'] + found]; m[S['pyh']] = m[S['OYH'] + found] - 3; m[S['ps']] = 0
        hold(b, 1); seen += m[SB['copseen']]
print('    patrol', found, 'frames seen', seen)
ok(found is not None and seen > 0, 'police patrolling the harbour, and they see you')
# flat out in sight of a patrol car: a star (one parked by you, so the test's steady)
m[S['wanted']] = 0; m[S['mode']] = 1; m[S['pcol']] = 0
px, py = 30 + S['XMARGIN'], 77 + S['MARGIN']
for i in range(1, 24):
    if m[S['OTYPE'] + i] in (OB_TRAF, S['OB_COP']): m[S['OTYPE'] + i] = 0
sl = 20
m[S['OTYPE'] + sl] = OB_TRAF; m[S['OCOL'] + sl] = COP; m[S['OXH'] + sl] = px + 5; m[S['OYH'] + sl] = py + 1
m[S['OXL'] + sl] = m[S['OYL'] + sl] = 0x80; m[S['OH'] + sl] = 8; m[S['ODRAWN'] + sl] = 0
got = False
for k in range(60):
    m[S['pxh']], m[S['pyh']], m[S['pxl']] = px, py, 0x80; m[S['ps']] = 110; m[S['ph']] = 0
    m[S['OXH'] + sl] = px + 5; m[S['OYH'] + sl] = py + 1; m[S['OTYPE'] + sl] = OB_TRAF
    hold(b, 1)
    if m[S['wanted']]: got = True; break
ok(got, 'flat out in sight of the police: a star')
m[S['OTYPE'] + sl] = 0; m[S['ps']] = 0
# a resprayed hot car, spotted again: back to the garage
jt = SB['jobtype']; rb = b.roms[t87.BANKB]
hot = [j for j in range(40) if rb[jt - 0x8000 + j] == S.get('JOB_HOT', SB.get('JOB_HOT'))]
j = hot[0]
m[S['job']] = j; m[S['jstate']] = 2; m[S['jspray']] = 1; m[S['pjob']] = 1; m[S['wanted']] = 1; m[S['mode']] = 1
hold(b, 3)
ok(m[S['jspray']] == 0 and m[S['jstate']] == 3, 'spotted after the respray: back to a garage (jstate %d)' % m[S['jstate']])
print('FAILS:', fails)
