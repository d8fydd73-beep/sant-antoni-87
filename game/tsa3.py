"""Map test 3 pictures: Dafydd's edits (palms, shops, lighthouse, the beach)."""
import t87
from t87 import v
b, r = t87.start(); S = b.S; m = b.m
t87.hold(b, 40)
m[S['mode']] = 1; m[S['pcol']] = 0
for name, (tx, ty) in (('passeig', (38, 79)), ('westend', (36, 66)), ('church', (46, 40)), ('egg', (75, 52)), ('fincas', (24, 12)), ('sarenal', (86, 86)), ('pier', (49, 98)), ('sunset', (15, 52))):
    m[S['pxh']] = tx + 1; m[S['pyh']] = ty + 4; m[S['ph']] = 12; m[S['ps']] = 0
    t87.hold(b, 400)
    print(name, v(b,'pxh')-1, v(b,'pyh')-4, v(b,'camxl')+256*v(b,'camxh'), v(b,'camy')+256*m[S['camyh']])
    t87.tv_picture(b, 'out/sa3-%s.png' % name)
print('done')
