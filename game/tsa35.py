"""Sant Antoni (33.24): the title screen - at power-on (SPACE to play, then
the town's drawn again) and after GAME OVER; and the release build's lack
of test keys is checked by build87 (SA87RELEASE=1)."""
import os
os.environ['KEEPTITLE'] = '1'
exec(open('tsa.py').read().split("b, r = t87.start()")[0])
b, r = t87.start(); S = b.S; m = b.m
def scr_text(row):
    """the title's row: is anything drawn there (any non-zero byte)?"""
    import t87 as _t
    return any(b.m[a] for a in range(0x3000 + row * 640, 0x3000 + row * 640 + 640))
b.run(until_vsync=b.vsync + 30, max_cycles=32 * 400000)
print('    titled', m[S['titled']], 'pc', hex(b.pc))
t87.tv_picture(b, 'out/sa3324-title.png')
ok(m[S['titled']] == 1, 'the title is up at power-on')
x0 = m[S['pxh']]
b.run(until_vsync=b.vsync + 30, max_cycles=32 * 400000)
ok(m[S['pxh']] == x0, 'the game waits on the title')
t87.title_space(b); hold(b, 10)
ok(check_map(b) == 0, 'SPACE: the town drawn again, playing')
print('FAILS:', fails)
