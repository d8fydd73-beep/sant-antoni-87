"""Sant Antoni (33.8): the SHIFT+f9 test skip on Neus's jobs - her usual boat run
skipped at any stage pays and raises trust; her family's four missions
skipped pay and move on."""
exec(open('tsa19.py').read().split("# 1: fresh fish")[0])
for stage in ('MBOAT', 'MSEA', 'MNEUS'):
    m[S['trust'] + 1] = 50; to_neus()
    ok(mt() == SC['MBOAT'], 'the usual boat run')
    if stage != 'MBOAT': m[SC['mstep']] = SC[stage]
    if stage == 'MNEUS': m[S['inv']] = 1          # (the packages aboard)
    mo = money(); t0 = m[S['trust'] + 1]
    hold(b, 3, 'SHIFT', 'F9'); hold(b, 6)
    print('   ', stage, repr(ptext(b, 1)), 'paid', money() - mo, 'trust', t0, '->', m[S['trust'] + 1], inv(), 'story', v(b, 'story'))
    ok(mt() == 0 and v(b, 'story') == 2 and money() > mo and m[S['trust'] + 1] > t0 and 1 not in inv(), 'skipped at ' + stage + ': paid and trusted')
    hold(b, 60)
for tr in (60, 72, 82, 92):
    m[S['trust'] + 1] = tr; to_neus()
    mo = money(); hc = m[SC['hchain']]
    hold(b, 3, 'SHIFT', 'F9'); hold(b, 6)
    ok(mt() == 0 and m[SC['hchain']] == hc + 1 and money() > mo, 'her family mission %d skipped: paid, the next one' % (hc + 1))
    hold(b, 60)
print('FAILS:', fails)
