"""Draws the Arduino Uno R3 header pinout as SVGs, top and bottom view.

Pin data: Arduino's official Uno R3 documentation, product A000066:
  - UNO R3 datasheet / user manual (docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf):
    section 5.1 JANALOG and 5.2 JDIGITAL pin tables (pin numbers and names), section 5.4 outline.
  - Full pinout (docs.arduino.cc/resources/pinouts/A000066-full-pinout.pdf): ATmega328P port
    names (PD0..PD7, PB0..PB5, PC0..PC6), PWM pins, SPI, I2C, LED_BUILTIN, 20 mA per I/O pin,
    50 mA on the 3.3 V pin, VIN 7-12 V.
  - Product page: docs.arduino.cc/hardware/uno-rev3/
  Timer outputs (OC0A, OC0B, OC1A, OC1B, OC2A, OC2B) and INT0/INT1 are the ATmega328P datasheet's
  alternate functions of those same port pins (Arduino's attachInterrupt() maps INT0 to D2 and
  INT1 to D3; the experiment pages say the same).

Dimensions: Arduino datasheet section 5.4 "Board outline & mounting holes" (Scale 1:1 drawing).
  Dimensioned there: the four holes (3.2 mm diameter) at (15.24, 2.54), (66.04, 17.78) and
  (66.04, 45.72) mm, and the 2000 mil (50.80 mm) hole row; board 53.4 x 68.6 mm.
  Read off the same drawing, not dimensioned: the outline's chamfers and notch, the USB-B and
  DC jack positions, and the fourth hole's X (about 14.0 mm).
  Header positions follow Arduino's 0.1 in grid and were checked against the official pinout
  figure (header rows 2.54 mm in from the digital edge and 2000 mil from it for the power side;
  the 4.06 mm gap D7/D8 and the 5.08 mm gap VIN/A0; D0 and A5 at 63.5 mm from the connector end).
  Drawn schematically, not to scale: the ATmega328P, ATmega16U2, ICSP, reset button and LEDs
  (their placement follows the official figure only roughly).

Top view: connectors at the top, power and analog header on the left, digital header on the right,
as in Arduino's own pinout figure. The bottom view flips the board left-to-right.
Pin numbers are the datasheet's: JDIGITAL counts from D0 (bottom) up, JANALOG from NC (top) down.

Run from the repo root:  python3 scripts/draw-pinout-uno.py
Writes public/images/pinout/uno-top.svg and uno-bottom.svg."""
import sys
from html import escape

OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else 'public/images/pinout'

# category -> (fill, text colour)
CAT = {
    'gnd':   ('#1f2328', '#ffffff'),
    'pwr':   ('#c62828', '#ffffff'),
    'free':  ('#f08c00', '#ffffff'),
    'board': ('#0f8f80', '#ffffff'),
    'dbg':   ('#8d6e63', '#ffffff'),
    'nc':    ('#c3c7cc', '#4b5158'),
}
TAG = {  # tag kind -> (fill, stroke, text)
    'use':  ('#d7f1ec', '#0f8f80', '#0b5f55'),
    'adc':  ('#fde9a8', '#d9a400', '#6b5100'),
    'tim':  ('#ffffff', '#f08c00', '#a35e00'),
    'com':  ('#e6e3fb', '#7b6fd6', '#40368f'),
    'port': ('#dbeafe', '#2563eb', '#1e3a8a'),
    'int':  ('#fce7f3', '#db2777', '#9d174d'),
    'note': ('#eef0f2', '#c3c7cc', '#4b5158'),
    'warn': ('#fde2e1', '#c62828', '#8e1b1b'),
}

def pin(name, cat, *tags):
    return (name, cat, list(tags))

def g(name, *tags):  # free GPIO
    return pin(name, 'free', *tags)

def b(name, *tags):  # GPIO already wired to an on-board part
    return pin(name, 'board', *tags)

def pw(name, *tags):
    return pin(name, 'pwr', *tags)

