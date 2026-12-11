"""16 car headings for MODE 2, all generated from one exact outline so the
car keeps its size and shape as it turns.  A MODE 2 pixel is about twice as
wide as it is tall, so the outline is in square units (1 unit = 1 pixel row,
2 units = 1 pixel width).  Heading 0 = right, 4 = down, 8 = left, 12 = up."""
import math
from gen_data import pair, COL

L, W = 14.0, 7.0          # car length and width in units

def part(u, v):
    """what is at (u along the car, v across it), car centred on 0,0"""
    if abs(u) >= L / 2 or abs(v) >= W / 2:
        return '.'
    if u > L / 2 - 1.6:
        return 'y' if abs(v) > 1.2 else 'X'      # headlights
    if u < -L / 2 + 1.4:
        return 'r' if abs(v) > 1.2 else 'X'      # tail lights
    if 1.0 < u < 3.4 and abs(v) < W / 2 - 0.9:
        return 'k'                               # windscreen
    if -3.8 < u <= 1.0 and abs(v) < W / 2 - 1.2:
        return 'w'                               # roof
    return 'X'

def towpart(u, v):
    """the tow truck: yellow cab with a flashing beacon, then the bed and its boom"""
    if abs(u) >= L / 2 or abs(v) >= W / 2:
        return '.'
    if u > L / 2 - 1.6:
        return 'w' if abs(v) > 1.2 else 'y'      # headlights
    if 3.0 < u < 5.4 and abs(v) < W / 2 - 0.9:
        return 'k'                               # windscreen
    if 1.4 < u <= 3.0 and abs(v) < W / 2 - 0.9:
        return 'Y'                               # the beacon bar (flashing)
    if u > 0.6:
        return 'y'                               # cab
    if u < -L / 2 + 1.4:
        return 'r' if abs(v) > 1.2 else 'w'      # tail lights, the hook
    if abs(v) < 1.0:
        return 'w'                               # the boom
    if abs(v) > W / 2 - 1.2:
        return 'y'                               # the bed's sides
    return 'k'                                   # the bed

def taxipart(u, v):
    """the black cab: black body, white edge, cyan windows, the yellow TAXI sign"""
    if abs(u) >= L / 2 or abs(v) >= W / 2:
        return '.'
    if u > L / 2 - 1.6:
        return 'y' if abs(v) > 1.2 else 'w'      # headlights
    if u < -L / 2 + 1.4:
        return 'r' if abs(v) > 1.2 else 'w'      # tail lights
    if abs(v) > W / 2 - 1.0:
        return 'w'                               # the edge, so it shows on the road
    if 1.2 < u < 3.6:
        return 'c'                               # windscreen
    if -3.0 < u <= 1.2:
        return 'Y'                               # the TAXI sign: the roof, flashing
    if -4.6 < u < -3.0:
        return 'c'                               # back window
    return 'k'

def ambpart(u, v):
    """the ambulance: white, a red cross on the roof, a flashing blue light bar"""
    if abs(u) >= L / 2 or abs(v) >= W / 2:
        return '.'
    if u > L / 2 - 1.6:
        return 'y' if abs(v) > 1.2 else 'w'      # headlights
    if u < -L / 2 + 1.4:
        return 'r' if abs(v) > 1.2 else 'w'      # tail lights
    if 3.0 < u < 5.4 and abs(v) < W / 2 - 0.9:
        return 'k'                               # windscreen
    if 1.6 < u <= 3.0:
        return 'B'                               # the light bar (flashing blue)
    if (abs(u + 1.2) < 0.9 and abs(v) < 2.2) or (abs(v) < 0.8 and abs(u + 1.2) < 2.4):
        return 'r'                               # the cross
    return 'w'

def bikepart(u, v):
    """the motorbike, rider on: headlamp, wide handlebars, a red tank, the
    rider's cyan helmet, the seat, a tail lamp (laid out so a pixel lands in
    each part whichever way it faces)"""
    if 1.5 < u <= 3.5 and abs(v) < 2.8:
        return 'w'                               # the handlebars
    if abs(u) >= 5.0 or abs(v) >= 1.4:
        return '.'
    if u > 3.5:
        return 'y'                               # the headlamp
    if u > -0.5:
        return 'r'                               # the tank
    if u > -2.5:
        return 'c'                               # the rider's helmet
    if u > -4.5:
        return 'k'                               # the seat
    return 'r'                                   # the tail lamp

LL, LW = 15.0, 7.4       # the lorry's trailer, a touch longer and wider

