"""Vice87 0.10: sound.  Records every byte sent to the SN76489 (through the
System VIA) and checks what the chip is doing; writes a WAV preview."""
import sys, struct, math, random
exec(open('tgame.py').read().split("b, r = t87.start()")[0])
b, r = t87.start()
S = b.S; m = b.m; SB = b.SB
CLOCK = 2000000

class Chip:
    """the SN76489 state from the logged bytes"""
    def __init__(s):
        s.per = [1023, 1023, 1023]; s.att = [15, 15, 15, 15]; s.noise = 0; s.latch = 0
    def write(s, v):
        if v & 0x80:
            s.latch = (v >> 4) & 7
            ch, vol = s.latch >> 1, s.latch & 1
            if vol: s.att[ch] = v & 15
            elif ch < 3: s.per[ch] = (s.per[ch] & 0x3F0) | (v & 15)
            else: s.noise = v & 7
        else:
            ch, vol = s.latch >> 1, s.latch & 1
            if not vol and ch < 3: s.per[ch] = (s.per[ch] & 15) | ((v & 63) << 4)
def state_at(t):
    c = Chip()
    for (cy, v) in getattr(b, 'snd_log', []):
        if cy > t: break
        c.write(v)
    return c
def now(): return state_at(b.cycles)
def hz(p): return 125000 / max(p, 1)

hold(b, 30)
c = now()
ok(c.att[0] == 15, 'on foot: no engine')
# into a car, then speed up
put(b, 10, 42, car=True); m[S['ph']] = 0; hold(b, 5)
c = now()
ok(c.att[0] == 15, 'in a car, stopped: quiet')
t87.hold(b, 6, ':')
c = now(); p0 = c.per[0]
ok(c.att[0] == 14, 'moving: the engine (attenuation %d, %d Hz)' % (c.att[0], hz(c.per[0])))
t87.hold(b, 30, ':')
c = now(); p1 = c.per[0]
print('    engine idle %d Hz, at speed %d (%d Hz)' % (hz(p0), v(b, 'ps'), hz(p1)))
ok(p1 < p0 - 60, 'the engine note rises with speed')
# a crash: damage goes up
n0 = len(b.snd_log)
m[S['pdmg']] = v(b, 'pdmg') + 3; hold(b, 1)
c = now()
ok(c.att[3] <= 3, 'a crash: a burst of noise (attenuation %d)' % c.att[3])
hold(b, 20)
c = now()
ok(c.att[3] == 15, 'and it dies away')
# a write-off: a long explosion
m[S['pdmg']] = 40; hold(b, 2)
c = now()
ok(c.att[3] == 0 and v(b, 'mode') == 0, 'car wrecked: an explosion')
hold(b, 8)
ok(now().att[3] < 8, 'that goes on a while')
hold(b, 30)
m[S['health']] = 4
put(b, 10, 42, car=True); m[S['ph']] = 0; hold(b, 5)
# the siren: wanted, police on the screen
m[S['wanted']] = 2
seen = set()
for i in range(250):
    m[SB['wantedt']] = 0
    hold(b, 1)
    c = now()
    if c.att[1] < 15: seen.add(c.per[1])
print('    siren tones', sorted(hz(p) for p in seen))
ok(len(seen) == 2, 'the siren: two tones when the police are about')
m[S['wanted']] = 0; hold(b, 3)
for i in range(1, 24):
    if m[S['OTYPE'] + i] in (5, 6): m[S['OTYPE'] + i] = 0
hold(b, 3)
ok(now().att[1] == 15, 'no stars: no siren')
# a job done: the jingle
def notes_during(frames, ch=2):
    # the note sounding at the end of each game frame
    out = []; last = None
    for i in range(frames):
        hold(b, 1)
        c = now()
        k = round(hz(c.per[ch])) if c.att[ch] < 15 else None
        if k != last:
            if k: out.append(k)
            last = k
    return out
