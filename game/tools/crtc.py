"""Line-by-line model of the 6845's vertical timing, driven by the logged
register writes, to rebuild what the TV shows.  Starts at a vsync with the
CRTC at the start of the vsync row of the current cycle."""

LINE = 128  # CPU cycles (2 MHz) per 64 us scan line

class CRTC:
    def __init__(self, regs, row, ma_start):
        self.r = list(regs)
        self.row = row          # character row in this cycle
        self.ra = 0             # scan line within the row
        self.adj = None         # None, or count of adjust lines done
        self.ma = ma_start      # MA at the start of this cycle
        self.de = True
        self.lines_since_vsync = 0

    def line(self):
        """advance one scan line; returns (displayed, address of this line or None, vsync_started)"""
        r = self.r
        vs = False
        if self.ra == 0 and self.adj is None:
            if self.row == r[6]: self.de = False
            if self.row == r[7]: vs = True
        if self.adj is not None and self.ra == 0 and self.adj == 0:
            if self.row == r[6]: self.de = False
        addr = None
        blank = (r[8] & 0x30) == 0x30
        if self.de and not blank:
            a = (self.ma + self.row * r[1]) * 8 + self.ra
            if a >= 0x8000: a -= 0x5000
            addr = a
        # advance
        if self.adj is not None:
            self.adj += 1; self.ra += 1
            if self.adj >= r[5]:
                self.new_cycle()
        else:
            self.ra += 1
            if self.ra > r[9]:
                self.ra = 0
                if self.row == r[4]:
                    if r[5]:
                        self.adj = 0; self.row = r[4] + 1
                    else:
                        self.new_cycle()
                else:
                    self.row = (self.row + 1) & 127
        return addr, vs

    def new_cycle(self):
        self.row = 0; self.ra = 0; self.adj = None
        self.ma = (self.r[12] << 8) | self.r[13]
        self.de = True

def simulate(b, frames_start_cycle, nlines, regs0, row0, ma0):
    """replay b.crtc_log from frames_start_cycle for nlines scan lines.
    returns list of (line, addr or None, vsync) """
    c = CRTC(regs0, row0, ma0)
    log = [w for w in b.crtc_log if w[0] >= frames_start_cycle]
    k = 0
    out = []
    for L in range(nlines):
        t = frames_start_cycle + L * LINE
        while k < len(log) and log[k][0] < t:
            c.r[log[k][1]] = log[k][2]; k += 1
        addr, vs = c.line()
        out.append((L, addr, vs))
    return out
