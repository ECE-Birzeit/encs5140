"""Draws the Raspberry Pi 2 Model B / B+ 40-pin GPIO header as SVGs, top and bottom view.

Pin data: Raspberry Pi documentation, "Raspberry Pi hardware", 40-pin GPIO header table
  https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
Cross-checked against the manual's own figure (public/images/exp7/pi-gpio.png): names, order and
the ID EEPROM pins 27 and 28 all agree. The SPI0 / SPI1 numbering on the tags (SPI0 = pins 19, 21,
23, 24, 26; SPI1 = pins 11, 12, 35, 36) follows the BCM2835 peripheral map, not the Pi page,
which only says "SPI".
Dimensions: Raspberry Pi 3 Model B+ mechanical drawing (RP-008337-DS-2)
  https://datasheets.raspberrypi.com/rpi3/raspberry-pi-3-b-plus-mechanical-drawing.pdf
The Pi 2 Model B and the B+ share this outline, mounting holes and header position. Taken from the
drawing: 85 x 56 mm, corner radius 3.0, holes 3.5 mm in from the edges (58 x 49 mm apart, 2.75 mm),
header centred 29 mm from the hole line, i.e. 32.5 mm from the left edge, 2 x 20 pins at 2.54 mm.
Connector outlines (USB, Ethernet, HDMI, micro USB, audio, CSI, DSI) were scaled from the drawing's
picture, so their sizes are good to about 0.3 mm. The header's distance from the top edge (3.5 mm) is
read from the drawing's picture rather than a printed dimension.
The microSD slot is under the board and is not on the drawing, so it is not placed.

Pin 1 is at the end of the header nearest the display (DSI) connector; odd pins are on the row
nearest the board body, even pins on the outer row. The sketch is rotated 90 degrees clockwise
from the usual orientation so the header runs down the page like the pin table. The bottom view flips
the board left-to-right.

Run from the repo root:  python3 scripts/draw-pinout-raspberry-pi.py
Writes public/images/pinout/raspberry-pi-top.svg and raspberry-pi-bottom.svg."""
import sys
from html import escape

OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else 'public/images/pinout'

CAT = {
    'gnd':   ('#1f2328', '#ffffff'),
    'pwr':   ('#c62828', '#ffffff'),
    'free':  ('#f08c00', '#ffffff'),
    'board': ('#0f8f80', '#ffffff'),
    'nc':    ('#c3c7cc', '#4b5158'),
}
TAG = {
    'use':  ('#d7f1ec', '#0f8f80', '#0b5f55'),
    'com':  ('#e6e3fb', '#7b6fd6', '#40368f'),
    'tim':  ('#ffffff', '#f08c00', '#a35e00'),
    'warn': ('#fde2e1', '#c62828', '#8e1b1b'),
    'note': ('#eef0f2', '#c3c7cc', '#4b5158'),
}

def pin(name, cat, *tags):
    return (name, cat, list(tags))

def g(name, *tags):
    return pin(name, 'free', *tags)

def b(name, *tags):  # used in Experiment 7
    return pin(name, 'board', *tags)

GND = pin('GND', 'gnd')
V33 = pin('3V3', 'pwr', ('note', '3.3 V'))
V5 = pin('5V', 'pwr', ('note', '5 V'))

