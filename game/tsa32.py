"""Sant Antoni (33.12, 33.13): run over on foot with the police watching is no star; a police car whose officer is out can be stolen - five stars.
 on foot, walking into a car is no road rage - a moving
one knocks you down (a heart); in a car, ramming one is road rage, and a
garage calms him down; no stars on an ambulance call; a life a promotion;
and GAME OVER has its own screen, then a new game off the ferry."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
exec('def ptext' + open('tsa4.py').read().split('def ptext')[1].split('b, r = t87.start()')[0])
b, r = t87.start(); S = b.S; m = b.m; SB = b.SB; SC = b.SC
NY = t87.NY
R = dict(SB); R.update(S)
class _M:
    pass
hold(b, 20)
def put(x, y):
    m[S['pxh']] = x + S['XMARGIN']; m[S['pyh']] = y - NY + S['MARGIN']; m[S['pxl']] = m[S['pyl']] = 0x80; m[S['ps']] = 0
def raw(n, *k):
    b.keys = set(t87.KEY[q] for q in k); b.run(until_vsync=b.vsync + n, max_cycles=(n + 4) * 900000)
def msg(): return ptext(b, 1)
put(46, 147); m[S['mode']] = 0; m[S['wanted']] = 0; hold(b, 10)
T = 20
def car(t, spd):
    m[S['OTYPE'] + T] = t; m[S['OCOL'] + T] = 1; m[S['OSPD'] + T] = spd; m[S['ODRAWN'] + T] = 0
    m[S['OXH'] + T] = m[S['pxh']]; m[S['OYH'] + T] = m[S['pyh']] + 1; m[S['OXL'] + T] = m[S['OYL'] + T] = 0x80
def bump(lh=60):
    m[R['bumpobj']] = T; m[R['lasthit']] = lh; m[S['msgt']] = 0; hold(b, 8)

# on foot: a moving car - knocked down, a heart; no road rage
m[R['health']] = 4; m[R['angry']] = 255; m[R['ramt']] = 0
car(S['OB_TRAF'], 40); bump()
print('    on foot, moving car:', repr(msg()), 'health', m[R['health']], 'angry', m[R['angry']])
ok(m[R['health']] == 3 and m[R['angry']] == 255 and 'KNOCKED' in msg(), 'on foot, a moving car: knocked down, a heart; no road rage')
# (33.13) run over on foot with the police watching: still no star - you're the victim
m[R['health']] = 4; m[R['ramt']] = 0; m[S['wanted']] = 0
m[S['OTYPE'] + 22] = S['OB_COP']; m[S['OCOL'] + 22] = S['COPCOL']; m[S['OSPD'] + 22] = 0; m[S['ODRAWN'] + 22] = 0
m[S['OXH'] + 22] = m[S['pxh']] + 3; m[S['OYH'] + 22] = m[S['pyh']]; m[S['OXL'] + 22] = m[S['OYL'] + 22] = 0x80; m[R['OLINK'] + 22] = 255
hold(b, 2); car(S['OB_TRAF'], 40); bump()
print('    run over, police watching: copseen', m[R['copseen']], 'wanted', m[S['wanted']], 'health', m[R['health']])
ok(m[R['copseen']] and m[S['wanted']] == 0 and m[R['health']] == 3, 'run over with the police watching: a heart, no star')
m[S['OTYPE'] + 22] = 0; m[S['wanted']] = 0; hold(b, 4)
# (33.13) a police car: not while its officer's in it; once he's out, yours - five stars
def copcar(off):
    m[S['OTYPE'] + 22] = S['OB_COP']; m[S['OCOL'] + 22] = S['COPCOL']; m[S['OSPD'] + 22] = 0; m[S['ODRAWN'] + 22] = 0
    m[S['OXH'] + 22] = m[S['pxh']]; m[S['OYH'] + 22] = m[S['pyh']]; m[S['OXL'] + 22] = m[S['pxl']]; m[S['OYL'] + 22] = (m[S['pyl']] + 0x60) & 255
    m[R['OLINK'] + 22] = off
m[S['mode']] = 0; copcar(255); t87.hold(b, 2, 'RET'); hold(b, 4)
ok(m[S['mode']] == 0, 'a police car with its officer in it: you can\'t get in')
m[S['OTYPE'] + 23] = S['OB_OFFICER']; m[S['OXH'] + 23] = m[S['pxh']] + 4; m[S['OYH'] + 23] = m[S['pyh']]; m[R['OLINK'] + 23] = 22
copcar(23); m[S['wanted']] = 0; t87.hold(b, 2, 'RET'); hold(b, 4)
print('    the officer out: mode', m[S['mode']], 'pcol', m[S['pcol']], 'wanted', m[S['wanted']])
ok(m[S['mode']] == 1 and m[S['pcol']] == S['COPCOL'] and m[S['wanted']] == 5, 'his officer out: in you get - five stars')
hold(b, 6); t87.hold(b, 2, 'RET'); hold(b, 4)
m[S['mode']] = 0; m[S['pcol']] = 0; m[S['wanted']] = 0
for i in (22, 23): m[S['OTYPE'] + i] = 0
for i in range(1, 24):
    if m[S['OTYPE'] + i] in (1, S['OB_COP'], S['OB_OFFICER']): m[S['OTYPE'] + i] = 0
hold(b, 10)
# on foot: a parked (still) one - nothing
m[R['health']] = 4; m[R['ramt']] = 0; hold(b, 4)
car(S['OB_TRAF'], 0); bump()
ok(m[R['health']] == 4 and m[R['angry']] == 255, 'on foot, walking into a still car: nothing')
# in a car, rammed hard: road rage
m[S['mode']] = 1; m[S['pcol']] = 0; m[R['ramt']] = 0
car(S['OB_TRAF'], 20); bump(60)
print('    in a car:', repr(msg()), 'angryt', m[R['angryt']])
ok(m[R['angryt']] >= 140 and 'RAGE' in msg(), 'in a car, rammed: road rage')
# a garage (or a lock-up): he calms down
import json; _gar = json.load(open('../tiles_design.json'))['garages'][0]
put(_gar[0], _gar[1]); m[S['mode']] = 1; m[S['pcol']] = 0; m[S['wanted']] = 0; hold(b, 4)
car(S['OB_TRAF'], 20); m[S['OXH'] + T] = m[S['pxh']] + 3; m[R['angry']] = T; m[R['angryt']] = 150
hold(b, 30)
print('    in a garage', _gar, ': garlock', m[R['garlock']], 'angry', m[R['angry']], 'angryt', m[R['angryt']])
ok(m[R['angryt']] == 0 or m[R['angry']] == 255, 'in a garage: the road rage is over (he pulls over)')
m[R['garlock']] = 0; m[R['angry']] = 255
for i in range(1, 24):
    if m[S['OTYPE'] + i] in (S['OB_TRAF'], S['OB_COP']): m[S['OTYPE'] + i] = 0
hold(b, 4)
# an ambulance call (a real one: in the ambulance, no job, no police - wait for it)
m[S['mode']] = 1; m[S['pcol']] = S['AMBCOL']; m[S['wanted']] = 0; m[S['jstate']] = 0
for i in range(400):
    hold(b, 1)
    if m[S['jstate']]: break
print('    a call:', m[S['job']], m[S['jstate']], repr(msg()))
ok(m[S['jstate']] != 0 and m[S['job']] == 36, 'the ambulance: a call comes in')
m[R['bumpt']] = 0; car(S['OB_COP'], 0); bump()
print('    on a call, rammed a police car: wanted', m[S['wanted']], 'jstate', m[S['jstate']])
ok(m[S['wanted']] == 0 and m[S['jstate']] != 0, 'on an ambulance call: no stars')
m[S['jstate']] = 0; m[S['job']] = 0; m[R['bumpt']] = 0; m[S['pcol']] = 0
car(S['OB_COP'], 0); bump()
ok(m[S['wanted']] >= 1, 'with no call (an ordinary car here): a star')
m[S['OTYPE'] + T] = 0; m[S['wanted']] = 0; m[S['mode']] = 0; hold(b, 10)
# a promotion: a life more
lv = m[R['lives']]
m[R['rank']] = m[R['rank']] + 1; hold(b, 30)                # (as bank B's checkrank does; bank C looks once a second)
print('    rank', m[R['rank']], 'lives', lv, '->', m[R['lives']])
ok(m[R['lives']] == lv + 1, 'promoted: a life more')
# the last life: GAME OVER, its own screen; f0, and a new game off the ferry
m[R['lives']] = 1; m[R['health']] = 1; m[R['ramt']] = 0; m[S['mode']] = 0
car(S['OB_TRAF'], 40)
m[R['bumpobj']] = T; m[R['lasthit']] = 60; m[S['msgt']] = 0
raw(40)
t87.tv_picture(b, 'out/sa3312-gameover.png')
ok(m[R['lives']] == 0, 'the last life gone: waiting on the GAME OVER screen')
raw(6, 'F0'); raw(10); hold(b, 20)
print('    after:', repr(msg()), 'lives', m[R['lives']], 'at', (m[S['pxh']] - S['XMARGIN'], m[S['pyh']] - S['MARGIN'] + NY), 'money', m[S['money']])
ok(m[R['lives']] == 3 and (m[S['pxh']] - S['XMARGIN'], m[S['pyh']] - S['MARGIN'] + NY) == (67, 159), 'f0: a new game, three lives, off the ferry')
print('FAILS:', fails)
