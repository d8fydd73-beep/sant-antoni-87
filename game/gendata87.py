"""Places, phone boxes, garages and jobs for GTA87 (checked against the map)."""
import sys
sys.path.insert(0, '../gta')
import preview87 as P

def ring_left(b, c):  return (b * 7 + 2, c * 7 + 4)    # left side of a block, next to a road
def ring_top(b, c):   return (b * 7 + 4, c * 7 + 2)
def ring_right(b, c): return (b * 7 + 6, c * 7 + 4)

PLACES = [  # name (max 8), tile
    ('DOCKS',    ring_top(3, 8)),
    ('WAREHSE',  ring_left(0, 5)),
    ('MARKET',   ring_top(2, 5)),
    ('STATION',  ring_left(7, 1)),
    ('LIGHTHSE', ring_left(6, 3)),    # Sant Antoni: the end of the west harbour wall
    ('MANSION',  ring_left(0, 0)),
    ('CHURCH',   ring_left(3, 0)),
    ('HOSPITAL', (131, 50)),         # Sant Antoni: the Centre de Salut
    ('CASINO',   ring_left(8, 2)),
    ('PIER',     ring_top(10, 8)),
    ('HOTEL',    ring_left(7, 7)),
    ('BANK',     ring_left(5, 5)),
    ('FINCA',    ring_left(8, 6)),    # Sant Antoni: the finca with the old bus, in the farmland
    ('FACTORY',  ring_left(4, 6)),
    ('JEWELLER', ring_left(3, 4)),     # (where the river was)
    ('PRISON',   ring_left(6, 4)),
    ('SCRAPYRD', ring_top(4, 4)),      # the tow truck's yard
]
# Sant Antoni: the places are real ones (from OpenStreetMap), each moved to the nearest
# kerb - a pavement tile beside a road that a car can reach from the harbour - so a
# target is never inside a building or cut off
SA_PLACES = {'DOCKS': (50, 124),      # the ferry terminal
             'WAREHSE': (85, 105),    # the harbour crane
             'MARKET': (57, 78),      # Mercat Pages
             'STATION': (117, 75),    # the bus station
             'LIGHTHSE': (65, 101),    # the Ajuntament
             'MANSION': (152, 55),    # a villa on the hill
             'CHURCH': (99, 78),      # the Esglesia
             'HOSPITAL': (135, 71),   # the Centre de Salut
             'CASINO': (30, 82),      # Cafe del Mar (the sunset strip)
             'PIER': (40, 129),       # out along the breakwater
             'HOTEL': (88, 92),       # Hotel Portmany
             'BANK': (84, 97),        # Banco Santander
             'FINCA': (50, 75),      # Col. Cervantes
             'FACTORY': (158, 95),    # by Lidl, the industrial end
             'JEWELLER': (86, 87),    # the West End
             'PRISON': (58, 29),      # the Policia Local (jail breaks)
             'SCRAPYRD': (148, 104)}  # out past S'Arenal
import re, collections
import mkmap
TCLASS = [int(v) for ln in re.search(r'\.tclass\n(.*?)\n\n', open('city.6502').read(), re.S).group(1).splitlines()
          for v in ln.split('\\')[0].replace('EQUB', '').split(',') if v.strip()]
MW, MH = mkmap.W, mkmap.H
def satile(x, y):
    if not (0 <= x < MW and 0 <= y < MH): return mkmap.consts['T_WATER']
    e = mkmap.EDITS.get((x, y))
    return mkmap.consts[mkmap.CODE[e]] if e else mkmap.TILE[mkmap.T[y][x]]
CARS = {(x, y) for y in range(MH) for x in range(MW) if TCLASS[satile(x, y)] & 1}
REACH = set(); q = collections.deque([mkmap.START]); REACH.add(mkmap.START)
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        p = (x + dx, y + dy)
        if p in CARS and p not in REACH: REACH.add(p); q.append(p)
ROADT = range(0, 5)
KERBS = sorted(p for p in REACH if satile(*p) == mkmap.consts['T_PAVE'] and p not in mkmap.ZONES
               and any(satile(p[0] + dx, p[1] + dy) in ROADT for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))))
