"""Sant Antoni: a crew job's men come out of the building's door (whichever
side of the block the job's square is on) and walk round to the car - not out
of the road."""
exec(open('tcrew.py').read().split("# --- perfect condition")[0])
import gendata87 as GD
OB_PED = S['OB_PED']
for phone, n, name in ((2, 4, 'SMASH+GRAB'), (3, 4, 'THE DEAL'), (1, 4, 'CASINO JOB'), (4, 4, 'PAYROLL')):
    calm(); clear_movers()
    job = take(phone, n)
    rom = b.roms[t87.BANKB]
    pn = D.PLACES[rom[SB['jobpick'] - 0x8000 + job]][0]; pick = dict(D.PLACES)[pn]
    d = GD.placedir(pn); bx, by = ((1, 0), (0, 1), (-1, 0), (0, -1))[d]
    put(b, *pick, car=True); m[S['ps']] = 0; hold(b, 2)
    first = None
    for i in range(200):
        hold(b, 1)
        for k in range(1, 24):
            if m[S['OTYPE'] + k] == OB_PED and first is None:
                first = ((m[S['OXH'] + k] * 256 + m[S['OXL'] + k]) / 256 - S['XMARGIN'], (m[S['OYH'] + k] * 256 + m[S['OYL'] + k]) / 256 - S['MARGIN'])
        if v(b, 'jstate') not in (1, 5): break
    side = first and ((first[0] - pick[0] - 0.5) * bx + (first[1] - pick[1] - 0.5) * by)
    print('    %s: pick %s (door %s), first man out at %s, state %d' % (name, pick, 'E S W N'.split()[d], first, v(b, 'jstate')))
    ok(first is not None and side > 0.5 and v(b, 'jstate') == 4, '%s: out of the door on the building side, all aboard' % name)
print('FAILS:', fails)