GND, NC = pin('GND', 'gnd'), pin('NC', 'nc')

# ---------------------------------------------------------------- pins
# Digital header, pin 1 = D0 (datasheet JDIGITAL). Listed here top of the picture first
# (SCL first, D0 last), each with its datasheet pin number.
DIGITAL_8 = [  # D7 .. D0
    (g('D7', ('port', 'PD7')), 8),
    (g('~D6', ('port', 'PD6'), ('tim', 'PWM OC0A')), 7),
    (g('~D5', ('port', 'PD5'), ('tim', 'PWM OC0B')), 6),
    (g('D4', ('port', 'PD4')), 5),
    (g('~D3', ('port', 'PD3'), ('tim', 'PWM OC2B'), ('int', 'INT1')), 4),
    (g('D2', ('port', 'PD2'), ('int', 'INT0')), 3),
    (b('D1', ('port', 'PD1'), ('use', 'USB TX'), ('com', 'UART TX'), ('warn', 'unplug to upload')), 2),
    (b('D0', ('port', 'PD0'), ('use', 'USB RX'), ('com', 'UART RX'), ('warn', 'unplug to upload')), 1),
]
DIGITAL_10 = [  # SCL .. D8
    (g('SCL', ('port', 'PC5'), ('com', 'I2C SCL'), ('note', '= A5')), 18),
    (g('SDA', ('port', 'PC4'), ('com', 'I2C SDA'), ('note', '= A4')), 17),
    (pin('AREF', 'dbg', ('note', 'ADC reference')), 16),
    (GND, 15),
    (b('D13', ('port', 'PB5'), ('use', 'LED L'), ('com', 'SPI SCK')), 14),
    (g('D12', ('port', 'PB4'), ('com', 'SPI MISO')), 13),
    (g('~D11', ('port', 'PB3'), ('tim', 'PWM OC2A'), ('com', 'SPI MOSI')), 12),
    (g('~D10', ('port', 'PB2'), ('tim', 'PWM OC1B'), ('com', 'SPI SS')), 11),
    (g('~D9', ('port', 'PB1'), ('tim', 'PWM OC1A')), 10),
    (g('D8', ('port', 'PB0')), 9),
]
# Power header (JANALOG pins 1-8) and analog header (pins 9-14), pin 1 = NC at the top.
POWER_8 = [
    (NC, 1),
    (pw('IOREF', ('note', 'logic level, 5 V')), 2),
    (pin('RESET', 'dbg', ('port', 'PC6'), ('note', 'active low')), 3),
    (pw('3.3V', ('note', 'max 50 mA')), 4),
    (pw('5V'), 5),
    (GND, 6),
    (GND, 7),
    (pw('VIN', ('warn', '7 to 12 V in')), 8),
]
ANALOG_6 = [
    (g('A0', ('port', 'PC0'), ('adc', 'ADC0'), ('note', 'D14')), 9),
    (g('A1', ('port', 'PC1'), ('adc', 'ADC1'), ('note', 'D15')), 10),
    (g('A2', ('port', 'PC2'), ('adc', 'ADC2'), ('note', 'D16')), 11),
    (g('A3', ('port', 'PC3'), ('adc', 'ADC3'), ('note', 'D17')), 12),
    (g('A4', ('port', 'PC4'), ('adc', 'ADC4'), ('com', 'I2C SDA'), ('note', 'D18')), 13),
    (g('A5', ('port', 'PC5'), ('adc', 'ADC5'), ('com', 'I2C SCL'), ('note', 'D19')), 14),
]

