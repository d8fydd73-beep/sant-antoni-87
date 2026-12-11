"""Small two-pass 6502 assembler accepting a BeebAsm-compatible subset.

Supports: .label, NAME = expr, ORG, GUARD, EQUB, EQUW, EQUS, SKIP, ALIGN,
INCLUDE, ASSERT, PRINT (ignored), SAVE "name", start, end, exec.
Expressions: &hex, %bin, 'c', + - * / DIV MOD AND OR EOR << >> LO() HI() P%.
Comments start with \\ or ;  Statements may be separated with ':'.
"""
import os, re, sys

OPS = {}
def _add(mn, table):
    OPS[mn] = table
# mode keys: imp acc imm zp zpx zpy abs absx absy ind indx indy rel
_add('ADC', dict(imm=0x69, zp=0x65, zpx=0x75, abs=0x6D, absx=0x7D, absy=0x79, indx=0x61, indy=0x71))
_add('AND', dict(imm=0x29, zp=0x25, zpx=0x35, abs=0x2D, absx=0x3D, absy=0x39, indx=0x21, indy=0x31))
_add('ASL', dict(acc=0x0A, zp=0x06, zpx=0x16, abs=0x0E, absx=0x1E))
_add('BIT', dict(zp=0x24, abs=0x2C))
for mn, op in [('BPL',0x10),('BMI',0x30),('BVC',0x50),('BVS',0x70),('BCC',0x90),('BCS',0xB0),('BNE',0xD0),('BEQ',0xF0)]:
    _add(mn, dict(rel=op))
_add('BRK', dict(imp=0x00))
_add('CMP', dict(imm=0xC9, zp=0xC5, zpx=0xD5, abs=0xCD, absx=0xDD, absy=0xD9, indx=0xC1, indy=0xD1))
_add('CPX', dict(imm=0xE0, zp=0xE4, abs=0xEC))
_add('CPY', dict(imm=0xC0, zp=0xC4, abs=0xCC))
_add('DEC', dict(zp=0xC6, zpx=0xD6, abs=0xCE, absx=0xDE))
_add('EOR', dict(imm=0x49, zp=0x45, zpx=0x55, abs=0x4D, absx=0x5D, absy=0x59, indx=0x41, indy=0x51))
for mn, op in [('CLC',0x18),('SEC',0x38),('CLI',0x58),('SEI',0x78),('CLV',0xB8),('CLD',0xD8),('SED',0xF8),
               ('TAX',0xAA),('TXA',0x8A),('DEX',0xCA),('INX',0xE8),('TAY',0xA8),('TYA',0x98),('DEY',0x88),('INY',0xC8),
               ('RTI',0x40),('RTS',0x60),('TXS',0x9A),('TSX',0xBA),('PHA',0x48),('PLA',0x68),('PHP',0x08),('PLP',0x28),('NOP',0xEA)]:
    _add(mn, dict(imp=op))
_add('INC', dict(zp=0xE6, zpx=0xF6, abs=0xEE, absx=0xFE))
_add('JMP', dict(abs=0x4C, ind=0x6C))
_add('JSR', dict(abs=0x20))
_add('LDA', dict(imm=0xA9, zp=0xA5, zpx=0xB5, abs=0xAD, absx=0xBD, absy=0xB9, indx=0xA1, indy=0xB1))
_add('LDX', dict(imm=0xA2, zp=0xA6, zpy=0xB6, abs=0xAE, absy=0xBE))
_add('LDY', dict(imm=0xA0, zp=0xA4, zpx=0xB4, abs=0xAC, absx=0xBC))
_add('LSR', dict(acc=0x4A, zp=0x46, zpx=0x56, abs=0x4E, absx=0x5E))
_add('ORA', dict(imm=0x09, zp=0x05, zpx=0x15, abs=0x0D, absx=0x1D, absy=0x19, indx=0x01, indy=0x11))
_add('ROL', dict(acc=0x2A, zp=0x26, zpx=0x36, abs=0x2E, absx=0x3E))
_add('ROR', dict(acc=0x6A, zp=0x66, zpx=0x76, abs=0x6E, absx=0x7E))
_add('SBC', dict(imm=0xE9, zp=0xE5, zpx=0xF5, abs=0xED, absx=0xFD, absy=0xF9, indx=0xE1, indy=0xF1))
_add('STA', dict(zp=0x85, zpx=0x95, abs=0x8D, absx=0x9D, absy=0x99, indx=0x81, indy=0x91))
_add('STX', dict(zp=0x86, zpy=0x96, abs=0x8E))
_add('STY', dict(zp=0x84, zpx=0x94, abs=0x8C))
SIZE = dict(imp=1, acc=1, imm=2, zp=2, zpx=2, zpy=2, abs=3, absx=3, absy=3, ind=3, indx=2, indy=2, rel=2)

