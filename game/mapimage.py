"""out/VICE87-map.png: the whole city, from the tile graphics (2 pixels per Beeb pixel)."""
import sys
sys.path.insert(0, '../gta')
import gen_data as G, gen87, preview87 as P, gendata87 as D
from PIL import Image, ImageDraw
RGB = {'.': (0, 0, 0), 'k': (0, 0, 0), 'r': (255, 0, 0), 'g': (0, 255, 0), 'y': (255, 255, 0), 'b': (0, 0, 255),
       'm': (255, 0, 255), 'c': (0, 255, 255), 'w': (255, 255, 255), 'R': (255, 0, 0), 'Y': (255, 255, 0), 'B': (0, 0, 255)}
TILES = G.TILES + [gen87.GARAGE, gen87.ATM] + gen87.NEWTILES
over = {}
for p in D.PHONES: over[p] = 14
for p in D.GARAGES: over[p] = 16
for p in D.ATMS: over[p] = 17
for p in D.LOCKUPS: over[p] = 21
for p in D.CRUSHERS: over[p] = 22
W, H = 80, 60
im = Image.new('RGB', (W * 8 * 2, H * 16))
px = im.load()
for ty in range(H):
    for tx in range(W):
        t = over.get((tx, ty), P.tile(tx, ty))
        rows = TILES[t]
        for r, row in enumerate(rows):
            for c, ch in enumerate(row):
                col = RGB[ch]
                for k in range(2):
                    px[tx * 16 + c * 2 + k, ty * 16 + r] = col
d = ImageDraw.Draw(im)
for n, (x, y) in D.PLACES:
    d.rectangle([x * 16 - 1, y * 16 - 1, x * 16 + 16, y * 16 + 16], outline=(255, 128, 0), width=2)
    d.text((x * 16 + 18, y * 16 + 2), n, fill=(255, 160, 0))
im.save(sys.argv[1] if len(sys.argv) > 1 else 'out/VICE87-map.png')
print('ok')