# Header blocks in the datasheet frame: X mm along the board from the connector end,
# Y mm from the digital-header edge. Each pin sits at X = x0 + i * 2.54.
PITCH = 2.54
BL, BW = 68.6, 53.4          # board length (X) and width (Y), mm
Y_DIG, Y_POW = 2.54, 50.8    # the two header rows
D0_X = 63.5                  # D0 and A5, 2500 mil from the connector end
BLOCKS = {
    'digital8':  (DIGITAL_8,  D0_X - 7 * PITCH, Y_DIG),              # D7 at 45.72 .. D0 at 63.5
    'digital10': (DIGITAL_10, D0_X - 7 * PITCH - 4.064 - 9 * PITCH, Y_DIG),  # SCL 18.8 .. D8 41.66
    'power':     (POWER_8,    D0_X - 5 * PITCH - 5.08 - 7 * PITCH, Y_POW),   # NC 27.94 .. VIN 45.72
    'analog':    (ANALOG_6,   D0_X - 5 * PITCH, Y_POW),              # A0 50.8 .. A5 63.5
}

FONT = "ui-monospace, 'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace"
ROW = 32
S = ROW / PITCH              # sketch pixels per mm
NAME_W = 62
CH = 7.3  # approx char width at 12px mono
W = 2200
BX = W / 2 - BW * S / 2      # board left edge
BY = 270                     # board top edge (USB overhangs above this)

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
    """Draw a pin's tags starting at x, going left (-1) or right (+1)."""
    for kind, label in p[2]:
        w = tag_w(label)
        fill, stroke, fg = TAG[kind]
        left = x - w if direction < 0 else x
        pill(left, cy - 10, w, 20, fill, stroke, r=4)
        text(left + w / 2, cy, label, 11.5, fg)
        x += direction * (w + 6)

def px(X, Y, view):
    """Board coordinates (mm) to picture pixels. Top view has the digital edge on the right."""
    return (BX + (BW - Y) * S if view == 'top' else BX + Y * S), BY + X * S

def header(name, view):
    rows, x0, yrow = BLOCKS[name]
    xs = px(x0, yrow, view)[0]
    n = len(rows)
    ya, yb = px(x0, yrow, view)[1], px(x0 + (n - 1) * PITCH, yrow, view)[1]
    pill(xs - 13, ya - 16, 26, yb - ya + 32, '#2b2f36', r=5)
    side = -1 if xs < BX + BW * S / 2 else 1
    edge = BX - 12 if side < 0 else BX + BW * S + 12
    for i, (p, num) in enumerate(rows):
        cy = ya + i * PITCH * S
        add(f'<circle cx="{xs:.1f}" cy="{cy:.1f}" r="8.5" fill="#d9a400"/>')
        text(xs, cy, str(num), 8.5, '#2b2f36', weight='800')
        cx = edge + side * (NAME_W / 2)
        add(f'<line x1="{xs + side * 13:.1f}" y1="{cy:.1f}" x2="{edge:.1f}" y2="{cy:.1f}" stroke="#9aa4ae" stroke-width="1.5"/>')
        name_pill(cx, cy, p)
        tags(cx + side * (NAME_W / 2 + 6), cy, p, side)

# ---------------------------------------------------------------- board sketch
OUTLINE = [(0, 0), (64.5, 0), (66.04, 1.6), (66.04, 12.7), (68.6, 15.4),
           (68.6, 48.3), (66.04, 51.0), (66.04, 53.4), (0, 53.4)]   # (X, Y) mm, read off the datasheet drawing
HOLES = [(15.24, 2.54), (66.04, 17.78), (66.04, 45.72), (14.0, 50.8)]
USB = (-6.35, 9.9, 9.4, 21.5)    # X0, X1, Y0, Y1
JACK = (-2.4, 9.9, 41.6, 50.6)

def rect(x0, x1, y0, y1, view, fill, stroke=None, r=3, dash=None):
    xa, ya = px(x0, y0, view)
    xb, yb = px(x1, y1, view)
    pill(min(xa, xb), min(ya, yb), abs(xb - xa), abs(yb - ya), fill, stroke, r=r, dash=dash)