class AsmError(Exception):
    pass

def split_statements(line):
    out, cur, q = [], '', None
    i = 0
    while i < len(line):
        c = line[i]
        if q:
            cur += c
            if c == q:
                q = None
        elif c == '"':
            q = '"'; cur += c
        elif c == "'" and i + 2 < len(line) and line[i+2] == "'":
            cur += line[i:i+3]; i += 3; continue
        elif c in '\\;':
            break
        elif c == ':':
            out.append(cur); cur = ''
        else:
            cur += c
        i += 1
    out.append(cur)
    return [s.strip() for s in out if s.strip()]

def split_args(s):
    out, cur, depth, q = [], '', 0, None
    for c in s:
        if q:
            cur += c
            if c == q: q = None
            continue
        if c == '"': q = '"'; cur += c; continue
        if c == '(': depth += 1
        if c == ')': depth -= 1
        if c == ',' and depth == 0:
            out.append(cur.strip()); cur = ''
        else:
            cur += c
    if cur.strip(): out.append(cur.strip())
    return out

class Unknown(Exception):
    pass

class Assembler:
    def __init__(self):
        self.syms = {}
        self.saves = []

    def ev(self, expr):
        e = expr.strip()
        e = re.sub(r"'(.)'", lambda m: str(ord(m.group(1))), e)
        e = re.sub(r'&([0-9A-Fa-f]+)', lambda m: str(int(m.group(1), 16)), e)
        e = re.sub(r'(?<![\w)])%([01]+)', lambda m: str(int(m.group(1), 2)), e)
        e = e.replace('P%', '__PC').replace('<>', '!=')
        e = re.sub(r'(?<![<>=!])=(?!=)', '==', e)
        e = re.sub(r'\bDIV\b', '//', e)
        e = re.sub(r'\bMOD\b', '%', e)
        e = re.sub(r'\bAND\b', '&', e)
        e = re.sub(r'\bEOR\b', '^', e)
        e = re.sub(r'\bOR\b', '|', e)
        env = dict(self.syms)
        env['__PC'] = self.pc
        env['LO'] = lambda v: v & 255
        env['HI'] = lambda v: (v >> 8) & 255
        try:
            return int(eval(e, {'__builtins__': {}}, env))
        except NameError as ex:
            if self.passno == 1:
                raise Unknown(str(ex))
            raise AsmError('undefined symbol in "%s": %s' % (expr, ex))

    def evq(self, expr):
        """evaluate; in pass 1 unknown -> None"""
        try:
            return self.ev(expr)
        except Unknown:
            return None

    def emit(self, *bs):
        for b in bs:
            if self.passno == 2:
                if not (0 <= b <= 255):
                    raise AsmError('byte out of range %d' % b)
                if self.guard is not None and self.pc >= self.guard:
                    raise AsmError('GUARD hit at &%04X' % self.pc)
                self.mem[self.pc] = b
                self.used[self.pc] = True
            self.pc += 1

    def assemble_file(self, path):
        self.root = os.path.dirname(os.path.abspath(path))
        for p in (1, 2):
            self.passno = p
            self.pc = 0
            self.guard = None
            self.mem = bytearray(65536)
            self.used = [False] * 65536
            self.modes = getattr(self, 'modes', {}) if p == 2 else {}
            self.saves = []
            self.stmtno = 0
            self.do_file(path)
        return self

    def do_file(self, path):
        with open(path) as f:
            lines = f.read().split('\n')
        for n, line in enumerate(lines, 1):
            for st in split_statements(line):
                try:
                    self.do_stmt(st)
                except (AsmError, SyntaxError, TypeError, ZeroDivisionError, ValueError) as ex:
                    raise AsmError('%s:%d: %s\n  %s' % (os.path.basename(path), n, ex, line))

    def setsym(self, name, val):
        if self.passno == 1 and name in self.syms and self.syms[name] != val and not name.startswith('_'):
            raise AsmError('symbol %s redefined' % name)
        self.syms[name] = val

    def do_stmt(self, st):
        self.stmtno += 1
        if st.startswith('.'):
            parts = st[1:].split(None, 1)
            self.setsym(parts[0], self.pc)
            if len(parts) > 1:
                self.do_stmt(parts[1])
            return
        m = re.match(r'^([A-Za-z_][\w]*)\s*=\s*(.+)$', st)
        if m:
            v = self.evq(m.group(2))
            if v is not None:
                self.setsym(m.group(1), v)
            return
        parts = st.split(None, 1)
        kw = parts[0].upper()
        arg = parts[1].strip() if len(parts) > 1 else ''
        if kw == 'ORG':
            self.pc = self.ev(arg); return
        if kw == 'GUARD':
            self.guard = self.ev(arg); return
        if kw == 'INCLUDE':
            self.do_file(os.path.join(self.root, arg.strip('"'))); return
        if kw in ('PRINT', 'CPU'):
            return
        if kw == 'ASSERT':
            if self.passno == 2 and not self.ev(arg):
                raise AsmError('ASSERT failed: ' + arg)
            return
        if kw == 'SKIP':
            self.pc += self.ev(arg); return
        if kw == 'ALIGN':
            a = self.ev(arg)
            while self.pc % a: self.pc += 1
            return
        if kw in ('EQUB', 'EQUS', 'EQUW'):
            for a in split_args(arg):
                if a.startswith('"'):
                    for ch in a[1:-1]:
                        self.emit(ord(ch))
                else:
                    v = self.evq(a) if self.passno == 1 else self.ev(a)
                    v = v or 0
                    if kw == 'EQUW':
                        self.emit(v & 255, (v >> 8) & 255)
                    else:
                        self.emit(v & 255)
            return
        if kw == 'SAVE':
            a = split_args(arg)
            if self.passno == 2:
                self.saves.append((a[0].strip('"'), self.ev(a[1]), self.ev(a[2]), self.ev(a[3]) if len(a) > 3 else self.ev(a[1])))
            return
        if kw not in OPS:
            raise AsmError('unknown statement: ' + st)
        self.instr(kw, arg)

    def instr(self, mn, arg):
        table = OPS[mn]
        key = self.stmtno
        a = re.sub(r"'(.)'", lambda m: str(ord(m.group(1))), arg).replace(' ', '') if arg else ''
        au = a.upper()
        mode, expr = None, None
        if a == '' or au == 'A':
            mode = 'acc' if 'acc' in table else 'imp'
        elif a.startswith('#'):
            mode, expr = 'imm', a[1:]
        elif 'rel' in table:
            mode, expr = 'rel', a
        elif au.endswith(',X)') and a.startswith('('):
            mode, expr = 'indx', a[1:-3]
        elif au.endswith('),Y') and a.startswith('('):
            mode, expr = 'indy', a[1:-3]
        elif mn == 'JMP' and a.startswith('(') and a.endswith(')'):
            mode, expr = 'ind', a[1:-1]
        elif au.endswith(',X'):
            mode, expr = 'x', a[:-2]
        elif au.endswith(',Y'):
            mode, expr = 'y', a[:-2]
        else:
            mode, expr = 'a', a
        if mode not in ('imp', 'acc'):
            v = self.evq(expr) if self.passno == 1 else self.ev(expr)
        else:
            v = 0
        if mode in ('x', 'y', 'a'):
            if self.passno == 1:
                zp = v is not None and v < 256
                base = {'x': ('zpx', 'absx'), 'y': ('zpy', 'absy'), 'a': ('zp', 'abs')}[mode]
                m = base[0] if (zp and base[0] in table) else base[1]
                self.modes[key] = m
            mode = self.modes[key]
        if mode not in table:
            raise AsmError('bad addressing mode %s for %s' % (mode, mn))
        op = table[mode]
        v = v or 0
        if mode == 'rel':
            if self.passno == 2:
                d = v - (self.pc + 2)
                if not -128 <= d <= 127:
                    raise AsmError('branch out of range (%d)' % d)
                self.emit(op, d & 255)
            else:
                self.emit(op, 0)
        elif SIZE[mode] == 1:
            self.emit(op)
        elif SIZE[mode] == 2:
            if self.passno == 2 and not (-128 <= v <= 255):
                raise AsmError('operand out of range: %s' % arg)
            self.emit(op, v & 255)
        else:
            self.emit(op, v & 255, (v >> 8) & 255)

if __name__ == '__main__':
    a = Assembler().assemble_file(sys.argv[1])
    for s in a.saves:
        print('SAVE %s &%04X-&%04X exec &%04X (%d bytes)' % (s[0], s[1], s[2], s[3], s[2] - s[1]))