def lorrypart(u, v):
    """the lorry's cab (a tractor unit): a blue cab, then the black chassis
    with the white coupling plate the trailer sits on"""
    if abs(u) >= L / 2 or abs(v) >= LW / 2:
        return '.'
    if u > L / 2 - 1.4:
        return 'y' if abs(v) > 1.4 else 'w'      # headlamps, grille
    if 3.4 < u and abs(v) < LW / 2 - 0.9:
        return 'k'                               # windscreen
    if u > 0.4:
        return 'b'                               # the cab
    if u < -L / 2 + 1.2:
        return 'r'                               # tail lamps
    if -4.6 < u < -1.4 and abs(v) < 1.8:
        return 'w'                               # the coupling plate
    return 'k'                                   # the chassis

def trailpart(u, v):
    """the trailer: a long red box, white rim, yellow lamps at the back"""
    if abs(u) >= LL / 2 or abs(v) >= LW / 2:
        return '.'
    if u < -LL / 2 + 1.2 and abs(v) > 1.6:
        return 'y'                               # rear lamps
    if abs(u) > LL / 2 - 1.2 or abs(v) > LW / 2 - 1.0:
        return 'w'                               # the rim
    return 'r'

def tractpart(u, v):
    """the tractor: green body, a yellow grille, two big black back wheels
    sticking out each side, smaller front wheels, the farmer's white cap.
    Chunky and symmetric about the centre so it keeps its shape as it turns
    (between 45 and 50 pixels at every heading, like the cars)"""
    av = abs(v)
    if -6.0 < u < -1.2 and 2.4 <= av < 4.8:
        return 'k'                               # the big back wheels
    if 2.2 < u < 5.0 and 2.4 <= av < 4.2:
        return 'k'                               # the front wheels
    if abs(u) >= 6.6 or av >= 2.4:
        return '.'
    if u > 5.2:
        return 'y'                               # the grille and lamps
    if -3.8 < u < -1.4 and av < 1.4:
        return 'w'                               # the farmer's white cap
    if u < -5.4:
        return 'r'                               # the tow bar and tail lamp
    return 'g'                                   # the bonnet and the body

def boatpart(u, v):
    """a small white motor boat: a pointed bow (+u), a red stripe, a cyan
    windscreen and cockpit, the black outboard at the stern"""
    av = abs(v)
    if u > 6.8 or u < -6.2: return '.'
    half = 2.9 if u < 2.0 else 2.9 * (6.8 - u) / 4.8      # (the bow narrows to a point)
    if av >= half: return '.'
    if u < -5.0 and av < 1.0: return 'k'                   # the outboard
    if av >= half - 0.9: return 'r' if -4.0 < u < 4.5 else 'w'   # the stripe along each side
    if 0.6 < u < 1.8: return 'c'                           # the windscreen
    if -3.5 < u < 0.6 and av < 1.6: return 'b'             # the cockpit
    return 'w'

def buspart(u, v):
    """the okupas' old bus: a long magenta camper with a white front, a cyan
    windscreen and side windows, yellow flowers painted on the roof"""
    av = abs(v)
    if abs(u) >= 7.2 or av >= 3.0: return '.'
    if u > 6.2: return 'w' if av < 2.2 else 'y'             # the white front, the lamps
    if u > 4.6: return 'c' if av < 2.2 else 'm'             # the windscreen
    if av >= 2.0: return 'c' if int(u + 8) % 3 == 0 and u < 4.0 else 'm'   # the side windows
    if abs(u) < 4.0 and av < 1.3 and int(u + 8) % 3 == 1: return 'y'    # flowers on the roof
    if u < -6.4: return 'r'                                 # the tail lamps
    return 'm'

def frame(h, part=part):
    a = h * 2 * math.pi / 16
    ca, sa = math.cos(a), math.sin(a)
    rows = []
    for r in range(16):
        row = ''
        for c in range(8):
            # centre of this pixel, relative to the sprite centre (8 units, 8 rows)
            x = c * 2 - 8.0
            y = r - 8.0
            u = x * ca + y * sa
            v = -x * sa + y * ca
            row += part(u, v)
        rows.append(row)
    return rows

def headings():
    return [frame(h) for h in range(16)]

def frames_bytes(body='r', part=part):
    out = []
    for rows in [frame(h, part) for h in range(16)]:
        for row in rows:
            row = row.replace('X', body)
            out += [pair(COL[row[i]], COL[row[i + 1]]) for i in range(0, 8, 2)]
    return out

if __name__ == '__main__':
    from PIL import Image
    PAL = {'.': (40, 40, 40), 'k': (0, 0, 0), 'X': (230, 0, 0), 'r': (120, 0, 0), 'w': (255, 255, 255), 'y': (255, 255, 0)}
    im = Image.new('RGB', (16 * 20, 18), (80, 80, 80))
    for h, rows in enumerate(headings()):
        n = sum(ch != '.' for row in rows for ch in row)
        print(h, n, end='; ')
        for r, row in enumerate(rows):
            for c, ch in enumerate(row):
                for k in range(2):
                    im.putpixel((h * 20 + c * 2 + k, r + 1), PAL[ch])
    im.resize((im.width * 4, im.height * 4), Image.NEAREST).save('cars16.png')
