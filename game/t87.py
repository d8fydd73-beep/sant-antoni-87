import os
"""Test harness for the GTA87 ROM."""
import sys
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../gta')
import beeb
from beeb import Beeb, Halt
from asm import Assembler
import gen_data as G
import preview87 as P

BANK = 4
BANKB = 5
BANKC = 6
BANKD = 14
BANKE = 8
def font_init(b):
    for ch in range(32, 127):
        for r in range(8):
            bits = 0
            for x in range(8):
                if beeb.FONT[ch][r][x]: bits |= 0x80 >> x
            b.m[0xC000 + (ch - 32) * 8 + r] = bits

def make():
    a = Assembler().assemble_file('gta87.6502')
    rom = open('out/VICE87.rom', 'rb').read()
    b = Beeb()
    font_init(b)
    b.roms[BANK] = rom
    b.roms[BANKB] = open('out/VICE87B.rom', 'rb').read()
    b.roms[BANKC] = open('out/VICE87C.rom', 'rb').read()
    b.roms[BANKD] = open('out/VICE87D.rom', 'rb').read()      # Sant Antoni: the vehicle bank
    b.roms[BANKE] = open('out/VICE87E.rom', 'rb').read()      # test 30: the story bank
    for k, bank in enumerate((7, 12, 13)):               # Sant Antoni: the map banks
        b.roms[bank] = open('out/VICE87%s.rom' % 'MNOP'[k], 'rb').read()
    basic = bytearray(16384); basic[6] = 0x60; basic[9:14] = b'BASIC'
    b.roms[15] = bytes(basic)
    b.m[0x8000:0xC000] = rom
    b.m[0x2A1 + BANK] = rom[6]; b.m[0x2A1 + 15] = 0x60
    b.m[0xF4] = BANK
    import random as _r, os as _o; _r.seed(int(_o.environ.get('SEED', 87)))
    for _a in range(0xE00, 0x1700): b.m[_a] = _r.randint(0, 255)   # RAM is random at power-on
    if _o.environ.get("RNDALL"):
        for _a in list(range(0x400, 0xE00)) + list(range(0x1700, 0x3000)): b.m[_a] = _r.randint(0, 255)
    global NY
    NY = a.syms.get('NORTHY', 0)
    b.S = oldsyms(a.syms)
    oldgd()
    b.SB = oldsyms(Assembler().assemble_file('bankb.6502').syms)
    b.SC = oldsyms(Assembler().assemble_file('bankc.6502').syms)
    return b

def service(b, a, text):
    """call the ROM's service entry as the MOS would; returns A"""
    cmd = 0x0D40
    for i, ch in enumerate(text.encode() + b'\r'): b.m[cmd + i] = ch
    b.m[0xF2] = cmd & 255; b.m[0xF3] = cmd >> 8
    b.a = a; b.x = BANK; b.y = 0; b.sp = 0xF0
    ret = 0x0D3F                       # an RTS-trap: a BRK we can spot
    b.m[0x0D3F] = 0x00
    b.push((ret - 1) >> 8); b.push((ret - 1) & 255)
    b.pc = 0x8003
    try:
        b.run(max_cycles=200000)
    except Halt as h:
        return str(h)
    return None

KEY = {'Z': 98, 'X': 67, ':': 73, '/': 105, 'RET': 74, 'M': 102, 'P': 56,
       'SPC': 99, 'F0': 33, 'F1': 114, 'F2': 115, 'F3': 116, 'F4': 21, 'F5': 117, 'F6': 118, 'F9': 120, 'SHIFT': 1, 'F7': 23}
UNLOCK_JOBCARS = False      # (older tests: job cars unlocked, as before 0.15)
def hold(b, f, *k):
    """hold keys for f vsyncs, then finish the game frame in progress"""
    if UNLOCK_JOBCARS and b.m[b.S['jcar']] < 24: b.m[b.S['OLOCK'] + b.m[b.S['jcar']]] = 0
    b.keys = set(KEY[q] for q in k)
    b.run(until_vsync=b.vsync + f, max_cycles=(f + 4) * 300000, stop_pc=b.S['waitframe'])

