exec(open('tsa.py').read().split("b, r = t87.start()")[0])
t87.SKIP_OPENING = False
b, r = t87.start(); S = b.S; m = b.m
seen = {}
names = {S['OB_TRAF']:'traf', S['OB_COP']:'cop', S.get('OB_WALK',-1):'walk', S.get('OB_OFFICER',-1):'officer'}
for k in range(1500):
    hold(b, 1)
    for i in range(1, 24):
        t = m[S['OTYPE'] + i]
        if not t: continue
        x, y = m[S['OXH'] + i] - S['XMARGIN'], m[S['OYH'] + i] - S['MARGIN']
        if tile_at(b, x, y) == S['T_WATER']:
            key = (i, t)
            if key not in seen:
                seen[key] = (k, x, y, m[S['OCOL'] + i], m[S['OH'] + i], m[S['OSPD'] + i])
                print('frame', k, 'slot', i, names.get(t, t), 'at', (x, y), 'col', m[S['OCOL']+i], 'h', m[S['OH']+i], 'spd', m[S['OSPD']+i])
print('player', v(b,'pxh')-S['XMARGIN'], v(b,'pyh')-S['MARGIN'])
