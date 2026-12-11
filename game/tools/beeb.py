import os as _osacc
_ACC = _osacc.environ.get('BEEBACC') == '1'
_PXR = {'LDA','LDX','LDY','ADC','SBC','AND','ORA','EOR','CMP','BIT'}
"""Tiny BBC Micro model for testing machine-code games.

A full documented 6502 core, plus stubs for OSWRCH (MODE 2 text drawn into
screen memory with an approximate font), OSBYTE 19/129/128/others, OSWORD 7.
Frame timing: each OSBYTE 19 waits for the next 50 Hz vsync (40,000 cycles).
"""
from PIL import Image, ImageDraw, ImageFont

C = [7,6,0,0,0,3,5,0,3,2,2,0,0,4,6,0, 2,5,0,0,0,4,6,0,2,4,0,0,0,4,7,0,
     6,6,0,0,3,3,5,0,4,2,2,0,4,4,6,0, 2,5,0,0,0,4,6,0,2,4,0,0,0,4,7,0,
     6,6,0,0,0,3,5,0,3,2,2,0,3,4,6,0, 2,5,0,0,0,4,6,0,2,4,0,0,0,4,7,0,
     6,6,0,0,0,3,5,0,4,2,2,0,5,4,6,0, 2,5,0,0,0,4,6,0,2,4,0,0,0,4,7,0,
     2,6,0,0,3,3,3,0,2,2,2,0,4,4,4,0, 2,6,0,0,4,4,4,0,2,5,2,0,0,5,0,0,
     2,6,2,0,3,3,3,0,2,2,2,0,4,4,4,0, 2,5,0,0,4,4,4,0,2,4,2,0,4,4,4,0,
     2,6,0,0,3,3,5,0,2,2,2,0,4,4,6,0, 2,5,0,0,0,4,6,0,2,4,0,0,0,4,7,0,
     2,6,0,0,3,3,5,0,2,2,2,0,4,4,6,0, 2,5,0,0,0,4,6,0,2,4,0,0,0,4,7,0]

PAL = [(0,0,0),(255,0,0),(0,255,0),(255,255,0),(0,0,255),(255,0,255),(0,255,255),(255,255,255)]

def _font():
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 9)
    glyphs = {}
    for ch in range(32, 127):
        im = Image.new('L', (8, 8), 0)
        d = ImageDraw.Draw(im)
        d.text((0, -2), chr(ch), fill=255, font=f)
        glyphs[ch] = [[1 if im.getpixel((x, y)) > 110 else 0 for x in range(8)] for y in range(8)]
    return glyphs

FONT = None

class Halt(Exception):
    pass