# The north (8 Dec) put NORTHY rows above the town.  The tests were written in
# the town's own rows, so the harness keeps them there: MARGIN (memory row =
# test row + MARGIN) takes in NORTHY, the y positions of places are given in
# those rows, and v() gives the arrow's and other rows the same way.  The new
# north is at negative rows.  (tsa.py's screen check works in the map's own
# rows: tile_raw.)
import json as _json, os as _os
try: NY = _json.load(open(_os.environ.get('SAMAP', 'tiles_town.json'))).get('north', 0)
except Exception: NY = 0
YSYMS = ('STARTY', 'BARY', 'CSY0', 'CSY1', 'PSY0', 'PSY1', 'BSY0', 'BSY1', 'MEETY', 'NEUSY', 'SEAY', 'HARBOURY',
         'HFISHY', 'CALAY', 'MARINAY', 'SHIPY', 'CRUSHY', 'OKY', 'BUSY', 'PEPY', 'EDGEY', 'BRAWLY', 'RIVALY')
YVARS = ('jy', 'pty', 'erry', 'epy', 'pavy')
def oldsyms(s):
    if not NY or 'MARGIN' not in s: return s
    d = dict(s); d['MARGIN'] = s['MARGIN'] + NY
    for k in YSYMS:
        if k in d: d[k] = s[k] - NY
    return d
def oldgd():
    """gendata87's places and so on in the tests' rows (once)"""
    import gendata87 as GD
    if not NY or getattr(GD, '_shifted', False): return
    GD._shifted = True
    sh = lambda p: (p[0], p[1] - NY)
    GD.PLACES = [(n, sh(p)) for n, p in GD.PLACES]
    for n in ('PHONES', 'GARAGES', 'ATMS', 'LOCKUPS', 'CRUSHERS', 'KERBS'):
        setattr(GD, n, [sh(p) for p in getattr(GD, n)])
    sat, dist = GD.satile, GD.dist
    GD.satile = lambda x, y: sat(x, y + NY)
    GD.dist = lambda a, b_: dist((a[0], a[1] + NY), (b_[0], b_[1] + NY))
def v(b, n):
    x = b.m[b.S[n]]
    return x - NY if n in YVARS else x

SKIP_OPENING = True         # (older tests: the bag already sold, the phones open)
def title_space(b):
    """(33.24) the title screen waits for SPACE: press it and let go"""
    b.keys = {KEY['SPC']}; b.run(until_vsync=b.vsync + 6, max_cycles=8 * 400000)
    b.keys = set(); b.run(until_vsync=b.vsync + 6, max_cycles=8 * 400000)

