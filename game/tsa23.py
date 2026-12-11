"""Sant Antoni (test 24): on foot you can't be trapped in a corner of a pier
(the bottom of the west harbour wall); the marina's jetties join the road."""
exec(open('tsa20.py').read().split("# the bottom of the west wall road")[0])
NY = t87.NY
def tryout(x, y, xl, yl):
    best = 0
    for h in (0, 4, 8, 12):
        m[S['mode']] = 0; put(x, y - NY, xl, yl); m[S['ph']] = h; m[S['mh']] = h; hold(b, 1)
        p0 = at(); go(12, ':'); p = at()
        best = max(best, abs(p[0] - p0[0]) + abs(p[1] - p0[1]))
    return best
for (x, y, xl, yl) in ((48, 182, 0x10, 0xF0), (51, 182, 0xF0, 0xF0), (49, 183, 0x10, 0xF0), (50, 183, 0xF0, 0xF0)):
    d = tryout(x, y, xl, yl); print('    corner', (x, y), 'walks', round(d, 2))
    ok(d > 0.3, 'on foot in the corner at %s: you can walk out' % ((x, y),))
# walk into the corner at the bottom of the wall (south-west), then turn round and walk back up
m[S['mode']] = 0; put(48, 181 - NY, 0x80, 0x80); m[S['ph']] = 6; m[S['mh']] = 6; hold(b, 1)
go(40, ':'); pc = at()
go(4, 'X'); go(40, ':'); pn = at()
print('    into the corner', pc, 'then out', pn)
ok(pn[1] + NY < pc[1] + NY - 0.5, 'into the bottom corner of the pier and out again')
# the marina: from the road onto the jetty and along it
T = D['t']
ok(all(mkmap.TILE[T[y][34]] == mkmap.TILE[T[160][34]] for y in (161, 162, 168, 169)) and all(mkmap.TILE[T[y][41]] == mkmap.TILE[T[160][41]] for y in (161, 162, 168, 169)), "the marina's jetties joined, and to the quay at the top")
m[S['mode']] = 0; put(35, 161 - NY, 0x80, 0x80); m[S['ph']] = 8; m[S['mh']] = 8; hold(b, 1)
go(10, ':'); m[S['ph']] = 4; m[S['mh']] = 4; go(80, ':'); pj = at()   # (turned to face south)
print('    along the jetty:', pj)
ok(pj[1] + NY > 168, 'from the road down the jetty')
print('FAILS:', fails)
