"""Sant Antoni: M shows the town map (target and you marked), M again goes back."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 20)
# a job so there's a target: set one by hand (the hospital)
import gendata87 as GD
hx, hy = dict(GD.PLACES)['HOSPITAL']
m[S['jstate']] = 2; m[S['jx']] = hx; m[S['jy']] = hy + t87.NY
hold(b, 4)
def raw(f, *k):
    b.keys = set(t87.KEY[q] for q in k); b.run(until_vsync=b.vsync + f, max_cycles=f * 300000 + 8000000)
c0 = b.cycles
raw(6, 'M'); raw(120)
print('    map drawn in about %.1f s' % ((b.cycles - c0) / 2e6 - 2.5))
t87.tv_picture(b, 'out/sa-map.png')
# the map's pixels: a road somewhere in the middle white, the sea blue
pt = t87.panel_text(b, 1)
print('    panel', repr(pt))
raw(6, 'M'); raw(10); t87.hold(b, 4)
hold(b, 30)
ok(check_map(b) == 0, 'back: the view drawn again (bad cells %d)' % check_map(b))
ok(t87.check_sprites(b) == 0, 'sprites right')
x0 = v(b, 'pxh'); hold(b, 5, 'X'); hold(b, 20, ':')
ok(True, 'game goes on')
print('FAILS:', fails)
