"""Gameplay tests for GTA87 dev 0.3: jobs, cred, ranks, garages, damage, hearts, lives."""
import t87
from t87 import v
def hold(b, f, *k): t87.hold(b, f * 2, *k)    # game frames (25 a second)
t87.UNLOCK_JOBCARS = True
import gen_data as G
import preview87 as P
import gendata87 as D

OVER = {(x, y): 3 for x, y in D.PHONES}            # T_PHONE index in gen_data
TPHONE = G.TILE_NAMES.index('T_PHONE'); TTARGET = G.TILE_NAMES.index('T_TARGET'); TGARAGE = 16
OVER = {p: TPHONE for p in D.PHONES}; OVER.update({p: TGARAGE for p in D.GARAGES}); OVER.update({p: 17 for p in D.ATMS}); OVER.update({p: 21 for p in D.LOCKUPS}); OVER.update({p: 22 for p in D.CRUSHERS})
import gen87
TILES = G.TILES + [gen87.GARAGE, gen87.ATM] + gen87.NEWTILES

def tile_at(b, x, y):
    if not (0 <= x < 80 and 0 <= y < 60): return 8
    if (x, y) in OVER: return OVER[(x, y)]
    if v(b, 'jstate') and (x, y) == (v(b, 'jx'), v(b, 'jy')): return TTARGET
    return P.tile(x, y)

