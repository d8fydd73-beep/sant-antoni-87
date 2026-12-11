exec(open('tldr.py').read().split("def runit")[0])
import t87
b, text = setup(None)
print(' '.join(text.split())[-80:])
b.S = Assembler().assemble_file('gta87.6502').syms
b.SB = Assembler().assemble_file('bankb.6502').syms
b.page(4); b.m[0xF4] = 4
t87.font_init(b) if hasattr(t87, 'font_init') else None
r = t87.service(b, 4, 'VICE87')
b.run(until_vsync=b.vsync + 60, max_cycles=60 * 400000)
t87.hold(b, 40)
S = b.S; m = b.m
print('banks', m[S['bankA']], m[S['bankB']], m[S['bankC']])
print('locked', [(i, m[S['OXH']+i]-1, m[S['OYH']+i]-4) for i in range(24) if m[S['OTYPE']+i]==1 and m[S['OLOCK']+i]])