# (Sant Antoni: out in the farmland, the red earth beside a track counts too)
KERBS = sorted(set(KERBS) | {p for p in REACH if satile(*p) == mkmap.consts['T_GRASS'] and p not in mkmap.ZONES
               and any(satile(p[0] + dx, p[1] + dy) == mkmap.consts['T_WAREH'] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))})
def snap(p): return min(KERBS, key=lambda k: (k[0] - p[0]) ** 2 + (k[1] - p[1]) ** 2)
SA_PLACES.update({k: tuple(v) for k, v in mkmap.D.get('places', {}).items()})   # (the designed map's own)
PLACES = [(n, snap(SA_PLACES[n])) for n, _ in PLACES]
# (33.10) the pier's only 'kerb' is the one-square ledge Neus stands on, at the
# water's edge: a car can't be driven onto it and stopped, so a car job there
# could never be finished.  The pier road beside her instead (raw 50,178)
PLACES = [(n, (50, 178) if n == 'PIER' else p) for n, p in PLACES]
_bfs = {}
def roaddist(a, b):
    if a not in _bfs:
        d = {a: 0}; q = collections.deque([a])
        while q:
            p = q.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (p[0] + dx, p[1] + dy)
                if n in REACH and n not in d: d[n] = d[p] + 1; q.append(n)
        _bfs[a] = d
    return _bfs[a].get(b)
POLICE = snap(tuple(mkmap.D.get('police', (58, 29))))
PHONES = [ring_top(3, 2), ring_top(9, 1), ring_top(1, 6), ring_top(7, 5), ring_top(10, 7)]
GARAGES = [ring_right(5, 1), ring_right(1, 3), ring_right(6, 7)]
ATMS = [ring_right(4, 2), ring_right(2, 5), ring_right(8, 1), ring_right(9, 6)]
LOCKUPS = [ring_right(2, 4), ring_right(8, 4)]    # drive in out of sight: the police lose you
CRUSHERS = [ring_right(4, 4)]                      # the scrapyard: cash for a car
# (the designed map's own phone boxes, garages, cash machines, lock-ups and crusher)
for _k, _n in (('phones', 'PHONES'), ('garages', 'GARAGES'), ('atms', 'ATMS'), ('lockups', 'LOCKUPS'), ('crushers', 'CRUSHERS')):
    if _k in mkmap.D: globals()[_n] = [tuple(p) for p in mkmap.D[_k]]

def placedir(name):
    """which way the building (its door) is from the place: 0 = +x, 1 = +y, 2 = -x, 3 = -y
    (Sant Antoni: away from the road - places can be on any side of a block)"""
    x, y = dict(PLACES)[name]
    for d, (dx, dy) in enumerate(((-1, 0), (0, -1), (1, 0), (0, 1))):
        if satile(x + dx, y + dy) in ROADT or satile(x + dx, y + dy) == mkmap.consts['T_WAREH']: return d
    return 0

