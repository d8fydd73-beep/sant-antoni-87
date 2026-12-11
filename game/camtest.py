exec(open('test.py').read().split("hold(80)")[0])
import random
hold(80)
def scr():
    cx = v('ncamxl') + 256 * v('ncamxh'); cl = v('ncll') + 256 * v('nclh')
    sbx = v('sbxl') + 256 * v('sbxh'); spy = v('spyl') + 256 * v('spyh')
    if sbx > 32767: sbx -= 65536
    return sbx - cx, 40 + spy - cl
def onscreen():
    x, y = scr()
    return 0 <= x and x + 3 <= 79 and 90 <= y + 3 and y + 12 <= 279   # real top edge ~88   # car body rows 4..12 of the sprite
# 1. manoeuvring in a small space
cams = set()
for k in [[':'], ['/'], [':', 'Z'], ['/'], [':', 'X'], ['/'], [':'], ['/']] * 2:
    hold(4, *k); hold(4)
    cams.add((v('ncamxl') + 256 * v('ncamxh'), v('ncll') + 256 * v('nclh')))
print('1. manoeuvring: camera moved to', len(cams), 'positions:', sorted(cams)[:6])
# 2. each map edge: drive along it
def place(tx, ty, h):
    m[S['pxh']] = tx + 1; m[S['pxl']] = 0x80; m[S['pyh']] = ty + 4; m[S['pyl']] = 0x80
    m[S['ph']] = h; m[S['ps']] = 0
for name, (tx, ty, h) in {'left edge going up': (0, 50, 12), 'right edge going down': (78, 10, 4),
                          'top edge going left': (40, 0, 8), 'bottom edge going right': (10, 57, 0)}.items():
    place(tx, ty, h)
    m[S['ps']] = 0
    for i in range(80):          # let the camera arrive (it can't jump)
        hold(2); m[S['ps']] = 0
    bad = 0; n = 0
    for i in range(80):
        hold(2, ':'); n += 1
        if not (onscreen() and v('drawn')):
            bad += 1; print('   miss', i, scr(), 'drawn', v('drawn'), 'spd', v('ps'), 'head', v('ph'))
    print('2.', name, ': frames with the car not fully shown', bad, 'of', n, 'final tile', (v('pxh') - 1, v('pyh') - 4), 'pos', scr())
# 3. random hard driving
random.seed(11); bad = 0
for i in range(400):
    hold(4, *random.choice([[':'], [':', 'Z'], [':', 'X'], ['/'], [':'], [':']]))
    if not (onscreen() and v('drawn')):
        bad += 1; print('   miss', i, scr(), 'drawn', v('drawn'), 'spd', v('ps'), 'head', v('ph'), 'cam', v('ncll')+256*v('nclh'))
print('3. random driving: times the car was not fully on screen:', bad, 'of 400')