def sketch(view):
    mirror = view == 'bottom'
    pts = ' '.join(f'{px(X, Y, view)[0]:.1f},{px(X, Y, view)[1]:.1f}' for X, Y in OUTLINE)
    dash = ' stroke-dasharray="8 6"' if mirror else ''
    add(f'<polygon points="{pts}" fill="{"#e6eef0" if mirror else "#cfe6ea"}" stroke="#4f8f9a" stroke-width="2"{dash} stroke-linejoin="round"/>')
    cxm = BX + BW * S / 2
    text(cxm, BY - 118, f'board, {view} view (to scale, 53.4 x 68.6 mm)', 13, '#4b5158')
    # USB-B and DC jack stick out past the edge, so they show from both sides
    rect(*USB[:2], *USB[2:], view, '#9aa4ae', r=4)
    text(*px(USB[1] - 8, (USB[2] + USB[3]) / 2, view), 'USB-B', 11, '#1f2328', weight='700')
    rect(*JACK[:2], *JACK[2:], view, '#2b2f36', r=4)
    text(*px(JACK[1] - 6, (JACK[2] + JACK[3]) / 2, view), 'DC jack', 11, '#ffffff', weight='700')
    for X, Y in HOLES:
        x, y = px(X, Y, view)
        add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.6 * S:.1f}" fill="#ffffff" stroke="#4f8f9a" stroke-width="1.5"/>')
    # headers as dark strips (the pins are drawn by header())
    if mirror:
        lines = ['Seen from below,', 'flipped left-to-right:', 'digital header on the left,',
                 'power and analog header', 'on the right.', '',
                 'The connectors are still', 'at the top. The chips,', 'LEDs and reset button', 'are on the other side.']
        for i, s_ in enumerate(lines):
            text(cxm, BY + 24 * S + i * 24, s_, 13, '#4b5158')
        return
    # components, schematic positions
    rect(0.4, 6.4, 0.4, 6.4, view, '#1f2328', r=3)
    text(*px(8.5, 3.4, view), 'RESET', 10.5, '#1f2328', weight='700')
    rect(16.2, 22.4, 5.2, 9.8, view, '#2b2f36', r=2)
    text(*px(24.2, 7.5, view), 'ICSP', 10.5, '#1f2328', weight='700')
    x, y = px(20.0, 18.8, view)
    pill(x - 32, y - 32, 64, 64, '#2b2f36', r=4)
    text(x, y - 8, 'ATmega', 11, '#ffffff', weight='800')
    text(x, y + 8, '16U2', 11, '#c3c7cc')
    text(x, y + 46, 'USB bridge', 10.5, '#4b5158')
    rect(28.5, 64.0, 33.8, 41.4, view, '#2b2f36', r=3)
    x, y = px(46.2, 37.6, view)
    add(f'<text transform="translate({x:.1f} {y:.1f}) rotate(-90)" font-family="{FONT}" font-size="16" font-weight="800" fill="#ffffff" text-anchor="middle" dominant-baseline="central">ATmega328P</text>')
    for Y, col in ((19.3, '#f08c00'), (16.6, '#f08c00'), (10.2, '#f08c00')):
        x, y = px(28.2, Y, view)
        add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{col}"/>')
    text(*px(31.4, 14.6, view), 'LEDs: L, TX, RX', 10.5, '#1f2328', weight='700')
    x, y = px(58.5, 16.9, view)
    add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#2e9d4b"/>')
    text(x, y + 18, 'ON', 10.5, '#1f2328', weight='700')
    text(cxm, BY + BL * S + 24, 'Chips, ICSP, reset button and LED positions are schematic.', 11.5, '#6b7178', weight='500')

VIEWS = {'top': 'top view (component side)', 'bottom': 'bottom view (solder side)'}
NOTES = [
    'The pin numbers are the datasheet\'s: JDIGITAL counts up from D0, JANALOG down from NC. Pin names are also printed on the board.',
    '~ marks the six PWM pins (D3, D5, D6, D9, D10, D11). D2 and D3 are the two external interrupt pins (INT0, INT1).',
    'D0 and D1 are the USB serial pins (UART RX and TX): they are shared with the USB bridge, so unplug wires from them to upload.',
    'A4 and A5 are the I2C pins SDA and SCL, repeated on the two extra header pins next to AREF.',
    'GPIOs are 5 V. Max 20 mA per I/O pin and 50 mA from the 3.3 V pin. D13 drives the on-board LED L.',
]