def check_map(b):
    S = b.S; m = b.m
    cx0 = v(b, 'camxl') + 256 * v(b, 'camxh'); cy0 = v(b, 'camy')
    start_ = 0x3000 + ((cy0 % 32) * 640 + cx0 * 8) % 20480   # the window as drawn (camx, camy)
    boxes = []
    for i in range(24):
        if m[S['ODRAWN'] + i]:
            bx = m[S['ODBXL'] + i] + 256 * m[S['ODBXH'] + i]; by = m[S['ODPYL'] + i] + 256 * m[S['ODPYH'] + i]
            if bx > 32767: bx -= 65536
            boxes.append((bx, by))
    bad = 0
    pending = {r for r in range(32) if m[S['pend'] + r]} if 'pend' in S else set()
    if 'rowdefer' in S and m[S['rowdefer']]: pending.add(31)
    for r in range(31):
        if r in pending: continue          # (new column cells still to come, just after the switch)
        for c in range(80):
            wx, wy = cx0 + c, cy0 + r
            if any(bx <= wx < bx + 4 and by // 8 <= wy <= (by + 15) // 8 for bx, by in boxes):
                continue
            t = tile_at(b, wx // 4 - 1, wy // 2 - 4)
            data = G.tile_bytes(TILES[t])
            want = data[(wy % 2) * 32 + (wx % 4) * 8:(wy % 2) * 32 + (wx % 4) * 8 + 8]
            ad = start_ + r * 640 + c * 8
            if ad >= 0x8000: ad -= 0x5000
            if list(m[ad:ad + 8]) != want:
                bad += 1
                if getattr(b, 'verbose', False): print('   map cell', (wx // 4 - 1, wy // 2 - 4), 'screen row', r, 'col', c, 'tile', t)
    return bad

GL = ['^', '/', '>', '\\', 'v', ',', '<', '`', '*', 'H', 'h', '#', '_', 'S']
def panel(b, row):
    """the panel as text, whatever the colour; our symbols as GL"""
    out = ''
    pats = {}
    for ch in range(32, 127):
        pats.setdefault(tuple(b.m[0xC000 + (ch - 32) * 8 + r] for r in range(8)), chr(ch))
    for i, g in enumerate(gen87.GLYPHS):
        pats[tuple(int(rw.replace('#', '1').replace('.', '0'), 2) for rw in g)] = GL[i]
    for col in range(20):
        base = 0x1980 + row * 640 + col * 32
        rows = []
        for r in range(8):
            bits = 0
            for k in range(4):
                byte = b.m[base + k * 8 + r]
                if byte & 0xAA: bits |= 0x80 >> (k * 2)
                if byte & 0x55: bits |= 0x40 >> (k * 2)
            rows.append(bits)
        out += pats.get(tuple(rows), '?')
    return out.replace('8', 'B') if row == 1 or True else out

def show(b, tag):
    print('%-14s [%s] [%s]' % (tag, panel(b, 0), panel(b, 1)))

def put(b, x, y, car=False, col=0):
    """move the player to map tile x, y (and wait for the camera)"""
    m = b.m; S = b.S
    m[S['pxh']] = x + 1; m[S['pxl']] = 0x80
    m[S['pyh']] = y + S['MARGIN']; m[S['pyl']] = 0x80     # (MARGIN: the tests' rows, t87)
    m[S['ps']] = 0; m[S['mode']] = 1 if car else 0; m[S['pcol']] = col
    m[S['ph']] = 0

def w16(b, n): return b.m[b.S[n]] + 256 * b.m[b.S[n] + 1]
def s16(b, n):
    x = w16(b, n); return x - 65536 if x > 32767 else x
def set16(b, n, val):
    val &= 0xFFFF; b.m[b.S[n]] = val & 255; b.m[b.S[n] + 1] = val >> 8

fails = 0
def ok(cond, what):
    global fails
    print(('  ok   ' if cond else '  FAIL ') + what)
    if not cond: fails += 1

b, r = t87.start()
hold(b, 5)
show(b, 'start')
ok(panel(b, 0).startswith('`00000 ROOKIE'), 'money and rank shown')
ok(panel(b, 0)[15:20] == 'HHHH3', 'four hearts, three lives')
ok('LORRY' in panel(b, 1), 'title message')
ok(check_map(b) == 0, 'map drawn right (phones and garages included)')
hold(b, 70)
show(b, 'after message')
ph0 = D.PHONES[0]
ok(panel(b, 1)[11] in '^/><v,\\`', 'arrow to the nearest phone')

# --- job 0: a car job. The car waits at the church; drive it to the offices and park.
put(b, *ph0)
hold(b, 20)
show(b, 'at phone 0')
church = dict(D.PLACES)['CHURCH']; offices = dict(D.PLACES)['OFFICES']
ok(v(b, 'jstate') == 1 and v(b, 'job') == 0, 'car job taken: fetch the car first')
ok('CAR THEFT: STEAL IT' in panel(b, 1), 'job message')
jc = v(b, 'jcar')
ok(jc < 24 and b.m[b.S['OTYPE'] + jc] == 1 and (b.m[b.S['OXH'] + jc] - 1, b.m[b.S['OYH'] + jc] - b.S['MARGIN']) == church, 'a real car is waiting at the church')
ok((v(b, 'jx'), v(b, 'jy')) == church, 'target is the car')
hold(b, 70)
show(b, 'job line')
ok(panel(b, 1).startswith('JOB CAR  P'), 'JOB CAR and P shown')
ok(check_map(b) == 0, 'map right with the pick-up marked')

# driving another car over the drop-off does nothing
put(b, *offices, car=True); hold(b, 10)
ok(v(b, 'jstate') == 1, 'any old car at the drop-off does not count')
put(b, offices[0] + 2, offices[1]); hold(b, 5)

# walk to the car and get in
put(b, *church); hold(b, 5)
t87.hold(b, 2, 'RET'); hold(b, 5)
show(b, 'in the car')
ok(v(b, 'mode') == 1 and v(b, 'pjob') == 1, 'in the job car')
ok(v(b, 'jstate') == 2 and (v(b, 'jx'), v(b, 'jy')) == offices, 'now to the offices')
ok('PARK IT' in panel(b, 1), 'park it message')
ok(v(b, 'wanted') == 1, 'stealing the job car: one star')

# get out on the way: back to fetching the car where it was left
t87.hold(b, 2, 'RET'); hold(b, 5)
ok(v(b, 'mode') == 0 and v(b, 'jstate') == 1, 'got out: the job goes back to the car')
jc = v(b, 'jcar')
ok((v(b, 'jx'), v(b, 'jy')) == (b.m[b.S['OXH'] + jc] - 1, b.m[b.S['OYH'] + jc] - b.S['MARGIN']), 'target is where the car was left')
ok('GET BACK IN' in panel(b, 1), 'get back in message')
t87.hold(b, 2, 'RET'); hold(b, 5)
ok(v(b, 'mode') == 1 and v(b, 'pjob') == 1 and v(b, 'jstate') == 2, 'back in it')

# rolling across the square isn't parking
put(b, *offices, car=True); b.m[b.S['ph']] = 12; b.m[b.S['ps']] = 60
hold(b, 1)
ok(v(b, 'jstate') == 2, 'not delivered while moving')
put(b, *offices, car=True); hold(b, 10)
show(b, 'delivered')
ok(v(b, 'jstate') == 0 and v(b, 'mode') == 0, 'parked: job done, out of the car')
ok(all(b.m[b.S['OTYPE'] + i] != 1 or (b.m[b.S['OXH'] + i] - 1, b.m[b.S['OYH'] + i] - b.S['MARGIN']) != offices for i in range(24)), 'the car is taken away')
ok(w16(b, 'money') == 280, 'paid £280 (got %d)' % w16(b, 'money'))
ok(s16(b, 'cred') == 40, 'cred 40 (got %d)' % s16(b, 'cred'))
ok('JOB DONE! +`2B0' in panel(b, 1), 'job done message')
ok(b.m[b.S['phonejob']] == 1, 'phone 0 moves to its next job')
hold(b, 80)
ok(check_map(b) == 0, 'drop-off back to normal')
ok(t87.check_sprites(b) == 0, 'sprites right')

# a job car that gets wrecked loses the job
cj = D.JOBS[2][1]                                  # phone 2's car job (2nd)
b.m[b.S['phonejob'] + 2] = 1
p2 = D.PHONES[2]
put(b, p2[0] + 1, p2[1]); hold(b, 3); put(b, *p2); hold(b, 10)
ok(v(b, 'jstate') == 1 and v(b, 'job') == 11, 'phone 2 car job taken')
put(b, *dict(D.PLACES)[cj[1]]); hold(b, 3); t87.hold(b, 2, 'RET'); hold(b, 3)
c0 = s16(b, 'cred')
b.m[b.S['pdmg']] = 40; hold(b, 5)
show(b, 'job car wrecked')
ok(v(b, 'jstate') == 0 and s16(b, 'cred') == c0 - 15, 'wrecked the job car: job lost (cred -10 -5)')
b.m[b.S['health']] = 4

# --- a hot car: steal it, get it resprayed (free: the job pays), then deliver it
hj = D.JOBS[1][1]                                  # phone 1's 2nd job
assert hj[0] == D.HOT
b.m[b.S['phonejob'] + 1] = 1
p1 = D.PHONES[1]
put(b, p1[0] + 1, p1[1]); hold(b, 3); put(b, *p1); hold(b, 10)
show(b, 'hot car job')
ok(v(b, 'jstate') == 1 and v(b, 'job') == 6 and 'HOT CAR' in panel(b, 1), 'hot car job taken')
pk = dict(D.PLACES)[hj[1]]; dr = dict(D.PLACES)[hj[2]]
put(b, *pk); hold(b, 3); t87.hold(b, 2, 'RET'); hold(b, 5)
gar = D.GARAGES[b.roms[t87.BANKB][b.SB['jobgar'] - 0x8000 + 6]]
show(b, 'to the garage')
ok(v(b, 'pjob') == 1 and v(b, 'jstate') == 3 and (v(b, 'jx'), v(b, 'jy')) == gar, 'in it: off to the garage')
hold(b, 70); show(b, 'garage line')
ok(panel(b, 1).startswith('GARAGE   R'), 'GARAGE and R on the panel')
put(b, *dr, car=True); hold(b, 10)
ok(v(b, 'jstate') == 3, 'no delivery before the respray')
m0 = w16(b, 'money'); c0 = v(b, 'pcol')
put(b, *gar, car=True); b.m[b.S['pcol']] = 2; hold(b, 10)
show(b, 'resprayed')
ok(v(b, 'jstate') == 2 and v(b, 'jspray') == 1 and (v(b, 'jx'), v(b, 'jy')) == dr, 'resprayed: now deliver it')
ok(w16(b, 'money') == m0 and v(b, 'pcol') == 0, 'new colour, no charge')
ok(v(b, 'wanted') == 0, 'the respray loses the police')
put(b, *dr, car=True); hold(b, 10)
show(b, 'hot car done')
ok(v(b, 'jstate') == 0 and w16(b, 'money') == m0 + 490, 'hot car delivered: paid £490')

# --- promotion
set16(b, 'cred', 45); b.m[b.S['rank']] = 0
put(b, *ph0)
hold(b, 30)
ok(v(b, 'jstate') == 1 and v(b, 'job') == 1, 'package job: go to the pickup first')
market = dict(D.PLACES)['MARKET']; church = dict(D.PLACES)['CHURCH']
put(b, *market); hold(b, 10)
ok(v(b, 'jstate') == 2 and (v(b, 'jx'), v(b, 'jy')) == church, 'picked up, now to the church')
put(b, *church); hold(b, 10)
show(b, 'promoted')
ok(v(b, 'rank') == 1 and 'PROMOTED: DRIVER' in panel(b, 1), 'promoted to DRIVER')
hold(b, 80)
ok(panel(b, 0)[7:13] == 'DRIVER', 'rank on the panel')

# --- time runs out
put(b, *ph0); hold(b, 10)
ok(v(b, 'jstate') == 1 and v(b, 'job') == 2, 'taxi job taken')
c0 = s16(b, 'cred')
b.m[b.S['jtime']] = 2
hold(b, 60)
show(b, 'too late')
ok(v(b, 'jstate') == 0 and s16(b, 'cred') == c0 - 5, 'too late: cred -5')
put(b, ph0[0] + 1, ph0[1]); hold(b, 5)
put(b, *ph0); hold(b, 30)
ok(v(b, 'jstate') == 1 and v(b, 'job') == 2, 'the same job again after stepping back on')
put(b, *dict(D.PLACES)['STATION'], car=True); b.m[b.S['ps']] = 0
for i in range(80):                         # (one of the crew walks out and gets in)
    hold(b, 1); b.m[b.S['ps']] = 0
    if v(b, 'jstate') == 2: break
ok(v(b, 'jstate') == 2 and v(b, 'wanted') == 1, 'the crew get in; the police saw (one star)')
b.m[b.S['wanted']] = 0
put(b, *dict(D.PLACES)['DOCKS'], car=True); hold(b, 10)
ok(v(b, 'jstate') == 0, 'taxi done')
put(b, ph0[0] + 1, ph0[1]); hold(b, 5)
put(b, *ph0); hold(b, 30)
ok(v(b, 'jstate') == 1 and v(b, 'job') == 3 and 'HEIST' in panel(b, 1), 'phone 0 job 4: the heist (HOOD now)')
b.m[b.S['jstate']] = 0; b.m[b.S['phonejob']] = 5
put(b, ph0[0] + 1, ph0[1]); hold(b, 5)
put(b, *ph0); hold(b, 30)
ok(v(b, 'jstate') == 0 and 'NO MORE WORK' in panel(b, 1), 'phone 0 has run out of work')

# --- garage
ga = D.GARAGES[0]
set16(b, 'money', 250)
put(b, *ga, car=True, col=0)
b.m[b.S['pdmg']] = 20
hold(b, 10)
show(b, 'garage')
ok(w16(b, 'money') == 150 and v(b, 'pdmg') == 0 and v(b, 'pcol') == 1, 'repaired and resprayed for £100')
hold(b, 30)
ok(w16(b, 'money') == 150, 'only once per visit')
set16(b, 'money', 50)
put(b, ga[0], ga[1] - 3, car=True); hold(b, 5)
put(b, *ga, car=True); hold(b, 10)
ok(w16(b, 'money') == 50 and 'SPRAY COSTS' in panel(b, 1), 'no money, no spray')

# --- crash damage against a wall
put(b, 29, 8, car=True)             # on the road, heading up to the sea wall
hold(b, 20)
b.m[b.S['pdmg']] = 0
b.m[b.S['ph']] = 12
hold(b, 80, ':')
ok(v(b, 'pdmg') > 0, 'hitting the sea wall at speed damages the car')
show(b, 'driving')
print('    damage after driving:', v(b, 'pdmg'))

# --- wreck
put(b, 29, 18, car=True); hold(b, 5)
h0 = v(b, 'health'); c0 = s16(b, 'cred')
b.m[b.S['pdmg']] = 40
hold(b, 10)
show(b, 'wrecked')
ok(v(b, 'mode') == 0 and v(b, 'health') == h0 - 1 and s16(b, 'cred') == c0 - 10, 'wrecked: out, a heart and 10 cred gone')

# --- regeneration
hold(b, 15 * 25 + 10)
ok(v(b, 'health') == 4, 'heart back after 15 seconds')

# --- wasted
set16(b, 'money', 300)
b.m[b.S['health']] = 1
put(b, 50, 40, car=True); hold(b, 120)
b.m[b.S['pdmg']] = 40
hold(b, 10)
show(b, 'wasted')
ok(v(b, 'lives') == 2 and v(b, 'health') == 4 and w16(b, 'money') == 200, 'WASTED: a life and £100 gone')
ok((v(b, 'pxh') - 1, v(b, 'pyh') - b.S['MARGIN']) == dict(D.PLACES)['HOSPITAL'] and v(b, 'mode') == 0, 'out by the hospital on foot')
hold(b, 5)
ok(check_map(b) == 0, 'map redrawn after respawn')
ok(t87.check_sprites(b) == 0, 'sprites right after respawn')

# --- game over
b.m[b.S['lives']] = 1; b.m[b.S['health']] = 1
put(b, 29, 18, car=True); hold(b, 5)
b.m[b.S['pdmg']] = 40; hold(b, 10)
show(b, 'game over')
ok(v(b, 'lives') == 3 and w16(b, 'money') == 0 and s16(b, 'cred') == 0, 'game over: a new game')
hold(b, 80)
show(b, 'new game')

# --- boss
set16(b, 'cred', 600)
put(b, *D.PHONES[4]); hold(b, 10)
j = v(b, 'job')
t = D.JOBS[4][0]
pick = dict(D.PLACES)[t[1]]; drop = dict(D.PLACES)[t[2]]
put(b, *pick); hold(b, 5); put(b, *drop); hold(b, 10)
show(b, 'boss')
ok(v(b, 'rank') == 5 and 'BOSS' in panel(b, 1), 'YOU ARE THE BOSS')
hold(b, 80); show(b, 'boss panel')

print('FAILS:', fails)