CAR, PACKAGE, TAXI, HOT, HEIST, TOW = 0, 1, 2, 3, 4, 5   # car theft, narcotics, getaway, hot car, crew job, tow
# tow jobs, given out over the radio in the tow truck: (broken-down car's place, where it goes)
HAULJOBS = [('DOCKS', 'STATION'), ('WAREHSE', 'PIER'), ('FACTORY', 'MANSION'), ('MARKET', 'HOSPITAL'), ('STATION', 'WAREHSE')]
TOWJOBS = [('MARKET', 'SCRAPYRD'), ('HOTEL', 'LIGHTHSE'), ('CHURCH', 'SCRAPYRD'), ('PIER', 'FACTORY'), ('MANSION', 'SCRAPYRD')]
# crew jobs (all type HEIST): what kind - see police87.6502's kind tables
BANK, SMASH, JAIL, DEAL, CASINOJOB, PAYROLL = 0, 1, 2, 3, 4, 5
KINDPAY = {BANK: 1.0, SMASH: 0.6, JAIL: 0.8, DEAL: 0.7, CASINOJOB: 1.2, PAYROLL: 1.5}
# a crew job: (HEIST, crew's safe house, the job, hideout, rank needed, kind)
# (a jail break picks its man up at the prison gate: the job is the same place)
# each phone's run of jobs: (type, pickup place or None, drop place)
# (Sant Antoni: narcotics and people from further off - the farmland, the harbour walls)
JOBS = [
    [(CAR, 'CHURCH', 'LIGHTHSE'), (PACKAGE, 'MARKET', 'PIER'), (TAXI, 'STATION', 'FINCA'), (HEIST, 'WAREHSE', 'BANK', 'DOCKS', 2, BANK),
     (HEIST, 'PRISON', 'PRISON', 'MANSION', 3, JAIL)],
    [(PACKAGE, 'CASINO', 'FINCA'), (HOT, 'STATION', 'PIER'), (TAXI, 'HOTEL', 'MANSION'), (HEIST, 'MANSION', 'BANK', 'PIER', 3, BANK),
     (HEIST, 'HOTEL', 'CASINO', 'WAREHSE', 4, CASINOJOB)],
    [(TAXI, 'WAREHSE', 'LIGHTHSE'), (CAR, 'MARKET', 'DOCKS'), (PACKAGE, 'FACTORY', 'FINCA'), (CAR, 'FINCA', 'CASINO'),
     (HEIST, 'MARKET', 'JEWELLER', 'DOCKS', 1, SMASH)],
    [(HOT, 'HOSPITAL', 'FINCA'), (TAXI, 'FACTORY', 'MANSION'), (PACKAGE, 'MANSION', 'LIGHTHSE'), (PACKAGE, 'FINCA', 'PIER'),
     (HEIST, 'FACTORY', 'PIER', 'HOTEL', 2, DEAL)],
    [(PACKAGE, 'PIER', 'MANSION'), (TAXI, 'LIGHTHSE', 'FACTORY'), (HOT, 'FACTORY', 'WAREHSE'), (HEIST, 'HOTEL', 'BANK', 'FACTORY', 4, BANK),
     (HEIST, 'FINCA', 'FACTORY', 'DOCKS', 5, PAYROLL)],
]
RANKS = [('ROOKIE', 0), ('DRIVER', 50), ('HOOD', 130), ('FIXER', 260), ('BIGSHOT', 420), ('BOSS', 620)]

def walkable(t): return t in (0, 1, 2, 3, 4, 5, 6, 12)   # road, pavement, grass, car park
def check():
    used = set()
    for n, (x, y) in PLACES:
        assert (x, y) in KERBS or (n == 'PIER' and (x, y) in REACH), (n, x, y)   # (Sant Antoni: on a kerb a car can reach; the pier: its road)
        assert (x, y) not in used; used.add((x, y))
        assert len(n) <= 8
        for r in (mkmap.D.get('carstop'), mkmap.D.get('pathstop')):   # (Sant Antoni: not where no vehicle may go)
            assert not r or not (r[0] <= x <= r[2] and r[1] <= y <= r[3]), (n, x, y, r)
    for x, y in PHONES + GARAGES + ATMS + LOCKUPS + CRUSHERS:
        assert x < 80, (x, y)                                    # (overcol covers columns 0-79)
        assert (x, y) not in used, (x, y); used.add((x, y))
    # a garage must be next to a road so a car can get in
    for x, y in GARAGES + LOCKUPS + CRUSHERS:
        assert any(satile(x + dx, y + dy) in ROADT for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))), (x, y)

def dist(a, b):
    r = roaddist(a, b) if a in REACH and b in REACH else None    # by road where it can be
    return r if r is not None else abs(a[0] - b[0]) + abs(a[1] - b[1])

