"""Simplify the traced town (tiles_town.json -> tiles_simple.json) the way hand
edits do: tidy the roads (fill notches, drop 1-tile slivers and stray bits,
keep every road connected), then clear the specks of clutter between them.
Dafydd's hand edits still go on top afterwards."""
import json, numpy as np
from scipy import ndimage as nd
C = dict(sea=0, sand=1, road=2, lane=3, track=4, bldg=5, town=6, field=7, wood=8, rock=9, quay=10, water=11, path=12)
D = json.load(open('tiles_town.json'))
T = np.array(D['t'], dtype=np.int16)
T[T == C['lane']] = C['road']                       # one kind of street
N4 = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
FIXED = (C['sea'], C['water'], C['quay'])            # never changed by the tidy

def roadmask(): return T == C['road']
def comps(m): return nd.label(m, structure=N4)

# 1. fill notches: a non-road tile with road on 3 or 4 sides becomes road
for _ in range(2):
    R = roadmask()
    n = nd.convolve(R.astype(int), N4, mode='constant')
    fill = (~R) & (n >= 3) & ~np.isin(T, FIXED)
    T[fill] = C['road']

# 2. thin slivers: road tiles not in any 2x2 road block go, unless they hold the network together
R = roadmask()
lab0, n0 = comps(R)
B = R[:-1, :-1] & R[1:, :-1] & R[:-1, 1:] & R[1:, 1:]   # 2x2 road blocks by top-left corner
blk = np.zeros_like(R)
for dy in (0, 1):
    for dx in (0, 1):
        blk[dy:dy + B.shape[0], dx:dx + B.shape[1]] |= B
thin = R & ~blk
keep = blk.copy()
# a thin tile stays if dropping thin tiles would split or shrink its road piece
lab1, _ = comps(keep)
# keep thin runs that join two or more thick pieces (bridges); drop dead-end slivers
tl, tn = comps(thin)
for k in range(1, tn + 1):
    run = tl == k
    touch = nd.binary_dilation(run, structure=N4) & keep
    pieces = set(np.unique(lab1[touch])) - {0}
    if len(pieces) >= 2 or run.sum() > 4: keep |= run   # bridges, and real lanes (the long pier)
dropped = R & ~keep
# what a dropped road tile becomes: the commonest non-road neighbour
def fill_from_neighbours(mask, exclude):
    for y, x in zip(*np.nonzero(mask)):
        ys, xs = slice(max(0, y - 1), y + 2), slice(max(0, x - 1), x + 2)
        v = [c for c in T[ys, xs].ravel() if c not in exclude]
        T[y, x] = max(set(v), key=v.count) if v else C['town']
fill_from_neighbours(dropped, (C['road'], C['sea']))

# 3. stray bits: road pieces under 10 tiles that aren't the town's network
lab, n = comps(roadmask())
size = nd.sum(np.ones_like(lab), lab, range(1, n + 1))
small = np.isin(lab, [k + 1 for k, s in enumerate(size) if s < 10])
fill_from_neighbours(small, (C['road'], C['sea']))

# 4. clutter: a land tile unlike all but one of its 8 neighbours takes the commonest of them (twice)
LAND = (C['sand'], C['track'], C['bldg'], C['town'], C['field'], C['wood'], C['rock'], C['path'])
for _ in range(2):
    U = T.copy()
    for y in range(1, T.shape[0] - 1):
        for x in range(1, T.shape[1] - 1):
            c = T[y, x]
            if c not in LAND: continue
            nb = [v for v in T[y - 1:y + 2, x - 1:x + 2].ravel()]
            nb.remove(c)
            if nb.count(c) <= 1:
                v = [w for w in nb if w in LAND]
                if v:
                    best = max(set(v), key=v.count)
                    if v.count(best) >= 4: U[y, x] = best
    T = U

# 5. city blocks: in each block between roads, the built-up tiles along the road become
# pavement and the rest building, so every block reads as one: road, kerb, houses
BLOCKS = '--noblocks' not in __import__('sys').argv
if BLOCKS:
    URB = (C['bldg'], C['town'])
    lab, n = comps(~roadmask() & ~np.isin(T, (C['sea'], C['water'])))
    nearroad = nd.binary_dilation(roadmask(), structure=N4) & ~roadmask()
    for k in range(1, n + 1):
        blk = lab == k
        urb = blk & np.isin(T, URB)
        if urb.sum() < 4: continue
        built = (blk & (T == C['bldg'])).sum() / urb.sum()
        inner = urb & ~nearroad
        if inner.sum() < 0.5 * urb.sum():         # a thin block (old town): keep its houses on the street,
            if built >= 0.25: T[inner] = C['bldg']    # just fill the yards behind them
            continue
        T[urb & nearroad] = C['town']
        if built >= 0.25: T[inner] = C['bldg']
R0 = np.isin(np.array(D['t']), (C['road'], C['lane']))
print('road tiles', int(R0.sum()), '->', int(roadmask().sum()))
print('road pieces', comps(R0)[1], '->', comps(roadmask())[1])
print('tiles changed', int((np.array(D['t']) != T).sum() - (np.array(D['t']) == C['lane']).sum()))
json.dump(dict(D, t=T.tolist()), open('tiles_simple.json', 'w'))