def draw(view):
    out.clear()
    board_bottom = BY + BL * S
    legend_y = board_bottom + 100
    H = legend_y + 150 + len(NOTES) * 30 + 50
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" width="{W}" height="{H:.0f}">')
    add(f'<rect width="{W}" height="{H:.0f}" fill="#ffffff"/>')
    text(60, 62, 'ARDUINO UNO R3', 34, '#1f2328', anchor='start', weight='800')
    text(60, 98, f'ATmega328P · A000066 · header pinout, {VIEWS[view]}', 16, '#4b5158', anchor='start')
    text(W - 60, 62, 'ENCS5140', 22, '#15803d', anchor='end', weight='800')
    text(W - 60, 92, 'encs5140.birzeit.me/setup/pinout', 13, '#4b5158', anchor='end')

    sketch(view)
    for name in BLOCKS:
        header(name, view)
    # header titles above the outer columns
    titles = {'power': ('Power and analog', 'JANALOG, pins 1-14'), 'digital': ('Digital', 'JDIGITAL, pins 1-18')}
    left = ('power', 'analog') if view == 'top' else ('digital',)
    for key, (t1, t2) in titles.items():
        is_left = (key == 'power') == (view == 'top')
        x = BX - 12 - NAME_W / 2 if is_left else BX + BW * S + 12 + NAME_W / 2
        text(x, BY - 52, t1, 18, '#1f2328', weight='800')
        text(x, BY - 30, t2, 12, '#6b7178')

    add(f'<rect x="0" y="{legend_y - 40:.0f}" width="{W}" height="{H - legend_y + 40:.0f}" fill="#f3f5f7"/>')
    items = [('gnd', 'Ground'), ('pwr', 'Power'), ('free', 'Free GPIO'),
             ('board', 'GPIO wired on the board'), ('dbg', 'Reset / reference'), ('nc', 'Not connected')]
    for i, (cat, lbl) in enumerate(items):
        x, y = 60 + (i // 3) * 330, legend_y + (i % 3) * 38
        pill(x, y - 11, 46, 22, CAT[cat][0])
        text(x + 62, y, lbl, 15, '#1f2328', anchor='start')
    tagitems = [('port', 'PD3', 'ATmega328P port pin'), ('adc', 'ADC4', 'Analog input'),
                ('tim', 'PWM OC2B', 'PWM output (timer pin)'), ('com', 'SPI MOSI', 'UART / I2C / SPI'),
                ('int', 'INT1', 'External interrupt'), ('use', 'LED L', 'On-board part'),
                ('warn', 'unplug to upload', 'Take care')]
    for i, (kind, sample, lbl) in enumerate(tagitems):
        x, y = 740 + (i // 3) * 480, legend_y + (i % 3) * 38
        fill, stroke, fg = TAG[kind]
        w = tag_w(sample)
        pill(x, y - 10, w, 20, fill, stroke, r=4)
        text(x + w / 2, y, sample, 11.5, fg)
        text(x + w + 14, y, lbl, 15, '#1f2328', anchor='start')
    for i, s in enumerate(NOTES):
        text(60, legend_y + 130 + i * 30, s, 14, '#1f2328', anchor='start')
    text(60, H - 30, "Source: Arduino UNO R3 datasheet and full pinout (A000066), docs.arduino.cc. Drawn for ENCS5140, Birzeit University.", 12, '#6b7178', anchor='start', weight='500')
    add('</svg>')
    return '\n'.join(out)

for view in VIEWS:
    path = f'{OUT_DIR}/uno-{view}.svg'
    open(path, 'w').write(draw(view))
    print('wrote', path)