def build():
    check()
    pos = dict(PLACES); idx = {n: i for i, (n, _) in enumerate(PLACES)}
    L = ['\\ Generated by gendata87.py - do not edit', '']
    L.append('NPLACES = %d' % len(PLACES))
    L.append('.placename')
    for n, _ in PLACES: L.append('    EQUS "%s"' % n.ljust(8))
    L.append('.placex : EQUB ' + ','.join(str(p[0]) for _, p in PLACES))
    L.append('.placey : EQUB ' + ','.join(str(p[1]) for _, p in PLACES))
    L.append('.placedir : EQUB ' + ','.join(str(placedir(n)) for n, _ in PLACES))
    L.append('HOSPITAL = %d' % idx['HOSPITAL'])
    L.append('POLICEX = %d : POLICEY = %d   \\ the Policia Local (busted: out on foot here)' % POLICE)
    # taxi fares wait on kerbs: up to 255 of them, spread over the town
    ks = KERBS[::max(1, (len(KERBS) + 254) // 255)][:255]
    K = ['\\ Generated by gendata87.py - do not edit (kerbs for taxi fares: bank C)', 'NKERBS = %d' % len(ks)]
    K.append('.kerbx : EQUB ' + ','.join(str(k[0]) for k in ks))
    K.append('.kerby : EQUB ' + ','.join(str(k[1]) for k in ks))
    open('kerbs87.6502', 'w').write('\n'.join(K) + '\n')
    print('places', PLACES, 'kerbs', len(KERBS), '->', len(ks))
    O = ['\\ Generated by gendata87.py - do not edit (map squares: in both banks)']
    O.append('NPHONES = %d' % len(PHONES))
    O.append('NGARAGES = %d' % len(GARAGES))
    O.append('NATMS = %d' % len(ATMS))
    ov = [(x, y, 'T_PHONE') for x, y in PHONES] + [(x, y, 'T_GARAGE') for x, y in GARAGES] + [(x, y, 'T_ATM') for x, y in ATMS]
    ov += [(x, y, 'T_LOCKDOOR') for x, y in LOCKUPS] + [(x, y, 'T_CRUSHER') for x, y in CRUSHERS]
    O.append('NOVER = %d   \\ map squares that aren\'t from the block pattern' % len(ov))
    O.append('.overx : EQUB ' + ','.join(str(o[0]) for o in ov))
    O.append('.overy : EQUB ' + ','.join(str(o[1]) for o in ov))
    O.append('.overt : EQUB ' + ','.join(o[2] for o in ov))
    cols = set(o[0] for o in ov)
    O.append('.overcol   \\ 1 where a map column has a phone box or a garage')
    O.append('    EQUB ' + ','.join('1' if x in cols else '0' for x in range(128)))   # (Sant Antoni: the map's over 80 wide)
    open('over87.6502', 'w').write('\n'.join(O) + '\n')
    L.append('JOBSPERPHONE = 5')
    jj = [i * 5 + k for i, ph in enumerate(JOBS) for k, j in enumerate(ph) if j[0] == HEIST and j[5] == JAIL][0]
    L.append('JAILJOB = %d   \\ (Sant Antoni: the crew you left behind - the next phone gives this)' % jj)
    jt, jp, jd, jtm, jrl, jrh, jc, jg, jm, jr, jk = [], [], [], [], [], [], [], [], [], [], []
    totalcred = 0
    for ph, jobs in zip(PHONES, JOBS):
        for job in jobs:
            typ, pick, drop = job[:3]
            mid, need, kind = pick, 0, 0
            if typ == HEIST:
                typ, pick, mid, drop, need, kind = job
            route = dist(ph, pos[pick]) + dist(pos[pick], pos[drop])
            gar = 255
            if typ == HEIST:   # untimed; the garage nearest the bank loses the police
                gar = min(range(len(GARAGES)), key=lambda g: dist(pos[mid], GARAGES[g]))
                route = dist(ph, pos[pick]) + dist(pos[pick], pos[mid]) + dist(pos[mid], GARAGES[gar]) + dist(GARAGES[gar], pos[drop])
                t = 0
            elif typ == HOT:     # walk to the car, drive it to the nearest garage, then on
                gar = min(range(len(GARAGES)), key=lambda g: dist(pos[pick], GARAGES[g]))
                route = dist(ph, pos[pick]) + dist(pos[pick], GARAGES[gar]) + dist(GARAGES[gar], pos[drop])
                t = min(99, 24 + dist(ph, pos[pick]) * 45 // 100 + (route - dist(ph, pos[pick])) * 30 // 100)
            elif typ == CAR:   # walk to the car, then drive it
                t = min(99, 18 + dist(ph, pos[pick]) * 45 // 100 + dist(pos[pick], pos[drop]) * 30 // 100)
            else:
                t = min(99, 25 + route * 30 // 100 + (8 if typ == PACKAGE else 0))
            reward = (60 + route * 4) // 10 * 10
            cred = {CAR: 35, PACKAGE: 45, TAXI: 55, HOT: 60, HEIST: 110}[typ] + route // 10
            if typ == HEIST: reward = int((1000 + route * 10) * KINDPAY[kind]) // 50 * 50
            jm.append(idx[mid]); jr.append(need); jk.append(kind)
            jg.append(gar)
            totalcred += cred
            jt.append(typ); jp.append(idx[pick]); jd.append(idx[drop])
            jtm.append(t); jrl.append(reward & 255); jrh.append(reward >> 8); jc.append(cred)
    L.append('NRANKS = %d' % len(RANKS))
    L.append('.rankname')
    for n, _ in RANKS: L.append('    EQUS "%s"' % n.ljust(7))
    L.append('.rankcredl : EQUB ' + ','.join(str(c & 255) for _, c in RANKS))
    L.append('.rankcredh : EQUB ' + ','.join(str(c >> 8) for _, c in RANKS))
    L.append('TOWJOB0 = %d' % len(jt))
    L.append('NTOW = %d' % len(TOWJOBS))
    for pick, drop in TOWJOBS:
        route = dist(pos['SCRAPYRD'], pos[pick]) + dist(pos[pick], pos[drop])
        jt.append(TOW); jp.append(idx[pick]); jd.append(idx[drop]); jm.append(idx[pick])
        jtm.append(min(99, 35 + route * 40 // 100)); r = (60 + route * 4) // 10 * 10
        jrl.append(r & 255); jrh.append(r >> 8); jc.append(40 + route // 10); jg.append(255); jr.append(0); jk.append(0)
    # haulage: the lorry fetches a trailer and takes it across town (tow job code)
    L.append('HAULJOB0 = %d' % len(jt))
    L.append('NHAUL = %d' % len(HAULJOBS))
    for pick, drop in HAULJOBS:
        route = dist(pos[pick], pos[drop])          # (all long hauls: 59-91 squares)
        jt.append(TOW); jp.append(idx[pick]); jd.append(idx[drop]); jm.append(idx[pick])
        jtm.append(min(99, 30 + route * 3 // 4)); r = (100 + route * 8) // 10 * 10
        jrl.append(r & 255); jrh.append(r >> 8); jc.append(50 + route // 8); jg.append(255); jr.append(0); jk.append(0)
    # a taxi fare: where from and to is worked out as it happens
    L.append('TAXIJOB = %d' % len(jt))
    for name, arr, val in (('jt', jt, 6), ('jp', jp, 0), ('jd', jd, 0), ('jm', jm, 0), ('jtm', jtm, 30), ('jrl', jrl, 0), ('jrh', jrh, 0), ('jc', jc, 0), ('jg', jg, 255), ('jr', jr, 0), ('jk', jk, 0)):
        arr.append(val)
    # an ambulance call: the same, worked out as it happens
    L.append('AMBJOB = %d' % len(jt))
    for name, arr, val in (('jt', jt, 7), ('jp', jp, 0), ('jd', jd, idx['HOSPITAL']), ('jm', jm, 0), ('jtm', jtm, 30), ('jrl', jrl, 0), ('jrh', jrh, 0), ('jc', jc, 0), ('jg', jg, 255), ('jr', jr, 0), ('jk', jk, 0)):
        arr.append(val)
    for name, arr in (('jobtype', jt), ('jobpick', jp), ('jobdrop', jd), ('jobtime', jtm),
                      ('jobrewl', jrl), ('jobrewh', jrh), ('jobcred', jc), ('jobgar', jg), ('jobmid', jm), ('jobrank', jr), ('jobkind', jk)):
        L.append('.%s : EQUB %s' % (name, ','.join(str(v) for v in arr)))
    print(len(jt), 'jobs, cred available', totalcred, '; BOSS needs', RANKS[-1][1])
    print('times', jtm); print('rewards', [l + 256 * h for l, h in zip(jrl, jrh)]); print('cred', jc)
    return '\n'.join(L) + '\n'

if __name__ == '__main__':
    open('jobs87.6502', 'w').write(build())
