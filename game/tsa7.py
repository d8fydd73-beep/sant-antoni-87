"""Sant Antoni, designed town: a job from a phone box (on foot), the place on a
reachable kerb, done; the police on the streets when wanted."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
import gendata87 as GD
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
px, py = GD.PHONES[0]
m[S['mode']] = 0
m[S['pxh']] = px + S['XMARGIN']; m[S['pxl']] = 0x80; m[S['pyh']] = py + S['MARGIN']; m[S['pyl']] = 0x80
hold(b, 30)
print('    on the phone at', (px, py), 'jstate', v(b, 'jstate'), 'job', v(b, 'job'), 'target', v(b, 'jx'), v(b, 'jy'))
ok(v(b, 'jstate') == 1, 'a job from the phone box')
jx, jy = v(b, 'jx'), v(b, 'jy')
ok((jx, jy) in set(GD.KERBS), 'its place is a kerb a car can reach')
# the police: wanted, on the streets
m[S['wanted']] = 2
cops = 0
for k in range(300):
    hold(b, 1)
    cops = max(cops, sum(1 for i in range(24) if m[S['OTYPE'] + i] in (S['OB_COP'], S.get('OB_OFFICER', 255))))
ok(cops >= 1, 'the police come out (%d at once)' % cops)
print('FAILS:', fails)