# (odd pin, even pin) for physical pins (1,2) ... (39,40)
ROWS = [
    (pin('3V3', 'pwr', ('use', 'PIR VCC (Exp 7)'), ('note', '3.3 V')), V5),
    (g('GPIO2', ('com', 'I2C1 SDA'), ('note', '1.8k pull-up')), V5),
    (g('GPIO3', ('com', 'I2C1 SCL'), ('note', '1.8k pull-up')), pin('GND', 'gnd', ('use', 'PIR GND (Exp 7)'))),
    (g('GPIO4', ('tim', 'GPCLK0')), g('GPIO14', ('com', 'UART TXD'))),
    (GND, g('GPIO15', ('com', 'UART RXD'))),
    (b('GPIO17', ('use', 'LED (Exp 7)'), ('com', 'SPI1 CE1')), g('GPIO18', ('tim', 'PCM CLK'), ('com', 'SPI1 CE0'))),
    (g('GPIO27'), GND),
    (g('GPIO22'), g('GPIO23')),
    (V33, g('GPIO24')),
    (g('GPIO10', ('com', 'SPI0 MOSI')), GND),
    (g('GPIO9', ('com', 'SPI0 MISO')), g('GPIO25')),
    (b('GPIO11', ('use', 'PIR OUT (Exp 7)'), ('com', 'SPI0 SCLK')), g('GPIO8', ('com', 'SPI0 CE0'))),
    (GND, g('GPIO7', ('com', 'SPI0 CE1'))),
    (pin('GPIO0', 'nc', ('warn', 'ID_SD: do not use'), ('note', 'ID EEPROM')), pin('GPIO1', 'nc', ('warn', 'ID_SC: do not use'), ('note', 'ID EEPROM'))),
    (g('GPIO5'), GND),
    (g('GPIO6'), g('GPIO12', ('tim', 'PWM0'))),
    (g('GPIO13', ('tim', 'PWM1')), GND),
    (g('GPIO19', ('tim', 'PCM FS'), ('com', 'SPI1 MISO')), g('GPIO16', ('com', 'SPI1 CE2'))),
    (g('GPIO26'), b('GPIO20', ('use', 'LDR + CAP (Exp 7)'), ('tim', 'PCM DIN'))),
    (GND, g('GPIO21', ('tim', 'PCM DOUT'))),
]
# the LDR pin is physical 38 (even); fix placement: row 19 is (37, 38)
ROWS[18] = (g('GPIO26'), b('GPIO20', ('use', 'LDR + CAP (Exp 7)'), ('tim', 'PCM DIN')))

FONT = "ui-monospace, 'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace"
ROW = 32
TOP = 200
NAME_W = 62
CH = 7.3
W = 2000
CX = 700

out = []

def add(s):
    out.append(s)

def tag_w(label):
    return round(len(label) * CH + 16)

def pill(x, y, w, h, fill, stroke=None, r=None, dash=None):
    r = h / 2 if r is None else r
    s = f' stroke="{stroke}" stroke-width="1.5"' if stroke else ''
    if dash:
        s += f' stroke-dasharray="{dash}"'
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}"{s}/>')

def text(x, y, s, size=12, fill='#1f2328', anchor='middle', weight='600'):
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" dominant-baseline="central">{escape(s)}</text>')

def name_pill(cx, cy, p):
    name, cat, _ = p
    fill, fg = CAT[cat]
    pill(cx - NAME_W / 2, cy - 11, NAME_W, 22, fill)
    text(cx, cy, name, 13, fg, weight='700')

def tags(x, cy, p, direction):
    for kind, label in p[2]:
        w = tag_w(label)
        fill, stroke, fg = TAG[kind]
        left = x - w if direction < 0 else x
        pill(left, cy - 10, w, 20, fill, stroke, r=4)
        text(left + w / 2, cy, label, 11.5, fg)
        x += direction * (w + 6)

def header(cx, mirror):
    dx = 16
    n = len(ROWS)
    y0, y1 = TOP - 20, TOP + (n - 1) * ROW + 20
    pill(cx - 2 * dx, y0, 4 * dx, y1 - y0, '#2b2f36', r=6)
    text(cx, y0 - 34, '40-pin GPIO header', 18, '#1f2328', weight='800')
    text(cx, y0 - 15, 'even | odd' if mirror else 'odd | even', 11, '#6b7178', weight='600')
    for i, (odd, even) in enumerate(ROWS):
        cy = TOP + i * ROW
        left, right = (even, odd) if mirror else (odd, even)
        nl, nr = (2 * i + 2, 2 * i + 1) if mirror else (2 * i + 1, 2 * i + 2)
        for x, num in ((cx - dx, nl), (cx + dx, nr)):
            if num == 1:
                add(f'<rect x="{x - 11:.1f}" y="{cy - 11:.1f}" width="22" height="22" fill="#d9a400"/>')
            else:
                add(f'<circle cx="{x:.1f}" cy="{cy}" r="11" fill="#d9a400"/>')
            text(x, cy, str(num), 12, '#2b2f36', weight='800')
        lx = cx - 2 * dx - 10 - NAME_W / 2
        rx = cx + 2 * dx + 10 + NAME_W / 2
        name_pill(lx, cy, left)
        name_pill(rx, cy, right)
        tags(lx - NAME_W / 2 - 6, cy, left, -1)
        tags(rx + NAME_W / 2 + 6, cy, right, +1)