class Beeb:
    def __init__(self):
        global FONT
        if FONT is None:
            FONT = _font()
        self.m = bytearray(65536)
        self.a = self.x = self.y = 0
        self.sp = 0xFF
        self.pc = 0
        self.c = self.z = self.i = self.d = self.v = self.n = 0
        self.cycles = 0
        self.vsync = 0          # 50 Hz frames elapsed
        self.last_vs_cycles = 0
        self.keys = set()       # INKEY numbers (positive, e.g. 98 for Z) held
        self.typed = []
        self.sounds = []
        self.frame_cycles = []  # cycles used between vsync waits
        self.vdu_q = []
        self.vdu_need = 0
        self.tx = self.ty = 0
        self.fg, self.bg = 7, 0
        self.pal = list(range(16))
        self.adval = [0x8000] * 5
        self.fire = 0
        self.on_vsync = None
        self.next_vs = 39936
        self.crtc = [0] * 32
        self.crtc[12] = 0x06
        self.crtc_sel = 0
        self.crtc_log = []
        self.t1_latch = 0
        self.t1_due = None
        self.uier = 0
        self.irq_count = 0
        self.event_on = False
        self.work = []          # cycles of work per game frame (set by tests)
        self.roms = {}
        self.swram = {}          # bank -> bytearray, for sideways RAM
        self.cur_bank = None
        self.files = {}          # tape files for *LOAD: name -> bytes
        self.enter_lang = None
        self.rom_writes = 0
        for a in (0xFFEE, 0xFFE3, 0xFFE7, 0xFFF4, 0xFFF1, 0xFFF7, 0xFFB9):
            self.m[a] = 0x60

    # ---- memory ----
    def load(self, addr, data):
        self.m[addr:addr + len(data)] = data

    # ---- flags ----
    def getp(self):
        return (self.n << 7) | (self.v << 6) | 0x20 | (self.d << 3) | (self.i << 2) | (self.z << 1) | self.c

    def setp(self, p):
        self.n = (p >> 7) & 1; self.v = (p >> 6) & 1; self.d = (p >> 3) & 1
        self.i = (p >> 2) & 1; self.z = (p >> 1) & 1; self.c = p & 1

    def push(self, v):
        self.m[0x100 + self.sp] = v & 255; self.sp = (self.sp - 1) & 255

    def pull(self):
        self.sp = (self.sp + 1) & 255; return self.m[0x100 + self.sp]

    # ---- OS ----
    def os_trap(self, pc):
        if pc in (0xFFEE, 0xFFE3):
            if pc == 0xFFE3 and self.a == 13:
                self.vdu(10)
            self.vdu(self.a)
        elif pc == 0xFFE7:
            self.vdu(10); self.vdu(13)
        elif pc == 0xFFF4:
            self.osbyte()
        elif pc == 0xFFF1:
            if self.a == 7:
                blk = self.x | (self.y << 8)
                w = [self.m[blk + k] | (self.m[blk + k + 1] << 8) for k in (0, 2, 4, 6)]
                self.sounds.append((self.vsync, w))
        elif pc == 0xFFF7:      # OSCLI: only *LOAD name hexaddr
            p = self.x | (self.y << 8); s = ''
            while self.m[p] != 13: s += chr(self.m[p]); p += 1
            w = s.split()
            if w[0].upper() == 'LOAD':
                data = self.files[w[1]]
                ad = int(w[2], 16)
                self.m[ad:ad + len(data)] = data
                self.loaded = (w[1], ad, len(data))
        elif pc == 0xFFB9:      # OSRDRM: byte at (&F6) in ROM Y
            ad = self.m[0xF6] | (self.m[0xF7] << 8)
            rom = self.roms.get(self.y)
            self.a = rom[ad - 0x8000] if rom and 0x8000 <= ad < 0xC000 else 0

    def osbyte(self):
        a = self.a
        if a == 19:
            # wait for the next vsync
            self.cycles = self.next_vs
        elif a == 14:
            if self.x == 4: self.event_on = True
        elif a == 129:
            if self.y == 0xFF and self.x >= 128:
                k = 256 - self.x
                p = 0xFF if k in self.keys else 0
                self.x = self.y = p
            else:
                if self.typed:
                    self.x = self.typed.pop(0); self.y = 0; self.c = 0
                else:
                    self.y = 0xFF; self.c = 1
        elif a == 121 and self.x < 128:
            # keyboard scan from internal key X up: the lowest held, or &FF
            held = sorted(k - 1 for k in self.keys if k - 1 >= self.x)
            self.x = held[0] if held else 0xFF
        elif a == 128:
            ch = self.x
            if ch == 0:
                self.x = self.fire
            elif 1 <= ch <= 4:
                v = self.adval[ch]
                self.x = v & 255; self.y = v >> 8
        elif a == 142:
            self.enter_lang = self.x
        elif a == 135:
            self.x = 0; self.y = 2

    def vdu(self, ch):
        if self.vdu_need:
            self.vdu_q.append(ch)
            self.vdu_need -= 1
            if self.vdu_need == 0:
                self.vdu_exec()
            return
        need = {1:1, 17:1, 18:2, 19:5, 22:1, 23:9, 24:8, 25:5, 28:4, 29:4, 31:2}.get(ch, 0)
        if need:
            self.vdu_q = [ch]; self.vdu_need = need; return
        if ch == 12:
            for a in range(0x3000, 0x8000): self.m[a] = 0
            self.tx = self.ty = 0
        elif ch == 13:
            self.tx = 0
        elif ch == 10:
            self.ty = min(31, self.ty + 1)
        elif ch == 30:
            self.tx = self.ty = 0
        elif ch == 8:
            self.tx = max(0, self.tx - 1)
        elif ch == 9:
            self.tx += 1
        elif 32 <= ch < 127:
            self.putchar(ch)
            self.tx += 1
            if self.tx >= 20:
                self.tx = 0; self.ty = min(31, self.ty + 1)

    def vdu_exec(self):
        q = self.vdu_q
        c = q[0]
        if c == 22:
            for a in range(0x3000, 0x8000): self.m[a] = 0
            self.tx = self.ty = 0; self.fg, self.bg = 7, 0
            self.pal = list(range(16))
            self.crtc[12] = 6; self.crtc[13] = 0
        elif c == 31:
            self.tx, self.ty = q[1], q[2]
        elif c == 17:
            if q[1] & 128: self.bg = q[1] & 15
            else: self.fg = q[1] & 15
        elif c == 19:
            self.pal[q[1] & 15] = q[2] & 15

    def putchar(self, ch):
        if not (0 <= self.tx < 20 and 0 <= self.ty < 32):
            return
        base = 0x3000 + self.ty * 640 + self.tx * 32
        g = FONT[ch]
        for row in range(8):
            for bx in range(4):
                b = 0
                for half in range(2):
                    col = self.fg if g[row][bx * 2 + half] else self.bg
                    bits = 0
                    for k in range(4):
                        if col & (1 << k):
                            bits |= 1 << (k * 2 + (1 - half))
                    b |= bits
                self.m[base + bx * 8 + row] = b

    # ---- screen ----
    @staticmethod
    def pix(b):
        l = ((b >> 1) & 1) | ((b >> 2) & 2) | ((b >> 3) & 4) | ((b >> 4) & 8)
        r = (b & 1) | ((b >> 1) & 2) | ((b >> 2) & 4) | ((b >> 3) & 8)
        return l, r

    def screenshot(self, path, scale=3):
        im = Image.new('RGB', (160, 256))
        px = im.load()
        flash = (self.vsync // 25) & 1
        start = ((self.crtc[12] << 8) | self.crtc[13]) * 8
        for cy in range(32):
            for cx in range(20):
                for bx in range(4):
                    for row in range(8):
                        a = start + cy * 640 + (cx * 4 + bx) * 8 + row
                        if a >= 0x8000: a -= 0x5000
                        l, r = self.pix(self.m[a])
                        for k, lc in enumerate((l, r)):
                            p = self.pal[lc]
                            if p >= 8:
                                p = (p & 7) ^ (7 if flash else 0)
                            px[cx * 8 + bx * 2 + k, cy * 8 + row] = PAL[p & 7]
        im = im.resize((160 * scale * 2, 256 * scale), Image.NEAREST)
        im.save(path)

    def vsync_irq(self):
        self.vsync += 1
        if self.on_vsync:
            self.on_vsync(self)
        if self.event_on:
            # call the EVNTV handler like the MOS does (A = 4)
            ev = self.m[0x220] | (self.m[0x221] << 8)
            sv = (self.a, self.x, self.y, self.getp(), self.pc, self.sp)
            self.a = 4
            self.push(0xFF); self.push(0xFE)       # return to &FFFF -> trap
            self.pc = ev
            m = self.m
            while self.pc != 0xFFFF:
                self.step(m[self.pc])
            self.a, self.x, self.y, p, self.pc, self.sp = sv
            self.setp(p)

    def user_irq(self):
        # MOS: save A in &FC, unrecognised interrupt -> IRQ2V
        self.irq_count += 1
        self.push(self.pc >> 8); self.push(self.pc & 255); self.push(self.getp() & 0xEF)
        self.i = 1
        self.m[0xFC] = self.a
        self.m[0xFE6D] = 0xC0
        self.pc = self.m[0x206] | (self.m[0x207] << 8)
        self.cycles += 60
        depth = self.sp
        m = self.m
        while True:
            op = m[self.pc]
            if op == 0x40 and self.sp == depth:      # its RTI
                self.step(op); break
            self.step(op)
        self.m[0xFE6D] = 0

    # ---- CPU ----
    def run(self, until_vsync=None, max_cycles=None, stop_pc=None):
        m = self.m
        start = self.cycles
        while True:
            if until_vsync is not None and self.vsync >= until_vsync:
                if stop_pc is None or self.pc == stop_pc:
                    return
            if max_cycles is not None and self.cycles - start > max_cycles:
                raise Halt('cycle limit at &%04X' % self.pc)
            if self.cycles >= self.next_vs:
                self.next_vs += 39936
                self.vsync_irq()
            if self.t1_due is not None and self.cycles >= self.t1_due and not self.i and (self.uier & 0x40):
                self.t1_due = None
                self.user_irq()
            pc = self.pc
            if pc >= 0xFF00:
                self.os_trap(pc)
                if self.enter_lang is not None:
                    bank = self.enter_lang; self.enter_lang = None
                    if bank not in self.roms or self.roms[bank][6] & 0x40 == 0:
                        raise Halt('OSBYTE 142 to bank %d' % bank)
                    self.lang_bank = bank
                    if self.roms[bank][9:15] != bytes(b'VICE87'):
                        raise Halt('entered language in bank %d' % bank)
                    self.m[0xF4] = bank
                    self.sp = 0xFF; self.a = 1; self.pc = 0x8000
                    continue
                lo = self.pull(); hi = self.pull()
                self.pc = ((hi << 8) | lo) + 1
                self.cycles += 40
                continue
            op = m[pc]
            self.step(op)

    def step(self, op):
        m = self.m
        pc = self.pc
        def rd16(a):
            return m[a] | (m[(a + 1) & 0xFFFF] << 8)
        mode = MODE[op]
        if mode == 'imp' or mode == 'acc':
            addr = None; self.pc = pc + 1
        elif mode == 'imm':
            addr = pc + 1; self.pc = pc + 2
        elif mode == 'zp':
            addr = m[pc + 1]; self.pc = pc + 2
        elif mode == 'zpx':
            addr = (m[pc + 1] + self.x) & 255; self.pc = pc + 2
        elif mode == 'zpy':
            addr = (m[pc + 1] + self.y) & 255; self.pc = pc + 2
        elif mode == 'abs':
            addr = rd16(pc + 1); self.pc = pc + 3
        elif mode == 'absx':
            addr = (rd16(pc + 1) + self.x) & 0xFFFF; self.pc = pc + 3
        elif mode == 'absy':
            addr = (rd16(pc + 1) + self.y) & 0xFFFF; self.pc = pc + 3
        elif mode == 'ind':
            p = rd16(pc + 1)
            addr = m[p] | (m[(p & 0xFF00) | ((p + 1) & 255)] << 8); self.pc = pc + 3
        elif mode == 'indx':
            z = (m[pc + 1] + self.x) & 255
            addr = m[z] | (m[(z + 1) & 255] << 8); self.pc = pc + 2
        elif mode == 'indy':
            z = m[pc + 1]
            addr = ((m[z] | (m[(z + 1) & 255] << 8)) + self.y) & 0xFFFF; self.pc = pc + 2
        elif mode == 'rel':
            d = m[pc + 1]; addr = (pc + 2 + (d - 256 if d > 127 else d)) & 0xFFFF; self.pc = pc + 2
        else:
            raise Halt('bad opcode &%02X at &%04X' % (op, pc))
        self.cycles += CYC[op]
        mn = MN[op]
        if _ACC:     # (closer to the real machine: page crossings, 1MHz bus)
            if mode in ('absx', 'absy', 'indy') and mn in _PXR:
                base = (addr - (self.x if mode == 'absx' else self.y)) & 0xFFFF
                if (base ^ addr) & 0xFF00: self.cycles += 1
            elif mode == 'rel' and (addr ^ self.pc) & 0xFF00:
                self.cycles += 1          # (taken: br adds its own 1)
            if addr is not None and (0xFC00 <= addr < 0xFE20 or 0xFE40 <= addr < 0xFE80):
                self.cycles += 2
        if addr is not None and 0xFE00 <= addr < 0xFF00:
            pass
        f = getattr(self, 'op_' + mn)
        f(addr, mode)

    def nz(self, v):
        self.n = (v >> 7) & 1; self.z = 1 if v == 0 else 0
        return v

    def op_LDA(self, a, mo):
        if a in (0xFE68, 0xFE69) and getattr(self, 't2_start', None) is not None:
            c = (self.t2_latch - (self.cycles - self.t2_start) // 2) & 0xFFFF   # user VIA T2, 1 MHz
            self.a = self.nz(c & 255 if a == 0xFE68 else c >> 8)
            return
        self.a = self.nz(self.m[a])
    def op_LDX(self, a, mo): self.x = self.nz(self.m[a])
    def op_LDY(self, a, mo): self.y = self.nz(self.m[a])
    def page(self, bank):
        if self.cur_bank in self.swram:
            self.swram[self.cur_bank][:] = self.m[0x8000:0xC000]
        self.cur_bank = bank
        if bank in self.swram:
            self.m[0x8000:0xC000] = self.swram[bank]
        elif bank in self.roms:
            self.m[0x8000:0xC000] = self.roms[bank]
        else:
            self.m[0x8000:0xC000] = bytes([0xFF]) * 16384

    def wr(self, a, v):
        if a >= 0x8000 and a < 0xC000:
            if self.cur_bank in self.swram:
                self.m[a] = v & 255
                return
            self.rom_writes += 1
            if not hasattr(self, 'rw_log'): self.rw_log = {}
            k = (self.pc, self.cur_bank, a)
            self.rw_log[k] = self.rw_log.get(k, 0) + 1
            return
        if a == 0xFE30:
            self.page(v & 15)
        if a == 0xFE40 and (v & 0x0F) == 0:
            # System VIA addressable latch bit 0 low: the sound chip takes port A
            if not hasattr(self, 'snd_log'): self.snd_log = []
            self.snd_log.append((self.cycles, self.m[0xFE4F]))
        if a == 0xFE00:
            self.crtc_sel = v & 31
        elif a == 0xFE01:
            self.crtc[self.crtc_sel] = v & 255
            self.crtc_log.append((self.cycles, self.crtc_sel, v & 255))
        elif a == 0xFE64:
            self.t1_latch = (self.t1_latch & 0xFF00) | v
        elif a == 0xFE65:
            self.t1_latch = (self.t1_latch & 0xFF) | (v << 8)
            self.t1_due = self.cycles + 2 * (self.t1_latch + 2)
        elif a == 0xFE68:
            self.t2_latchlo = v
        elif a == 0xFE69:
            self.t2_latch = getattr(self, 't2_latchlo', 0) | (v << 8)
            self.t2_start = self.cycles
        elif a == 0xFE6E:
            if v & 0x80: self.uier |= v & 0x7F
            else: self.uier &= ~v & 0x7F
        self.m[a] = v & 255
    def op_STA(self, a, mo): self.wr(a, self.a)
    def op_STX(self, a, mo): self.wr(a, self.x)
    def op_STY(self, a, mo): self.wr(a, self.y)
    def op_TAX(self, a, mo): self.x = self.nz(self.a)
    def op_TAY(self, a, mo): self.y = self.nz(self.a)
    def op_TXA(self, a, mo): self.a = self.nz(self.x)
    def op_TYA(self, a, mo): self.a = self.nz(self.y)
    def op_TSX(self, a, mo): self.x = self.nz(self.sp)
    def op_TXS(self, a, mo): self.sp = self.x
    def op_PHA(self, a, mo): self.push(self.a)
    def op_PLA(self, a, mo): self.a = self.nz(self.pull())
    def op_PHP(self, a, mo): self.push(self.getp() | 0x10)
    def op_PLP(self, a, mo): self.setp(self.pull())
    def op_INX(self, a, mo): self.x = self.nz((self.x + 1) & 255)
    def op_INY(self, a, mo): self.y = self.nz((self.y + 1) & 255)
    def op_DEX(self, a, mo): self.x = self.nz((self.x - 1) & 255)
    def op_DEY(self, a, mo): self.y = self.nz((self.y - 1) & 255)
    def op_INC(self, a, mo): v = self.nz((self.m[a] + 1) & 255); self.wr(a, v)
    def op_DEC(self, a, mo): v = self.nz((self.m[a] - 1) & 255); self.wr(a, v)
    def op_AND(self, a, mo): self.a = self.nz(self.a & self.m[a])
    def op_ORA(self, a, mo): self.a = self.nz(self.a | self.m[a])
    def op_EOR(self, a, mo): self.a = self.nz(self.a ^ self.m[a])
    def op_ADC(self, a, mo):
        v = self.m[a]
        if self.d:
            raise Halt('decimal mode used at &%04X' % self.pc)
        r = self.a + v + self.c
        self.v = 1 if (~(self.a ^ v) & (self.a ^ r) & 0x80) else 0
        self.c = 1 if r > 255 else 0
        self.a = self.nz(r & 255)
    def op_SBC(self, a, mo):
        v = self.m[a] ^ 255
        r = self.a + v + self.c
        self.v = 1 if (~(self.a ^ v) & (self.a ^ r) & 0x80) else 0
        self.c = 1 if r > 255 else 0
        self.a = self.nz(r & 255)
    def cmp(self, r, v):
        t = (r - v) & 0x1FF
        self.c = 1 if r >= v else 0
        self.nz(t & 255)
    def op_CMP(self, a, mo): self.cmp(self.a, self.m[a])
    def op_CPX(self, a, mo): self.cmp(self.x, self.m[a])
    def op_CPY(self, a, mo): self.cmp(self.y, self.m[a])
    def op_BIT(self, a, mo):
        v = self.m[a]
        self.n = (v >> 7) & 1; self.v = (v >> 6) & 1; self.z = 1 if (v & self.a) == 0 else 0
    def shift(self, a, mo, f):
        v = self.a if mo == 'acc' else self.m[a]
        r = f(v)
        if mo == 'acc': self.a = r
        else: self.wr(a, r)
    def op_ASL(self, a, mo):
        def f(v):
            self.c = (v >> 7) & 1; return self.nz((v << 1) & 255)
        self.shift(a, mo, f)
    def op_LSR(self, a, mo):
        def f(v):
            self.c = v & 1; return self.nz(v >> 1)
        self.shift(a, mo, f)
    def op_ROL(self, a, mo):
        def f(v):
            c = self.c; self.c = (v >> 7) & 1; return self.nz(((v << 1) | c) & 255)
        self.shift(a, mo, f)
    def op_ROR(self, a, mo):
        def f(v):
            c = self.c; self.c = v & 1; return self.nz((v >> 1) | (c << 7))
        self.shift(a, mo, f)
    def op_JMP(self, a, mo): self.pc = a
    def op_JSR(self, a, mo):
        r = self.pc - 1
        self.push(r >> 8); self.push(r & 255); self.pc = a
    def op_RTS(self, a, mo):
        lo = self.pull(); hi = self.pull(); self.pc = ((hi << 8) | lo) + 1
    def op_RTI(self, a, mo):
        self.setp(self.pull()); lo = self.pull(); hi = self.pull(); self.pc = (hi << 8) | lo
    def op_BRK(self, a, mo): raise Halt('BRK at &%04X' % (self.pc - 1))
    def br(self, cond, a):
        if cond:
            self.pc = a; self.cycles += 1
        elif _ACC and (a ^ self.pc) & 0xFF00:
            self.cycles -= 1
    def op_BPL(self, a, mo): self.br(not self.n, a)
    def op_BMI(self, a, mo): self.br(self.n, a)
    def op_BVC(self, a, mo): self.br(not self.v, a)
    def op_BVS(self, a, mo): self.br(self.v, a)
    def op_BCC(self, a, mo): self.br(not self.c, a)
    def op_BCS(self, a, mo): self.br(self.c, a)
    def op_BNE(self, a, mo): self.br(not self.z, a)
    def op_BEQ(self, a, mo): self.br(self.z, a)
    def op_CLC(self, a, mo): self.c = 0
    def op_SEC(self, a, mo): self.c = 1
    def op_CLI(self, a, mo): self.i = 0
    def op_SEI(self, a, mo): self.i = 1
    def op_CLV(self, a, mo): self.v = 0
    def op_CLD(self, a, mo): self.d = 0
    def op_SED(self, a, mo): self.d = 1
    def op_NOP(self, a, mo): pass

# opcode tables from the assembler
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from asm import OPS
MODE = [None] * 256
MN = [None] * 256
for mn, t in OPS.items():
    for mo, op in t.items():
        MODE[op] = mo; MN[op] = mn
_cyc = dict(imp=2, acc=2, imm=2, zp=3, zpx=4, zpy=4, abs=4, absx=4, absy=4, ind=5, indx=6, indy=5, rel=2)
CYC = [0] * 256
for op in range(256):
    if MODE[op]:
        c = _cyc[MODE[op]]
        if MN[op] in ('ASL','LSR','ROL','ROR','INC','DEC') and MODE[op] != 'acc':
            c += 2
        if MN[op] == 'JSR' or MN[op] == 'RTS': c = 6
        if MN[op] == 'JMP' and MODE[op] == 'abs': c = 3
        if MN[op] in ('STA',) and MODE[op] in ('absx','absy','indy'): c += 1
        if MN[op] in ('PHA','PHP'): c = 3
        if MN[op] in ('PLA','PLP'): c = 4
        CYC[op] = c
