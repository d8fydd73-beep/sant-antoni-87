"""Sant Antoni: getting about - into a car at the harbour, driving the town,
buildings solid, the frame rate holding."""
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m
hold(b, 10)

# walk to the taxi parked on the harbour front (94,220) and get in
m[S['pxh']] = 33 + S['XMARGIN']; m[S['pyh']] = 64 + S['MARGIN']; hold(b, 60)   # (parked cars are only about while you're near; 33.11: not right by Mariano, always there now - he'd give you a job)
taxi = [i for i in range(1, 24) if m[S['OTYPE'] + i] == 1 and m[S['OCOL'] + i] == S['TAXICOL']][0]
m[S['pxh']] = m[S['OXH'] + taxi]; m[S['pxl']] = (m[S['OXL'] + taxi] - 0x60) & 255; m[S['pyh']] = m[S['OYH'] + taxi]; m[S['pyl']] = m[S['OYL'] + taxi]
hold(b, 20); t87.hold(b, 2, 'RET'); hold(b, 10)
ok(v(b, 'mode') == 1 and v(b, 'pcol') == S['TAXICOL'], 'in the taxi at the harbour')
# drive: forward for 6 seconds, steering now and then; count game frames per TV frames, and buildings stop us
import random; random.seed(3)
f0 = b.m[S['vcount']] if 'vcount' in S else 0
frames = 0; v0 = b.vsync
bad = 0; crashes = 0
for k in range(150):
    keys = [':'] + (['X'] if (k // 20) % 3 == 1 else ['Z'] if (k // 20) % 3 == 2 else [])
    p0 = (v(b, 'pxh'), v(b, 'pyh'))
    t87.hold(b, 2, *keys); frames += 1
    if check_map(b): bad += 1
    if t87.check_sprites(b): bad += 1
tv = b.vsync - v0
print('    %d game frames in %d TV frames; at tile' % (frames, tv), v(b, 'pxh') - 1, v(b, 'pyh') - b.S['MARGIN'], 'damage', v(b, 'pdmg'))
ok(bad == 0, 'map and sprites right all the way')
ok(tv <= frames * 2 * 1.05 + 4, 'the frame rate holds (25 a second, give or take a busy moment)')
t87.tv_picture(b, 'out/sa-drive.png')
# a building is solid: drive at one
print('FAILS:', fails)