ph0 = D.PHONES[0]
put(b, ph0[0] + 1, ph0[1]); hold(b, 3)
nn = []
put(b, *ph0)
nn = notes_during(10)
ok(880 in nn, 'taking a job: a bleep (%s)' % nn)
m[S['jstate']] = 2; m[S['jx']] = v(b, 'ptx'); m[S['jy']] = v(b, 'pty'); m[S['job']] = 1
nn = notes_during(30)
print('    job done notes', nn)
ok(nn[:4] == [523, 658, 786, 1050] or nn[:4] == [392, 523, 658, 786], 'job done: C E G C (or the promotion fanfare)')
# busted
m[S['wanted']] = 1
import gendata87
for i in range(1, 24):
    if m[S['OTYPE'] + i] == 0:
        slot = i; break
for k, val in (('OTYPE', 5), ('OXH', v(b, 'pxh') + 1), ('OXL', 0x80), ('OYH', v(b, 'pyh')), ('OYL', 0x80), ('OH', 8), ('ODMG', 0), ('ODRAWN', 0)):
    m[S[k] + slot] = val
m[SB['bustt']] = 74
nn = notes_during(40)
print('    busted notes', nn)
ok(any(k < 200 for k in nn) and 'BUSTED' in panel(b, 1), 'BUSTED: going down')
# a phone ringing nearby
m[S['jstate']] = 0
m[S['phonejob'] + 1] = 0
p1 = D.PHONES[1]
put(b, p1[0] + 3, p1[1]); hold(b, 5)
nn = notes_during(90)
ok(any(800 < k < 840 for k in nn) and any(670 < k < 700 for k in nn), 'a phone with work rings (%s)' % nn[:6])
# S turns it all off
t87.KEY['S'] = 82
t87.hold(b, 4, 'S'); hold(b, 3)
c = now()
ok(all(a == 15 for a in c.att), 'S: sound off')
put(b, 29, 14, car=True); hold(b, 10)
ok(all(a == 15 for a in now().att), 'and it stays off')
t87.hold(b, 4, 'S'); hold(b, 3)
t87.hold(b, 6, ':')
ok(now().att[0] < 15, 'S again: back on')
print('    bytes to the chip:', len(b.snd_log), 'in', len(b.vs_times), 'TV frames')

# --- a WAV preview of the whole run
def wav(path, log, t_end):
    rate = 22050
    n = int(t_end / CLOCK * rate)
    out = bytearray(); c = Chip(); i = 0
    phase = [0.0, 0.0, 0.0]; lfsr = 0x4000; nph = 0.0; nbit = 0
    vol = [10 ** (-a * 2 / 20) if a < 15 else 0 for a in range(16)]
    for k in range(n):
        t = k / rate * CLOCK
        while i < len(log) and log[i][0] <= t:
            c.write(log[i][1]); i += 1
        sm = 0.0
        for ch in range(3):
            f = 125000 / max(c.per[ch], 1)
            phase[ch] = (phase[ch] + f / rate) % 1.0
            sm += (1 if phase[ch] < 0.5 else -1) * vol[c.att[ch]]
        rate_n = [125000 / 16, 125000 / 32, 125000 / 64, 125000 / max(c.per[2], 1)][c.noise & 3]
        nph += rate_n / rate
        while nph >= 1:
            nph -= 1
            fb = ((lfsr ^ (lfsr >> 1)) & 1) if c.noise & 4 else (lfsr & 1)
            nbit = lfsr & 1
            lfsr = (lfsr >> 1) | (fb << 14)
        sm += (1 if nbit else -1) * vol[c.att[3]]
        out += struct.pack('<h', int(max(-1, min(1, sm / 4)) * 30000))
    with open(path, 'wb') as fh:
        fh.write(b'RIFF' + struct.pack('<I', 36 + len(out)) + b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 1, 1, rate, rate * 2, 2, 16) + b'data' + struct.pack('<I', len(out)) + out)
if len(sys.argv) > 1:
    t0 = b.snd_log[0][0]
    wav(sys.argv[1], [(cy - t0, v) for cy, v in b.snd_log], b.cycles - t0)
    print('    wrote', sys.argv[1])
print('FAILS:', fails)
