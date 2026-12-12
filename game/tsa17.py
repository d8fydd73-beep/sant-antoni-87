"""Sant Antoni: once the phones are on, Mariano and the finca gang come and go
(out of sight); when they're about, walking up to them gives a job - fetch
something from well away, or (the gang) a boat run out to sea - brought
back to them for pay and trust.  Old wrecks lie about the fincas' land."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
hold(b, 20)
m = b.m; m[b.S['okstate']] = 2                  # (the okupas done: Pepita won't call in the middle - tsa21)
for k in range(6): m[S['inv'] + k] = 0
m[S['mchain']] = 4                  # (his own missions done: errands from him)
def put(x, y, xl=0x80, yl=0x80):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y + S['MARGIN']; m[S['pxl']] = xl; m[S['pyl']] = yl
    m[S['ps']] = 0
def of(i): return (m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN'])
def standing(p): return [i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_WALKER'] and of(i) == p and m[SB['OPLAN'] + i] == 0xFE]
def money(): return m[S['money']] + 256 * m[S['money'] + 1]
BX, BY = S['BARX'], S['BARY']; MX, MY = S['MEETX'], S['MEETY']
m[S['mode']] = 0
# (33.11) he no longer comes and goes: always at his bar
m[S['marin']] = 0; put(BX, BY - 20); hold(b, 30); put(BX, BY - 6); hold(b, 20)
ok(len(standing((BX, BY))) == 1, 'Mariano always there, whatever the old coin says')
m[S['marin']] = 1; put(BX, BY - 20); hold(b, 30); put(BX, BY - 6); hold(b, 20)
ok(len(standing((BX, BY))) == 1, 'Mariano about: there he is')
# walk up: a job
put(BX, BY - 1); hold(b, 6)
print('    Mariano:', repr(ptext(b, 1)), 'story', v(b, 'story'), 'mstep', m[S['mstep']], 'item', m[S['eitem']], 'at', (m[S['epx']], v(b, 'epy')), 'pay', m[S['epay']] + 256 * m[S['epay'] + 1])
ok(v(b, 'story') == 1 and m[S['mstep']] == S['MERRGET'] and m[S['eitem']] in (2, 5), 'Mariano gives you a job: fetch it')
d = abs(m[S['epx']] - BX) + abs(v(b, 'epy') - BY)
ok(d >= 40, 'from well away (%d squares)' % d)
EX, EY = m[S['epx']], v(b, 'epy')
put(EX, EY - 5); hold(b, 10)
ok([i for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_ITEM'] and of(i) == (EX, EY)], 'it\'s lying there')
put(EX, EY); hold(b, 10)
ok(m[S['mstep']] == S['MERRBACK'], 'picked up: back to Mariano')
mo = money(); tr = m[S['trust']]
put(BX, BY - 20); hold(b, 20); put(BX, BY - 1); hold(b, 8)
print('    back:', repr(ptext(b, 1)), money() - mo, 'trust', tr, '->', m[S['trust']])
ok(v(b, 'story') == 2 and money() - mo == m[S['epay']] + 256 * m[S['epay'] + 1] and m[S['trust']] == min(100, tr + 5), 'Mariano pays, trusts you 5 more')
hold(b, 20)
ok(v(b, 'story') == 2, 'standing there: no new job straight away')
# the gang: a boat run (set up as newerr would)
m[S['gangin']] = 1; put(MX, MY - 13); hold(b, 30); put(MX, MY - 6); hold(b, 20)
ok(len(standing((MX + 1, MY))) == 1, 'the gang about at their finca')
wr = [of(i) for i in range(1, 24) if m[S['OTYPE'] + i] == S['OB_WRECK']]
print('    wrecks about:', wr)
ok((37, 16) in wr, 'an old wreck on the finca\'s land')
for tries in range(40):
    put(MX + 1, MY - 6); hold(b, 4); put(MX, MY); hold(b, 4)
    if v(b, 'story') == 1 and m[S['esea']]: break
    if v(b, 'story') == 1:                       # (a land job: call it off, try again)
        m[S['story']] = 2; m[S['mstep']] = 0
print('    gang job after', tries + 1, 'tries: sea', m[S['esea']], 'at', (m[S['epx']], v(b, 'epy')), repr(ptext(b, 1)))
ok(m[S['esea']] == 1 and m[S['eitem']] == 1, 'the gang: a boat run (contraband at sea)')
EX, EY = m[S['epx']], v(b, 'epy')
m[S['mode']] = 1; m[S['pcol']] = S['BOATCOL']; put(EX, EY); hold(b, 8)
ok(m[S['mstep']] == S['MERRBACK'] and 1 in list(m[S['inv']:S['inv'] + 6]), 'stopped by it in a boat: aboard')
m[S['mode']] = 0; mo = money()
put(MX + 1, MY - 6); hold(b, 20); put(MX, MY); hold(b, 8)
ok(v(b, 'story') == 2 and money() > mo, 'to the finca with it: paid')
# not about any more: out of sight they go
m[S['gangin']] = 0; put(MX, MY + 30); hold(b, 30)
ok(not standing((MX + 1, MY)), 'the gang gone when not about')
print('FAILS:', fails)
