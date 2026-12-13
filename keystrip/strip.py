from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color, black, white

RED = Color(0.78, 0.12, 0.10)
GREY = Color(0.45, 0.45, 0.45)
PITCH = 19.05          # a BBC key, 0.75 inch
LOGO = 38.0            # the name panel, left of f0
H = 17.0               # the strip's height
KEYS = [
    ('f0', ['STATUS', 'again: STORY, JOB', 'BENT COP: PAY']),
    ('f1', ['POCKET 1', 'show / use', 'empty: pick up']),
    ('f2', ['POCKET 2', 'show / use', 'empty: pick up']),
    ('f3', ['POCKET 3', 'show / use', 'empty: pick up']),
    ('f4', ['POCKET 4', 'show / use', 'empty: pick up']),
    ('f5', ['POCKET 5', 'show / use', 'empty: pick up']),
    ('f6', ['POCKET 6', 'show / use', 'empty: pick up']),
    ('f7', ['SATNAV', 'who to', 'go to']),
    ('f8', ['', '', '']),
    ('f9', ['', '', ''] if __import__('os').environ.get('SA87RELEASE') == '1' else ['SHIFT+f9', 'test: skip one', '+CTRL: the end']),   # (33.24: the release has no test keys)
]

def strip(c, x0, y0, colour=True):
    W = LOGO + PITCH * len(KEYS)
    c.setLineWidth(0.4)
    # the name panel
    if colour:
        c.setFillColor(RED); c.rect(x0*mm, y0*mm, LOGO*mm, H*mm, stroke=0, fill=1)
        c.setFillColor(white)
    else:
        c.setFillColor(black)
    c.setFont('Helvetica-Bold', 11)
    c.drawCentredString((x0 + LOGO/2)*mm, (y0 + H - 7.2)*mm, "SANT ANTONI")
    c.setFont('Helvetica-Bold', 15)
    c.drawCentredString((x0 + LOGO/2)*mm, (y0 + 2.8)*mm, "'87")
    # the keys
    for i, (k, lines) in enumerate(KEYS):
        x = x0 + LOGO + i * PITCH
        c.setStrokeColor(GREY); c.setLineWidth(0.3)
        if i: c.line(x*mm, (y0+1.5)*mm, x*mm, (y0+H-1.5)*mm)
        c.setFillColor(RED if colour else black)
        c.setFont('Helvetica-Bold', 6.5)
        c.drawCentredString((x + PITCH/2)*mm, (y0 + H - 4.0)*mm, k)
        c.setFillColor(black)
        for j, t in enumerate(lines):
            c.setFont('Helvetica-Bold' if j == 0 else 'Helvetica', 6.2 if j == 0 else 5.2)
            c.drawCentredString((x + PITCH/2)*mm, (y0 + H - 8.2 - j*3.6)*mm, t)
    # the outline: cut here
    c.setStrokeColor(black); c.setLineWidth(0.5); c.setDash(2, 1.5)
    c.rect(x0*mm, y0*mm, W*mm, H*mm, stroke=1, fill=0)
    c.setDash()
    return W

c = canvas.Canvas(__import__('os').environ.get('STRIPOUT', 'SANT87-key-strip.pdf'), pagesize=landscape(A4))
c.setTitle("Sant Antoni '87 - function key strip")
pw, ph = landscape(A4)
x0 = (pw/mm - (LOGO + PITCH*10)) / 2
c.setFont('Helvetica-Bold', 14); c.setFillColor(black)
c.drawString(x0*mm, (ph/mm - 16)*mm, "Sant Antoni '87 - function key strip")
c.setFont('Helvetica', 8.5)
c.drawString(x0*mm, (ph/mm - 22)*mm, "Print at 100% (\"actual size\", not \"fit to page\"). Check the bar below measures 100 mm, then cut along the dashed lines.")
c.drawString(x0*mm, (ph/mm - 26.5)*mm, "Each key box is 19.05 mm (a BBC key). If your holder's a different length, tell me the length and height and I'll resize it.")
W = strip(c, x0, ph/mm - 50, True)
c.setFont('Helvetica', 7); c.drawString(x0*mm, (ph/mm - 54)*mm, "Colour")
strip(c, x0, ph/mm - 76, False)
c.setFont('Helvetica', 7); c.drawString(x0*mm, (ph/mm - 80)*mm, "Ink-saving")
# the 100 mm check
y = ph/mm - 92
c.setLineWidth(0.8); c.line(x0*mm, y*mm, (x0+100)*mm, y*mm)
for t in range(0, 101, 10):
    c.line((x0+t)*mm, y*mm, (x0+t)*mm, (y + (3 if t % 50 == 0 else 1.8))*mm)
c.setFont('Helvetica', 7); c.drawString((x0+102)*mm, (y-1)*mm, "100 mm")
# the controls card
cx, cy, cw, chh = x0, 14, 150, 80
c.setDash(2, 1.5); c.setLineWidth(0.5); c.rect(cx*mm, cy*mm, cw*mm, chh*mm); c.setDash()
c.setFillColor(RED); c.rect(cx*mm, (cy+chh-9)*mm, cw*mm, 9*mm, stroke=0, fill=1)
c.setFillColor(white); c.setFont('Helvetica-Bold', 11)
c.drawString((cx+4)*mm, (cy+chh-6.3)*mm, "SANT ANTONI '87 - CONTROLS")
rows = [
    ("Z  /  X", "steer left / right"),
    (":", "accelerate (on foot: walk)"),
    ("/", "brake, then reverse"),
    ("RETURN", "get in / out of a car, bike or boat"),
    ("T", "tow truck: hook / let go  -  lorry: hitch / unhitch the trailer"),
    ("P", "pause"),
    ("SPACE", "on foot: punch  -  at a lock or safe: hit the mark"),
    ("f0 - f9", "see the strip above"),
    ("Joystick", "press fire to switch it on: fire 1 drive, fire 2 = RETURN"),
    ("Panel", "arrow + distance (tens of squares) to where you're going"),
    ("Flashing", "a flashing yellow square marks the spot"),
]
c.setFillColor(black)
for i, (k, d) in enumerate(rows):
    yy = cy + chh - 16 - i * 5.6
    c.setFont('Helvetica-Bold', 9); c.drawString((cx+4)*mm, yy*mm, k)
    c.setFont('Helvetica', 9); c.drawString((cx+30)*mm, yy*mm, d)
c.showPage(); c.save()
print('strip width mm', W)
