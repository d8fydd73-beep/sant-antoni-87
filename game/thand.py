"""Vice87 0.11.1: the handbrake (SPACE): a skid, with the noise; the engine
silent when stopped."""
import sys
exec(open('tsound.py').read().split("hold(b, 30)\nc = now()")[0])
t87.KEY['SPACE'] = 99
put(b, 10, 42, car=True); m[S['ph']] = 0; hold(b, 3)
print('    speed', v(b, 'ps'), 'engine', now().att[0])
ok(now().att[0] == 15, 'stopped in a car: no engine')
t87.hold(b, 60, ':')
ok(now().att[0] == 14, 'moving: the engine, as quiet as it goes')
s0 = v(b, 'ps')
# handbrake and turn: the nose swings round faster than the car changes direction
t87.hold(b, 8, ':', 'SPACE', 'X')
h, mh = v(b, 'ph'), m[S['mh']]
print('    speed %d -> %d, nose %d, going %d' % (s0, v(b, 'ps'), h, mh))
ok(v(b, 'ps') < s0, 'the handbrake slows the car')
ok(h != mh, 'and it slides: the nose turns ahead of the way it is going')
ok(now().att[3] <= 10, 'with a screech')
t87.hold(b, 30, ':')
ok(v(b, 'ph') == m[S['mh']], 'off the handbrake: it straightens up')
t87.hold(b, 40, '/'); hold(b, 5)
ok(now().att[3] == 15, 'no skid noise when stopped')
print('FAILS:', fails)
