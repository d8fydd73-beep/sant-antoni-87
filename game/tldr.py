import sys
sys.path.insert(0, 'tools')
from asm import Assembler
from beeb import Beeb, Halt
rom = open('out/VICE87.rom', 'rb').read()
romb = open('out/VICE87B.rom', 'rb').read()
romc = open('out/VICE87C.rom', 'rb').read()
a = Assembler().assemble_file('gtaldr.6502')
n, s, e, x = a.saves[0]
print('GTALDR &%04X-&%04X (%d bytes)' % (s, e, e - s))
def setup(oldbank=None):
    b = Beeb()
    basic = bytearray(16384); basic[6] = 0x60; basic[9:14] = b'BASIC'
    b.roms[15] = bytes(basic); b.roms[0] = bytes(16384)     # bank 0: some other ROM
    b.m[0x2A1 + 15] = 0x60; b.m[0x2A1 + 0] = 0x82
    for k in (4, 5, 6, 7, 12, 13, 14): b.swram[k] = bytearray(16384)
    if oldbank is not None:
        old = bytearray(rom); old[0x100] ^= 0xFF          # an older VICE87
        if OLDGTA: old[9:16] = b'GTA87\x00\x00'         # or the old GTA87
        b.swram[oldbank][:] = old; b.m[0x2A1 + oldbank] = 0xC2
    b.m[0xF4] = 15; b.page(15)
    b.files['VICEROM'] = rom[:Assembler().assemble_file('gta87.6502').syms['romend'] - 0x8000]
    b.files['VICEROB'] = romb[:Assembler().assemble_file('bankb.6502').syms['bend'] - 0x8000]
    b.files['VICEROC'] = romc[:Assembler().assemble_file('bankc.6502').syms['cend'] - 0x8000]
    b.load(s, a.mem[s:e]); b.pc = x; b.sp = 0xF0
    b.push(0xFE); b.push(0xFF)                   # return to &FFFF
    out = []
    o = b.vdu; b.vdu = lambda ch: (out.append(chr(ch)), o(ch))
    try:
        while b.pc != 0xFFFF: b.run(max_cycles=3000000)
    except Halt as h:
        if b.pc != 0xFFFF: print('halt', h)
    except Exception:
        pass
    b.page(b.m[0xF4])
    return b, ''.join(out)

def runit(oldbank=None):
    b = Beeb()
    return setup(oldbank)

OLDGTA = False
for old in (None, 6, 7):
    OLDGTA = old == 7
    b, text = runit(old)
    banks = [k for k in b.swram if bytes(b.swram[k]) == rom]
    nb = Assembler().assemble_file('bankb.6502').syms['bend'] - 0x8000
    banksb = [k for k in b.swram if bytes(b.swram[k][:nb]) == romb[:nb]]
    nc = Assembler().assemble_file('bankc.6502').syms['cend'] - 0x8000
    banksc = [k for k in b.swram if bytes(b.swram[k][:nc]) == romc[:nc]]
    print('old copy in bank', old, '-> ROM now in banks', banks, 'B in', banksb, 'C in', banksc, '; ROM table', {k: hex(b.m[0x2A1 + k]) for k in range(16) if b.m[0x2A1 + k]},
          '; paged back to bank', b.cur_bank)
    print('   printed:', ' '.join(text.split()))
