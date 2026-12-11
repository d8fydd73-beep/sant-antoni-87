import os, sys
sys.path.insert(0, 'tools')
import gen_data
from asm import Assembler
from uef import make_uef, loader
open('data.6502', 'w').write(gen_data.build())
import carrot
b = carrot.frames_bytes('r')
open('carrot.6502', 'w').write('\n'.join(['ALIGN 64', '.carrot'] + ['EQUB ' + ','.join('&%02X' % v for v in b[k:k + 16]) for k in range(0, len(b), 16)]) + '\n')
a = Assembler().assemble_file('scroll.6502')
n, s, e, x = a.saves[0]
code = bytes(a.mem[s:e])
os.makedirs('out', exist_ok=True)
open('out/ScrollTest7.uef', 'wb').write(make_uef([('SCRTEST', loader(n, 'GTA 87 SCROLL TEST 7'), 0xE00, 0x8023), (n, code, s, x)]))
print(n, hex(s), hex(e), len(code))
