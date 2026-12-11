"""Vice87 0.11: cars delivered in perfect condition, lock-ups, the crusher,
and the crew jobs (smash and grab, jail break, the deal, casino, payroll)."""
import sys
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
def nocops():
    for i in range(1, 24):
        if b.m[b.S['OTYPE'] + i] in (5, 6): b.m[b.S['OTYPE'] + i] = 0
b, r = t87.start()
SB = b.SB; S = b.S; m = b.m
hold(b, 60)
PL = dict(D.PLACES)
def clear_movers():
    for i in range(1, 24):
        if m[S['OTYPE'] + i] >= 4: m[S['OTYPE'] + i] = 0
def calm():
    m[S['wanted']] = 0; nocops()
def take(phone, n, rank=5):
    m[S['rank']] = rank; m[S['jstate']] = 0
    m[S['phonejob'] + phone] = n
    p = D.PHONES[phone]
    put(b, p[0] + 1, p[1]); hold(b, 3); put(b, *p); hold(b, 5)
    return v(b, 'job')

# --- perfect condition: a damaged car isn't taken
job = take(0, 0)                      # CAR THEFT: CHURCH -> OFFICES
ok(v(b, 'jstate') == 1 and job == 0, 'car theft taken')
jc = v(b, 'jcar')
put(b, *PL['CHURCH']); m[S['pxl']] = m[S['OXL'] + jc]; m[S['pxh']] = m[S['OXH'] + jc]
m[S['pyl']] = m[S['OYL'] + jc]; m[S['pyh']] = m[S['OYH'] + jc]
t87.hold(b, 2, 'RET'); hold(b, 3)
ok(v(b, 'mode') == 1 and v(b, 'pjob') == 1, 'in the job car')
calm()
m[S['pdmg']] = 5
put(b, *PL['OFFICES'], car=True); m[S['pjob']] = 1; m[S['mode']] = 1; hold(b, 6)
show(b, 'damaged')
ok(v(b, 'jstate') == 3 and 'FIX IT' in panel(b, 1), 'damaged at the drop: fix it first')
gar = (v(b, 'jx'), v(b, 'jy'))
ok(gar in D.GARAGES, 'the arrow goes to a garage %s' % (gar,))
calm()
put(b, *gar, car=True); m[S['pjob']] = 1; m[S['mode']] = 1; m[S['pdmg']] = 5; hold(b, 8)
ok(v(b, 'jstate') == 2 and v(b, 'pdmg') == 0, 'garage: fixed, now deliver it')
calm()
m0 = w16(b, 'money')
put(b, *PL['OFFICES'], car=True); m[S['pjob']] = 1; m[S['mode']] = 1; hold(b, 8)
ok(v(b, 'jstate') == 0 and w16(b, 'money') > m0, 'perfect now: paid')

# --- a lock-up loses the police when they can't see you
lk = D.LOCKUPS[0]
calm(); m[S['wanted']] = 2
put(b, lk[0] - 1, lk[1], car=True); hold(b, 2); nocops()
put(b, *lk, car=True); hold(b, 3)
ok(v(b, 'wanted') == 0 and 'LYING LOW' in panel(b, 1), 'lock-up: stars gone (no respray)')
# not with the police watching
m[S['wanted']] = 2
put(b, lk[0] - 1, lk[1], car=True); hold(b, 2)
nocops()
slot = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0][0]
for k, val in (('OTYPE', 5), ('OXH', lk[0] + 1 + 3), ('OXL', 0x80), ('OYH', lk[1] + S['MARGIN']), ('OYL', 0x80), ('OH', 8), ('ODMG', 0), ('ODRAWN', 0)):
    m[S[k] + slot] = val
m[SB['OLINK'] + slot] = 0xFF
m[SB['bumpt']] = 100; hold(b, 2)          # (a frame for the police to be seen)
put(b, *lk, car=True); hold(b, 3)
ok(v(b, 'wanted') == 2 and 'SEE YOU' in panel(b, 1), 'but not if the police can see you')
calm()

