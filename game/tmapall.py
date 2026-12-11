import t87, tgame_chk, random
b, r = t87.start(); S = b.S; m = b.m
bad = n = 0; sb = 0
random.seed(7)
m[S['mode']] = 1
import os; WANT = int(os.environ.get('WANTED', 0))
for (x, y, h) in ((10, 21, 0), (70, 22, 8), (29, 50, 12), (30, 8, 4), (21, 14, 2), (50, 40, 10), (35, 35, 14), (60, 20, 6)):
    m[S['pxh']] = x + 1; m[S['pyh']] = y + 4; m[S['ph']] = h; m[S['ps']] = 0
    for i in range(60):
        if WANT: m[S['wanted']] = WANT
        t87.hold(b, 2, *random.choice([[':'], [':'], [':', 'Z'], [':', 'X'], ['/']])); n += 1
        if tgame_chk.check_map(b): bad += 1
        if t87.check_sprites(b): sb += 1
print('frames', n, 'with a wrong map', bad, 'with wrong sprites', sb)
