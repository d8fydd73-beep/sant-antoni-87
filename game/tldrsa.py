"""Sant Antoni: the loader puts A, B, C, D (the vehicles) and the map banks
into sideways RAM."""
import mkmap
NM = mkmap.NMAPB
exec(open('tldr.py').read().split("OLDGTA = False")[0].replace(
    "    for k in (4, 5, 6, 7, 12, 13, 14): b.swram[k] = bytearray(16384)",
    "    for k in (4, 5, 6, 7, 12, 13, 14, 8): b.swram[k] = bytearray(16384)\n    for k in range(NM): b.files['VMAP' + 'MNOP'[k]] = open('out/VICE87%s.rom' % 'MNOP'[k], 'rb').read()\n    b.files['VICEROD'] = open('out/VICE87D.rom', 'rb').read()[:0x2000]\n    b.files['VICEROE'] = open('out/VICE87E.rom', 'rb').read()"))
OLDGTA = False
b, text = setup(None)
print(text.replace('\r', ''))
maps = [open('out/VICE87%s.rom' % L, 'rb').read() for L in 'MNOP'[:NM]] + [open('out/VICE87D.rom', 'rb').read()[:0x2000] + bytes(0x2000), open('out/VICE87E.rom', 'rb').read()]
where = [[k for k in b.swram if bytes(b.swram[k])[:len(mp) if k is None else 0x2000 if mp[:8] == b'VICE87D\x00' else 0x4000] == mp[:0x2000 if mp[:8] == b'VICE87D\x00' else 0x4000]] for mp in maps]   # (bank D: its first 8K)
print('map banks', where)
ok = all(len(w) == 1 for w in where) and len({w[0] for w in where}) == NM + 2
print('FAILS:', 0 if ok and 'Type *VICE87' in text else 1)
