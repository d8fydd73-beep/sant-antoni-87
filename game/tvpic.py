exec(open('rtest2.py').read().split("f = 50")[0].replace("print(","(lambda *a: None)("))
from PIL import Image
from beeb import PAL, Beeb
def tv(fidx, path):
    lines = out[fidx * 312:(fidx + 1) * 312]
    im = Image.new('RGB', (160, 280), (30, 30, 30))
    for (L, a, vs) in lines:
        L -= fidx * 312
        y = L - 30
        if not (0 <= y < 280): continue
        for c in range(80):
            if a is None: continue
            ad = a + c * 8
            if ad >= 0x8000: ad -= 0x5000
            l, r = Beeb.pix(m[ad])
            im.putpixel((c * 2, y), PAL[b.pal[l] & 7]); im.putpixel((c * 2 + 1, y), PAL[b.pal[r] & 7])
    im.resize((640, 560), Image.NEAREST).save(path)
tv(len(vsl) - 3, 'tv.png')
