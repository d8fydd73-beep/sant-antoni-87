"""Sant Antoni (33.9): the tow truck and the lorry are back in town - the
truck parked by the scrapyard, the lorry by the warehouses.  In each, the
radio gives a job; T hooks the broken-down car (or hitches the trailer), and
taking it where it's going pays."""
exec(open('tsa19.py').read().split("# 1: fresh fish")[0])
t87.KEY['T'] = 36
OB_TRAILER = 14
def objs(t): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == t]
def pos(i): return (m[S['OXH'] + i] * 256 + m[S['OXL'] + i], m[S['OYH'] + i] * 256 + m[S['OYL'] + i])
m[S['story']] = 2; m[SC['mstep']] = 0
PL = dict(GD.PLACES)

def run(col, name, near, job0, jobs, back, want, want2):
    put(near[0], near[1] - 11); hold(b, 80); put(near[0], near[1] - 4); hold(b, 10)
    veh = [i for i in objs(1) if m[S['OCOL'] + i] == col]
    print('   ', name, [of(i) for i in veh])
    ok(len(veh) == 1 and abs(of(veh[0])[0] - near[0]) + abs(of(veh[0])[1] - near[1]) <= 4, 'the %s parked by the %s' % (name, near))
    c = veh[0]
    for i in range(1, 24):
        if m[S['OTYPE'] + i] in (7, 8): m[S['OTYPE'] + i] = 0      # (no passing traffic to jump into)
    m[S['pxh']] = m[S['OXH'] + c]; m[S['pxl']] = (m[S['OXL'] + c] - 0x60) & 255; m[S['pyh']] = m[S['OYH'] + c]; m[S['pyl']] = m[S['OYL'] + c]
    hold(b, 10); t87.hold(b, 2, 'RET'); hold(b, 6)
    ok(v(b, 'mode') == 1 and v(b, 'pcol') == col, 'in the %s: %r' % (name, ptext(b, 1)))
    ok(t87.check_sprites(b) == 0, 'drawn')
    m[S['wanted']] = 0
    for i in range(200):
        hold(b, 1)
        if v(b, 'jstate'): break
    k = v(b, 'job') - SB[job0]; hold(b, 6)
    ok(v(b, 'jstate') == 1 and 0 <= k < 5 and want in ptext(b, 1), 'the radio: a job, %r' % ptext(b, 1))
    jc = v(b, 'jcar'); pick, drop = jobs[k]
    ok(jc < 24 and abs(of(jc)[0] - PL[pick][0]) + abs(of(jc)[1] - PL[pick][1]) <= 1, 'it waits at %s %s (%s)' % (pick, PL[pick], of(jc)))
    # the truck/cab just in front of it, facing up
    m[S['ph']] = 12; m[S['mh']] = 12; m[S['ps']] = 0
    m[S['pxh']] = m[S['OXH'] + jc]; m[S['pxl']] = m[S['OXL'] + jc]
    y = pos(jc)[1] - back; m[S['pyh']] = y >> 8; m[S['pyl']] = y & 255
    hold(b, 10); t87.hold(b, 4, 'T'); hold(b, 12)
    ok(v(b, 'towobj') == v(b, 'jcar') and v(b, 'jstate') == 2 and want2 in ptext(b, 1), 'hooked: %r' % ptext(b, 1))
    t87.hold(b, 20, ':'); hold(b, 2)
    ok(t87.check_sprites(b) == 0, 'drawn on the move, %s behind' % name)
    cash = money()
    put(*PL[drop]); hold(b, 40)
    got = money() - cash
    ok(v(b, 'jstate') == 0 and got > 0 and v(b, 'towobj') == 255, 'at %s %s: paid %d, %r' % (drop, PL[drop], got, ptext(b, 1)))
    t87.hold(b, 2, 'RET'); hold(b, 10)
    ok(v(b, 'mode') == 0, 'out')
    hold(b, 60)

run(S['TOWCOL'], 'tow truck', PL['SCRAPYRD'], 'TOWJOB0', GD.TOWJOBS, 240, 'TOW', 'TOW IT TO')
m[S['wanted']] = 0; hold(b, 40)
run(S['LORRYCOL'], 'lorry', (PL['WAREHSE'][0] + 7, PL['WAREHSE'][1] - 5), 'HAULJOB0', GD.HAULJOBS, 272, 'TRAILER', 'HAUL IT TO')
t87.tv_picture(b, 'out/sa-lorry.png')
# (33.10) a hot car to the pier: driven down the pier road and stopped on the spot
def ppos(): return (m[S['pxh']] - S['XMARGIN'], m[S['pyh']] - S['MARGIN'])
m[S['story']] = 2; m[SC['mstep']] = 0
m[S['job']] = 6; m[S['jstate']] = 1; m[S['pjob']] = 1; m[S['mode']] = 1; m[S['pcol']] = 0; m[S['wanted']] = 0
m[b.SB['jspray']] = 1; m[b.SB['jstole']] = 1
hold(b, 6); jx, jy = m[S['jx']], m[S['jy']] - t87.NY
print('target', (jx, jy), repr(ptext(b, 1)))
put(50, 88); m[S['ph']] = 4; m[S['mh']] = 4; hold(b, 4)
for k in range(400):
    x, y = ppos(); s = m[S['ps']]; s = s - 256 if s > 127 else s
    if m[S['jstate']] == 0: break
    m[S['wanted']] = 0
    if y < jy - 3: hold(b, 1, ':')
    elif y < jy: hold(b, 1, ':' if s < 20 else '/')
    elif y == jy and s > 0: hold(b, 1, '/')
    elif y > jy: hold(b, 1, '/')
    else: hold(b, 1)
ok(m[S['jstate']] == 0 and abs(ppos()[0] - jx) <= 1, 'delivered on the pier road');print('at', ppos(), 'state', m[S['jstate']], repr(ptext(b, 1)), 'frames', k)
print('FAILS:', fails)