# ---------------------------------------------------------------- board sketch, to scale
BW, BH = 85.0, 56.0      # mm
S = 8.0                  # px per mm
# (x0, x1, y0, y1, label) in mm, origin bottom-left of the board seen from the top, y up
PARTS = [
    (69.2, 87.0, 40.3, 53.9, 'USB'),
    (69.2, 87.0, 22.3, 36.6, 'USB'),
    (65.5, 87.0, 2.4, 18.0, 'Ethernet'),
    (6.9, 14.5, -1.5, 4.9, 'micro USB'),
    (24.6, 39.1, -1.5, 10.7, 'HDMI'),
    (43.4, 46.7, 0.0, 22.9, 'CSI'),
    (49.8, 57.0, -2.0, 12.5, 'audio'),
    (2.4, 5.5, 17.1, 39.4, 'DSI'),
]
HOLES = [(3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5)]
HDR = (32.5 - 25.4, 32.5 + 25.4, 52.5 - 1.27, 52.5 + 1.27)  # x0, x1, y0, y1

def sketch(view, bx, by):
    """Board rotated 90 degrees clockwise: the board's left edge is at the top of the drawing,
    its top edge (the header edge) on the right. The bottom view mirrors left-to-right."""
    mirror = view == 'bottom'
    def P(x, y):
        sx = bx + ((BH - y) if mirror else y) * S
        return sx, by + x * S
    def rect(x0, x1, y0, y1, fill, stroke=None, r=3, dash=None):
        ax, ay = P(x0, y0)
        cx_, cy_ = P(x1, y1)
        pill(min(ax, cx_), min(ay, cy_), abs(cx_ - ax), abs(cy_ - ay), fill, stroke, r=r, dash=dash)
    text(bx + BH * S / 2, by - 40, f'board, {view} view (to scale)', 13, '#4b5158')
    rect(0, BW, 0, BH, '#e8f1e8' if not mirror else '#eef0ee', '#8fae8f', r=3 * S, dash='8 6' if mirror else None)
    for x0, x1, y0, y1, lbl in PARTS:
        rect(x0, x1, y0, y1, '#c3c7cc' if not mirror else '#e3e6e9', '#9aa4ae', r=3, dash='5 4' if mirror else None)
        cx_, cy_ = P((x0 + x1) / 2, (y0 + y1) / 2)
        if lbl in ('CSI', 'DSI'):
            continue
        if lbl == 'micro USB':
            text(cx_, cy_ - 7, 'micro', 9.5, '#1f2328', weight='700')
            text(cx_, cy_ + 7, 'USB', 9.5, '#1f2328', weight='700')
            continue
        text(cx_, cy_, lbl, 10.5, '#1f2328', weight='700')
    # CSI / DSI are thin slots: label beside them
    for lbl, (xm, ym), dxp, dyp, anchor in (('DSI', (3.95, 28.2), 0, 0, 'start'),):
        pass
    cx_, cy_ = P(45.0, 11.4)
    text(cx_, cy_, 'CSI', 10.5, '#1f2328', weight='700')
    cx_, cy_ = P(3.95, 28.2)
    text(cx_ + 22 * (1 if not mirror else -1), cy_, 'DSI', 10.5, '#1f2328', weight='700')
    for hx, hy in HOLES:
        cx_, cy_ = P(hx, hy)
        add(f'<circle cx="{cx_:.1f}" cy="{cy_:.1f}" r="{1.375 * S:.1f}" fill="#ffffff" stroke="#8fae8f" stroke-width="1.5"/>')
    # header
    rect(HDR[0], HDR[1], HDR[2], HDR[3], '#2b2f36', r=2)
    for k in range(20):
        for yy in (52.5 - 1.27, 52.5 + 1.27):
            cx_, cy_ = P(HDR[0] + 1.27 + k * 2.54, yy)
            if k == 0 and yy < 52.5:
                add(f'<rect x="{cx_ - 3:.1f}" y="{cy_ - 3:.1f}" width="6" height="6" fill="#d9a400"/>')
            else:
                add(f'<circle cx="{cx_:.1f}" cy="{cy_:.1f}" r="2.8" fill="#d9a400"/>')
    # pin-end labels, beside the header on the side away from the board body
    ex, ey = P(HDR[0] + 1.27, 52.5)
    off = -26 if not mirror else 26
    anc = 'end' if not mirror else 'start'
    text(ex + off, ey, 'pin 1', 11, '#1f2328', anchor=anc, weight='800')
    ex, ey = P(HDR[1] - 1.27, 52.5)
    text(ex + off, ey, 'pin 40', 11, '#1f2328', anchor=anc, weight='800')
    # scale bar
    sx0, sy0 = bx + BH * S - 10 * S, by - 12
    add(f'<line x1="{sx0}" y1="{sy0}" x2="{sx0 + 10 * S}" y2="{sy0}" stroke="#1f2328" stroke-width="2"/>')
    text(sx0 - 8, sy0, '10 mm', 11, '#4b5158', anchor='end')
    if mirror:
        for i, s_ in enumerate(['Seen from below, flipped', 'left-to-right: the header', 'is on the left edge.', 'Pin 1 is still at the top.',
                                'The microSD slot is on', 'this side, under the board.']):
            text(bx + 235, by + 150 + i * 20, s_, 12, '#4b5158')