def start():
    b = make()
    if os.environ.get('PWATCH'):
        # (test 33) a panel character put past the end of row 1 (pch's X >= 40):
        # it lands on row 0's colours - log who
        orig = b.wr
        def wr(a, val, orig=orig, b=b):
            if 0x0F68 <= a < 0x0FB8 and b.x >= 40 and 'pch' in b.SB and b.SB['pch'] <= b.pc < b.SB['pch'] + 24:
                import sys
                sys.stderr.write('PWATCH write %04X=%02X pc=%04X bank=%d x=%d ptx=%d pty=%d msgp=%02X%02X stack=%s\n' % (a, val, b.pc, getattr(b, 'cur_bank', -1), b.x, b.m[b.S['ptx']], b.m[b.S['pty']], b.m[0x85], b.m[0x84], ' '.join('%02X' % b.m[0x100 + ((b.sp + i) & 255)] for i in range(1, 13))))
            orig(a, val)
        b.wr = wr
    r = service(b, 4, 'VICE87')
    # service ends by entering the language: run on into the game
    b.run(until_vsync=b.vsync + 60, max_cycles=60 * 400000)
    if 'titled' in b.S and not os.environ.get('KEEPTITLE'):
        title_space(b)               # (33.24) past the title screen
    if not os.environ.get('KEEPTITLE'):
        hold(b, 2)
    if SKIP_OPENING and 'story' in b.S:
        b.m[b.S['story']] = 2
        if 'trust' in b.SC: b.m[b.SC['trust']] = 60; b.m[b.SC['gmet']] = 1
    return b, r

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
    for r in range(31):
        for c in range(80):
            wx, wy = cx0 + c, cy0 + r
            if any(bx <= wx < bx + 4 and by // 8 <= wy <= (by + 15) // 8 for bx, by in boxes):
                continue
            tx_, ty_ = wx // 4 - 1, wy // 2 - 4
            t = P.tile(tx_, ty_) if (0 <= tx_ < 80 and 0 <= ty_ < 60) else 8
            data = G.tile_bytes(G.TILES[t])
            want = data[(wy % 2) * 32 + (wx % 4) * 8:(wy % 2) * 32 + (wx % 4) * 8 + 8]
            ad = start_ + r * 640 + c * 8
            if ad >= 0x8000: ad -= 0x5000
            if list(m[ad:ad + 8]) != want: bad += 1
    return bad

def panel_text(b, row):
    """read the panel back by matching glyphs"""
    out = ''
    for col in range(20):
        base = 0x1980 + row * 640 + col * 32
        best = '?'
        for ch in range(32, 127):
            ok = True
            for r in range(8):
                bits = b.m[0xC000 + (ch - 32) * 8 + r]
                for k in range(4):
                    want = (0x0A if bits & (0x80 >> (k * 2)) else 0) | (0x05 if bits & (0x40 >> (k * 2)) else 0)
                    if b.m[base + k * 8 + r] != want: ok = False; break
                if not ok: break
            if ok: best = chr(ch); break
        out += best
    return out

def tv_picture(b, path, scale=3):
    """picture of the last complete TV frame, rebuilt from the CRTC writes"""
    from crtc import simulate
    from PIL import Image
    from beeb import PAL
    DEF = {1: 80, 4: 38, 5: 0, 6: 32, 7: 34, 8: 0, 9: 7, 12: 6, 13: 0}
    t0 = b.vs_times[-3]
    r = [0] * 32
    for k, val in DEF.items(): r[k] = val
    for (c, reg, val) in b.crtc_log:
        if c < t0: r[reg] = val
    out = simulate(b, t0, 312, r, b.S.get('VSROW', 4), 0x1700 // 8)
    im = Image.new('RGB', (160, 270), (30, 30, 30))
    for (L, a, vs) in out:
        y = L - 40
        if a is None or not (0 <= y < 270): continue
        for c in range(80):
            ad = a + c * 8
            if ad >= 0x8000: ad -= 0x5000
            l, rr = Beeb.pix(b.m[ad])
            for k, col in enumerate((l, rr)):
                p = b.pal[col]
                if p >= 8: p &= 7
                im.putpixel((c * 2 + k, y), PAL[p])
    im.resize((160 * scale * 2, 270 * scale), Image.NEAREST).save(path)

_orig_make = make
def make():
    b = _orig_make()
    b.vs_times = []
    o = b.vsync_irq
    def vi():
        b.vs_times.append(b.cycles); o()
    b.vsync_irq = vi
    return b

def check_sprites(b):
    """every object's non-transparent pixels are on screen where they should be
    (cars under the player's box are skipped). Returns count of wrong bytes."""
    S = b.S; m = b.m
    cx0 = v(b, 'camxl') + 256 * v(b, 'camxh'); cy0 = v(b, 'camy') + (256 * m[S['camyh']] if 'camyh' in S else 0)
    start_ = 0x3000 + ((cy0 % 32) * 640 + cx0 * 8) % 20480   # the window as drawn (camx, camy)
    def box(i):
        x = m[S['OXL'] + i] + 256 * m[S['OXH'] + i]; y = m[S['OYL'] + i] + 256 * m[S['OYH'] + i]
        return x // 64 - 2, y // 16 - 8
    pbx, pby = box(0)
    if m[S['ODRAWN']]:                       # where the player was actually drawn
        pbx = m[S['ODBXL']] + 256 * m[S['ODBXH']]; pby = m[S['ODPYL']] + 256 * m[S['ODPYH']]
        if pbx > 32767: pbx -= 65536
    bad = 0
    memA = bytearray(m[:0x8000]) + bytearray(b.roms[BANK])
    for i in range(24):
        t = m[S['OTYPE'] + i]
        if not t: continue
        bx, by = box(i)
        if t >= 4:
            # people, police, traffic: check the picture as it was drawn (they may
            # have moved since, at the end of the frame)
            if not m[S['ODRAWN'] + i] or m[S['ONEED'] + i]: continue
            bx = m[S['ODBXL'] + i] + 256 * m[S['ODBXH'] + i]; by = m[S['ODPYL'] + i] + 256 * m[S['ODPYH'] + i]
            if bx > 32767: bx -= 65536
            if by > 32767: by -= 65536
        if i and abs(bx - pbx) < 4 and abs(by - pby) < 16: continue
        af = m[S['altf']] if 'altf' in S else 0
        if t >= 4 and m[S['ONEED'] + i]: continue          # painted over by strips: redrawn next picture
        def dbox(j):
            if m[S['OTYPE'] + j] >= 4 and m[S['ODRAWN'] + j]:
                x = m[S['ODBXL'] + j] + 256 * m[S['ODBXH'] + j]; y = m[S['ODPYL'] + j] + 256 * m[S['ODPYH'] + j]
                return (x - 65536 if x > 32767 else x), (y - 65536 if y > 32767 else y)
            return box(j)
        if any(j != i and m[S['OTYPE'] + j] and abs(dbox(j)[0] - bx) < 5 and abs(dbox(j)[1] - by) < 20 for j in range(1, 24)): continue
        h = m[S['OH'] + i]
        mem = memA                                # (bank A's pictures, whichever bank is paged in just now)
        if t >= 4:
            spr = m[S['ODSRC'] + i] + 256 * m[S['ODSRCH'] + i]
            if 0x4000 <= spr < 0x8000:            # kept in bank B
                mem = bytearray(0x8000) + bytearray(b.roms[BANKB]); spr += 0x4000
            elif 0xC000 <= spr < 0xE000:          # kept in bank D, the vehicle bank (Sant Antoni)
                mem = bytearray(0x8000) + bytearray(b.roms[BANKD]); spr -= 0x4000
            elif spr >= 0xE000:                   # kept in bank C
                mem = bytearray(0x8000) + bytearray(b.roms[BANKC]); spr -= 0x4000
        elif t == 6:
            spr = 0x1100 + ((h & 14) | m[S['OFRM'] + i]) * 64
        elif t in (2, 4, 8, 11):
            spr = S['manspr'] + ((h & 14) + m[S['OFRM'] + i]) * 64
        elif m[S['OCOL'] + i] >= 10:                     # the tractor and the rest: bank D, the vehicle bank
            mem = bytearray(0x8000) + bytearray(b.roms[BANKD]); spr = S['DGFX'] + (m[S['OCOL'] + i] - 10) * 1024 + h * 64
        elif 6 <= m[S['OCOL'] + i] <= 9:                 # ambulance, motorbike, lorry, trailer: bank C
            mem = bytearray(0x8000) + bytearray(b.roms[BANKC]); spr = S['CGFX'] + (m[S['OCOL'] + i] - 6) * 1024 + h * 64
        elif m[S['OCOL'] + i] == 5:                      # the taxi: bank B
            mem = bytearray(0x8000) + bytearray(b.roms[BANKB]); spr = 0xBC00 + h * 64
        else:
            spr = S['carspr'] + m[S['OCOL'] + i] * 1024 + h * 64
        for r in range(16):
            for k in range(4):
                d = mem[spr + r * 4 + k]
                if not d: continue
                wx, wy = bx + k, by + r
                if not (cx0 <= wx < cx0 + 80 and cy0 * 8 <= wy < cy0 * 8 + 248): continue
                if t >= 4 and not (cx0 + 6 <= wx < cx0 + 74 and cy0 * 8 + 12 <= wy < cy0 * 8 + 236): continue   # (new strips can cover a mover at the edge until its turn)
                ad = start_ + ((wy >> 3) - cy0) * 640 + (wx - cx0) * 8 + (wy & 7)
                while ad >= 0x8000: ad -= 0x5000
                mask = m[S['masktab'] + d] if False else None
                sc = m[ad]
                # the sprite's own pixels must be there
                keep = 0
                if d & 0xAA: keep |= 0xAA
                if d & 0x55: keep |= 0x55
                if sc & keep != d:
                    bad += 1
                    if getattr(b, 'verbose', False): print('   obj', i, 'type', t, 'row', r, 'byte', k, 'world', (wx, wy), 'cam', (cx0, cy0), 'onscreen at line', wy - cy0 * 8, 'col', wx - cx0)
    return bad

oldgd()          # (at import: tests take gendata87's places before start)
