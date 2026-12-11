"""Vice87 0.10: a sound demo (WAV) - drive, crash, siren, phone, jingles.  Records every byte sent to the SN76489 (through the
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

t_start = b.cycles
def mark(): return b.cycles
# 1. drive along, speeding up then braking (engine)
put(b, 10, 42, car=True); m[S['ph']] = 0; hold(b, 5)
t0 = mark()
t87.hold(b, 80, ':'); t87.hold(b, 40, '/'); hold(b, 15)
# 2. a crash
m[S['pdmg']] = v(b, 'pdmg') + 4; hold(b, 20)
# 3. a skid: fast and turning
t87.hold(b, 40, ':'); t87.hold(b, 20, ':', 'Z')
# 4. the police after you: siren
m[S['wanted']] = 2
for i in range(1, 24):
    if m[S['OTYPE'] + i] == 0 and m[S['ODRAWN'] + i] == 0:
        slot = i; break
for k, val in (('OTYPE', 5), ('OCOL', 3), ('OXH', v(b, 'pxh') + 6), ('OXL', 0x80), ('OYH', v(b, 'pyh')), ('OYL', 0x80), ('OH', 8), ('ODMG', 0), ('ODRAWN', 0), ('OSPD', 0)):
    m[S[k] + slot] = val
m[SB['OLINK'] + slot] = 0xFF
m[S['mode']] = 1; m[S['ps']] = 0
for i in range(110): m[SB['wantedt']] = 0; m[SB['bustt']] = 0; m[SB['bust2']] = 0; hold(b, 1)
m[S['wanted']] = 0
for i in range(1, 24):
    if m[S['OTYPE'] + i] in (5, 6): m[S['OTYPE'] + i] = 0
hold(b, 15)
# 5. a phone ringing (on foot near phone 1)
m[S['phonejob'] + 1] = 0
p1 = D.PHONES[1]; put(b, p1[0] + 3, p1[1]); hold(b, 100)
# 6. the jingles
put(b, 50, 9); hold(b, 10)
for sf in (5, 7, 1, 2, 3, 4, 6):
    m[SB['sfxp']] = 0
    # play tune sf straight from the table
    tab = SB['sfxtab'] + 2 * sf
    rom = b.roms[t87.BANKB]
    lo = rom[tab - 0x8000]; hi = rom[tab - 0x8000 + 1]
    m[SB['sfxp']] = lo; m[SB['sfxp'] + 1] = hi; m[SB['sfxt']] = 0
    hold(b, 45)
# 7. the bank alarm bell
m[S['jstate']] = 8; hold(b, 60); m[S['jstate']] = 0; hold(b, 10)
# the chip as it stood at t0, then everything after
c0 = Chip()
for cy, val in b.snd_log:
    if cy < t0: c0.write(val)
pre = []
for ch in range(3):
    pre += [0x80 | (ch << 5) | (c0.per[ch] & 15), (c0.per[ch] >> 4) & 63, 0x90 | (ch << 5) | c0.att[ch]]
pre += [0xE0 | c0.noise, 0xF0 | c0.att[3]]
log = [(0, val) for val in pre] + [(cy - t0, val) for cy, val in b.snd_log if cy >= t0]
wav(sys.argv[1], log, b.cycles - t0)
print('wrote', sys.argv[1], round((b.cycles - t0) / CLOCK, 1), 'seconds')
