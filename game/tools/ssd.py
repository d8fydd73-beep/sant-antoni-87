"""Write an Acorn DFS single-sided disc image (.ssd), 80 tracks."""
def make_ssd(title, files, boot=3, tracks=80):
    """files: list of (name, data, load, exec) - names up to 7 chars, directory $.
    boot: 0 none, 1 *LOAD, 2 *RUN, 3 *EXEC !BOOT"""
    sectors = tracks * 10
    img = bytearray(sectors * 256)
    t = title.ljust(12)[:12].encode()
    img[0:8] = t[:8]; img[256:260] = t[8:12]
    sec = 2
    entries = []
    for name, data, load, exe in files:
        entries.append((name, data, load, exe, sec))
        img[sec * 256:sec * 256 + len(data)] = data
        sec += (len(data) + 255) // 256
    assert sec <= sectors
    # the catalogue lists files from the highest start sector down
    entries.sort(key=lambda e: -e[4])
    for i, (name, data, load, exe, start) in enumerate(entries):
        o = 8 + i * 8
        img[o:o + 7] = name.ljust(7)[:7].encode(); img[o + 7] = ord('$')
        ln = len(data)
        hi = lambda a: 3 if a >= 0xFFFF0000 or a > 0xFFFF else 0
        mixed = (hi(exe) << 6) | (((ln >> 16) & 3) << 4) | (hi(load) << 2) | ((start >> 8) & 3)
        img[256 + o:256 + o + 8] = bytes([load & 255, (load >> 8) & 255, exe & 255, (exe >> 8) & 255,
                                          ln & 255, (ln >> 8) & 255, mixed, start & 255])
    img[256 + 4] = 0
    img[256 + 5] = len(entries) * 8
    img[256 + 6] = (boot << 4) | ((sectors >> 8) & 3)
    img[256 + 7] = sectors & 255
    return bytes(img)

def read_ssd(img):
    n = img[256 + 5] // 8
    out = []
    for i in range(n):
        o = 8 + i * 8
        name = img[o:o + 7].decode().strip(); d = chr(img[o + 7] & 127)
        b = img[256 + o:256 + o + 8]
        load = b[0] | b[1] << 8 | ((b[6] >> 2) & 3) << 16
        exe = b[2] | b[3] << 8 | ((b[6] >> 6) & 3) << 16
        ln = b[4] | b[5] << 8 | ((b[6] >> 4) & 3) << 16
        start = b[7] | (b[6] & 3) << 8
        out.append((d + '.' + name, load, exe, ln, start, img[start * 256:start * 256 + ln]))
    return out, (img[256 + 6] >> 4) & 3, (img[0:8] + img[256:260]).decode()