VIEWS = {'top': 'top view (component side)', 'bottom': 'bottom view (solder side)'}
NOTES = [
    'Programs in Experiment 7 use GPIO.BOARD: the number in the code is the physical pin number (in the circle), not the GPIO name.',
    'GPIO pins are 3.3 V and are not 5 V tolerant. Pins 2 and 4 are 5 V: never wire them to a GPIO pin.',
    'Pins 27 and 28 (ID EEPROM) identify HATs: do not use them. Pins 3 and 5 have fixed 1.8 kohm pull-ups to 3.3 V.',
    'Pin 1 is at the end nearest the display (DSI) connector. Odd pins are on the row nearest the board body.',
]

def draw(view):
    out.clear()
    legend_y = TOP + 20 * ROW + 90
    H = legend_y + 130 + len(NOTES) * 30 + 40
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
    add(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    text(60, 62, 'RASPBERRY PI 2 MODEL B / B+', 34, '#1f2328', anchor='start', weight='800')
    text(60, 98, f'BCM2836 / BCM2835 · 40-pin GPIO header, physical numbering, {VIEWS[view]}', 16, '#4b5158', anchor='start')
    text(W - 60, 62, 'ENCS5140', 22, '#15803d', anchor='end', weight='800')
    text(W - 60, 92, 'encs5140.birzeit.me/setup/pinout', 13, '#4b5158', anchor='end')

    header(CX, view == 'bottom')
    sketch(view, 1380, TOP - 20)

    add(f'<rect x="0" y="{legend_y - 40}" width="{W}" height="{H - legend_y + 40}" fill="#f3f5f7"/>')
    items = [('gnd', 'Ground'), ('pwr', 'Power (3V3, 5V)'), ('free', 'Free GPIO'),
             ('board', 'Used in Experiment 7'), ('nc', 'ID EEPROM: do not use')]
    for i, (cat, lbl) in enumerate(items):
        x, y = 60 + (i // 3) * 360, legend_y + (i % 3) * 38
        pill(x, y - 11, 46, 22, CAT[cat][0])
        text(x + 62, y, lbl, 15, '#1f2328', anchor='start')
    tagitems = [('use', 'PIR OUT', 'Wiring in Experiment 7'), ('com', 'I2C1 SDA', 'I2C / SPI / UART'),
                ('tim', 'PWM0', 'PWM, PCM audio, GPCLK'), ('warn', 'do not use', 'Take care')]
    for i, (kind, sample, lbl) in enumerate(tagitems):
        x, y = 860 + (i // 2) * 460, legend_y + (i % 2) * 38
        fill, stroke, fg = TAG[kind]
        w = tag_w(sample)
        pill(x, y - 10, w, 20, fill, stroke, r=4)
        text(x + w / 2, y, sample, 11.5, fg)
        text(x + w + 14, y, lbl, 15, '#1f2328', anchor='start')
    for i, s in enumerate(NOTES):
        text(60, legend_y + 110 + i * 30, s, 14, '#1f2328', anchor='start')
    text(60, H - 24, 'Source: Raspberry Pi documentation (40-pin GPIO header); Raspberry Pi 3 Model B+ mechanical drawing (same layout as Pi 2 B / B+). Drawn for ENCS5140, Birzeit University.', 12, '#6b7178', anchor='start', weight='500')
    add('</svg>')
    return '\n'.join(out)

for view in VIEWS:
    path = f'{OUT_DIR}/raspberry-pi-{view}.svg'
    open(path, 'w').write(draw(view))
    print('wrote', path)