# --- the crusher
cu = D.CRUSHERS[0]
put(b, cu[0] - 1, cu[1], car=True); hold(b, 2)
m0 = w16(b, 'money')
put(b, *cu, car=True); m[S['pdmg']] = 10; m[S['pjob']] = 0; hold(b, 6)
show(b, 'crushed')
ok(v(b, 'mode') == 0 and w16(b, 'money') == m0 + 80 and 'CRUSHED' in panel(b, 1), 'crusher: scrap money (100 - 2 x damage), on foot')

# --- the crew jobs
def run_crew(phone, n, kind_name):
    calm(); clear_movers()
    job = take(phone, n)
    ok(v(b, 'jstate') == 1 and m[SB['jobkind'] - 0x8000 + job] if False else v(b, 'jstate') == 1, '%s taken' % kind_name)
    rom = b.roms[t87.BANKB]
    kind = rom[SB['jobkind'] - 0x8000 + job]
    pick = D.PLACES[rom[SB['jobpick'] - 0x8000 + job]][1]
    mid = D.PLACES[rom[SB['jobmid'] - 0x8000 + job]][1]
    drop = D.PLACES[rom[SB['jobdrop'] - 0x8000 + job]][1]
    crew = rom[SB['kcrew'] - 0x8000 + kind]
    hold(b, 60); show(b, kind_name)
    if crew > 1:
        put(b, *pick, car=True, col=S['BIKECOL'])
        for i in range(80):
            hold(b, 1)
            if 'TOO MANY' in panel(b, 1): break
        ok(v(b, 'jstate') == 1 and 'TOO MANY' in panel(b, 1), '%s on a motorbike: TOO MANY FOR A BIKE' % kind_name)
    put(b, *pick, car=True); hold(b, 3)
    boarded = 0
    for i in range(300):
        hold(b, 1)
        if v(b, 'jstate') != 5: break
    st = v(b, 'jstate')
    if kind == 2:   # jail break: straight on the run
        ok(st == 3 and v(b, 'wanted') >= 3, '%s: one man aboard, three stars, lose the police' % kind_name)
    else:
        ok(st == 4 and (v(b, 'jx'), v(b, 'jy')) == mid, '%s: %d crew aboard, to the job' % (kind_name, crew))
        put(b, *mid, car=True)
        for i in range(200):
            hold(b, 1)
            if v(b, 'jstate') == 7: break
        ok(v(b, 'jstate') == 7, '%s: crew inside, waiting' % kind_name)
        for i in range(400):
            calm() if False else None
            hold(b, 1)
            if v(b, 'jstate') != 7: break
        alarm = v(b, 'wanted')
        for i in range(200):
            nocops(); hold(b, 1)
            if v(b, 'jstate') != 8: break
        st = v(b, 'jstate')
        print('    %s: stars after %d, state %d' % (kind_name, alarm, st))
        if alarm: ok(st == 3, '%s: alarm (%d stars): lose the police' % (kind_name, alarm))
        else: ok(st == 2, '%s: no alarm: straight to the hideout' % kind_name)
    if v(b, 'jstate') == 3:
        nocops()
        g = (v(b, 'jx'), v(b, 'jy'))
        put(b, *g, car=True); hold(b, 8)
        ok(v(b, 'jstate') == 2 and v(b, 'wanted') == 0, '%s: resprayed, to the hideout' % kind_name)
    calm()
    m0 = w16(b, 'money')
    put(b, *drop, car=True); hold(b, 8)
    pay = rom[SB['jobrewl'] - 0x8000 + job] + 256 * rom[SB['jobrewh'] - 0x8000 + job]
    ok(v(b, 'jstate') == 0 and w16(b, 'money') == m0 + pay, '%s: paid %d' % (kind_name, pay))
run_crew(2, 4, 'SMASH+GRAB')
run_crew(0, 4, 'JAILBREAK')
run_crew(3, 4, 'THE DEAL')
run_crew(3, 4, 'THE DEAL (again)')
run_crew(1, 4, 'CASINO JOB')
run_crew(4, 4, 'PAYROLL')
ok(check_map(b) == 0, 'map right')
print('FAILS:', fails)
