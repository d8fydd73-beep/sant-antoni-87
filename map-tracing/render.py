import json, sys
from PIL import Image, ImageDraw
A = json.load(open('editor/data.json'))['art']
PAL = {'.': (0,0,0), 'k': (0,0,0), 'r': (255,0,0), 'g': (0,255,0), 'y': (255,255,0), 'b': (0,0,255), 'm': (255,0,255), 'c': (0,255,255), 'w': (255,255,255)}
CL = ['sea','sand','road','road','track','bldg','pave','field','wood','rock','pave','sea','pave']
def tile(name, z):
    im = Image.new('RGB', (8, 16))
    for r, row in enumerate(A[name]):
        for q, ch in enumerate(row): im.putpixel((q, r), PAL[ch])
    return im.resize((z, z), Image.NEAREST)
def render(t, x0, y0, x1, y1, z=12):
    cache = {}
    im = Image.new('RGB', ((x1 - x0) * z, (y1 - y0) * z))
    for y in range(y0, y1):
        for x in range(x0, x1):
            n = CL[t[y][x]]
            if n not in cache: cache[n] = tile(n, z)
            im.paste(cache[n], ((x - x0) * z, (y - y0) * z))
    return im
def pair(a, b, box, out, z=12):
    A_ = render(a, *box, z); B_ = render(b, *box, z)
    o = Image.new('RGB', (A_.width * 2 + 16, A_.height + 40), (30, 30, 30)); d = ImageDraw.Draw(o)
    o.paste(A_, (0, 40)); o.paste(B_, (A_.width + 16, 40))
    d.text((8, 12), 'TRACED (as now)', fill=(255, 255, 0)); d.text((A_.width + 24, 12), 'SIMPLIFIED', fill=(0, 255, 255))
    o.save(out)
if __name__ == '__main__':
    a = json.load(open('tiles_town.json'))['t']; b = json.load(open('tiles_simple.json'))['t']
    pair(a, b, (40, 75, 115, 125), '/tmp/cmp-town.png')
    pair(a, b, (0, 0, 169, 147), '/tmp/cmp-all.png', 5)
