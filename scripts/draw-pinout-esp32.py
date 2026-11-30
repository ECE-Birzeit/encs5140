"""Draws the 38-pin ESP32-WROOM-32 DevKit's two pin headers as SVGs, top and bottom view.

Pin data (names, order, ADC / touch / DAC functions, flash pins, buttons):
  Espressif, ESP32-DevKitC V4 Getting Started Guide, "Header Block" tables J2 and J3.
  https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html
  (older revision of the same guide: https://docs.espressif.com/projects/esp-idf/en/v4.4.8/esp32/hw-reference/esp32/get-started-devkitc.html)
Strapping pins (GPIO0, GPIO2, MTDI = GPIO12, MTDO = GPIO15, GPIO5), Table 3 of the
  ESP32-WROOM-32 datasheet, https://documentation.espressif.com/esp32-wroom-32_datasheet_en.pdf
SPI / I2C / UART / RTC / SD labels and the "GPIO pins are not 5 V tolerant" warning: the manual's own
  figure (uPesy "ESP32 Wroom DevKit Full Pinout", public/images/exp8/esp32-pinout.png), which agrees
  with Espressif on every pin name and position.
Board outline and header positions, to scale: Espressif, ESP32-DevKitC V4 Dimensions drawing,
  https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf
  (27.94 x 48.26 mm, header rows 25.40 mm apart, pitch 2.54 mm, 1.27 mm from the edges,
  antenna end 6.04 mm beyond the board edge). Module size 18.00 x 25.50 mm: ESP32-WROOM-32 datasheet.
  The EN / BOOT buttons, USB connector and USB-UART chip are placed by reading the dimensions drawing
  (approximate, a fraction of a millimetre); the module is drawn as a plain rectangle.
The drawing style follows encs4101's scripts/draw-pinouts.py, so the lab sites match.

Pin 1 of both headers is at the antenna end. J2 is the left header and J3 the right header in the top view,
with the USB connector at the bottom. The bottom view flips the board left-to-right.

Run from the repo root:  python3 scripts/draw-pinout-esp32.py
Writes public/images/pinout/esp32-top.svg and esp32-bottom.svg."""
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
    'use':   ('#d7f1ec', '#0f8f80', '#0b5f55'),
    'adc':   ('#fde9a8', '#d9a400', '#6b5100'),
    'touch': ('#fce7f3', '#db2777', '#9d174d'),
    'dac':   ('#dbeafe', '#2563eb', '#1e3a8a'),
    'com':   ('#e6e3fb', '#7b6fd6', '#40368f'),
    'note':  ('#eef0f2', '#c3c7cc', '#4b5158'),
    'warn':  ('#fde2e1', '#c62828', '#8e1b1b'),
}

def pin(name, cat, *tags):
    return (name, cat, list(tags))

def g(n, *tags):  # free GPIO
    return pin(f'GPIO{n}', 'free', *tags)

def b(n, *tags):  # GPIO wired to an on-board part
    return pin(f'GPIO{n}', 'board', *tags)

def fl(n, label):  # SPI flash pin: do not use
    return pin(f'GPIO{n}', 'nc', ('note', label), ('warn', 'flash: do not use'))

def a1(n): return ('adc', f'ADC1_{n}')
def a2(n): return ('adc', f'ADC2_{n}')
def tc(n): return ('touch', f'TOUCH{n}')
def rtc(n): return ('note', f'RTC{n}')
def sd(s): return ('note', s)

GND = pin('GND', 'gnd')
INPUT_ONLY = ('warn', 'input only')
STRAP = ('warn', 'strapping')

# Left header J2, pin 1 (antenna end) first.
J2 = [
    pin('3V3', 'pwr'),
    pin('EN', 'dbg', ('use', 'EN button'), ('note', 'reset')),
    g(36, INPUT_ONLY, a1(0), rtc(0), ('note', 'VP')),
    g(39, INPUT_ONLY, a1(3), rtc(3), ('note', 'VN')),
    g(34, INPUT_ONLY, a1(6), rtc(4)),
    g(35, INPUT_ONLY, a1(7), rtc(5)),
    g(32, a1(4), tc(9), rtc(9)),
    g(33, a1(5), tc(8), rtc(8)),
    g(25, a2(8), ('dac', 'DAC1'), rtc(6)),
    g(26, a2(9), ('dac', 'DAC2'), rtc(7)),
    g(27, a2(7), tc(7), rtc(17)),
    g(14, ('com', 'HSPI_CLK'), a2(6), tc(6), rtc(16), sd('SD_CLK')),
    g(12, STRAP, ('com', 'HSPI_MISO'), a2(5), tc(5), rtc(15), sd('SD_DAT2')),
    GND,
    g(13, ('com', 'HSPI_MOSI'), a2(4), tc(4), rtc(14), sd('SD_DAT3')),
    fl(9, 'SD2'),
    fl(10, 'SD3'),
    fl(11, 'CMD'),
    pin('5V', 'pwr'),
]

# Right header J3.
J3 = [
    GND,
    g(23, ('com', 'VSPI_MOSI')),
    g(22, ('com', 'I2C SCL')),
    b(1, ('use', 'USB serial TX'), ('com', 'U0TXD')),
    b(3, ('use', 'USB serial RX'), ('com', 'U0RXD')),
    g(21, ('com', 'I2C SDA')),
    GND,
    g(19, ('com', 'VSPI_MISO')),
    g(18, ('com', 'VSPI_CLK')),
    g(5, STRAP, ('com', 'VSPI_CS')),
    g(17, ('com', 'U2TXD'), ('note', 'not on WROVER')),
    g(16, ('com', 'U2RXD'), ('note', 'not on WROVER')),
    g(4, a2(0), tc(0), rtc(10), sd('SD_DAT1')),
    b(0, ('use', 'BOOT button'), STRAP, a2(1), tc(1), rtc(11)),
    b(2, ('use', 'LED on some boards'), STRAP, a2(2), tc(2), rtc(12), sd('SD_DAT0')),
    g(15, STRAP, ('com', 'HSPI_CS'), a2(3), tc(3), rtc(13), sd('SD_CMD')),
    fl(8, 'SD1'),
    fl(7, 'SD0'),
    fl(6, 'CLK'),
]
assert len(J2) == len(J3) == 19

FONT = "ui-monospace, 'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace"
ROW = 32
TOP = 290          # y of pin 1
NAME_W = 62
CH = 7.3  # approx char width at 12px mono
W = 2000
S = ROW / 2.54     # pixels per mm (pin pitch 2.54 mm = one row)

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

def header(cx, rows, label, side):
    """A 1x19 header at column centre cx, pin 1 at the top; pin names go outward on `side`."""
    n = len(rows)
    y0, y1 = TOP - 18, TOP + (n - 1) * ROW + 18
    pill(cx - 13, y0, 26, y1 - y0, '#2b2f36', r=6)
    text(cx + side * 18, y0 - 22, label, 18, '#1f2328', anchor='end' if side < 0 else 'start', weight='800')
    for i, p in enumerate(rows):
        cy = TOP + i * ROW
        if i == 0:  # pin 1 is the square pad
            add(f'<rect x="{cx - 7:.1f}" y="{cy - 7:.1f}" width="14" height="14" fill="#d9a400"/>')
        else:
            add(f'<circle cx="{cx:.1f}" cy="{cy}" r="6.5" fill="#d9a400"/>')
        text(cx, cy, str(i + 1), 7.5, '#2b2f36', weight='800')
        px = cx + side * (13 + 10 + NAME_W / 2)
        name_pill(px, cy, p)
        tags(px + side * (NAME_W / 2 + 6), cy, p, side)

# ---------------------------------------------------------------- board sketch (to scale)
BW, BH = 27.94, 48.26      # mm
ROWS_X = 25.40             # mm between the two header rows
MOD_W, MOD_L, ANT = 18.00, 25.50, 6.04   # mm: module, antenna overhang beyond the board edge
# Parts read off Espressif's dimensions drawing: (x, y) in mm from the board's top-left corner (approximate).
EN_BTN, BOOT_BTN, USB, BRIDGE = (5.98, 44.2), (22.5, 44.2), (13.6, 45.8), (14.0, 36.2)

def sketch(view):
    mirror = view == 'bottom'
    bw, bh = BW * S, BH * S
    bx = (W - bw) / 2
    by = TOP - (1.27 * S)   # pin 1 is 1.27 mm below the top edge
    def at(xmm, ymm):
        x = BW - xmm if mirror else xmm
        return bx + x * S, by + ymm * S
    dash = '8 6' if mirror else None
    pill(bx, by, bw, bh, '#e8eef5' if not mirror else '#f0f3f7', '#9fb3c8', r=14, dash=dash)
    text(bx + bw / 2, by + bh + 34, f'board, {view} view (to scale, 27.94 x 48.26 mm)', 13, '#4b5158')

    # USB connector sticks out past the bottom edge, so it shows from both sides
    x, y = at(*USB)
    pill(x - 4 * S, y - 3.7 * S, 8 * S, 7.4 * S, '#9aa4ae' if not mirror else '#c3c7cc', r=4)
    text(x, y - 4.9 * S, 'micro USB', 11, '#1f2328')

    if mirror:
        lines = ['Seen from below,', 'flipped left-to-right:', 'J3 is on the left,', 'J2 on the right.',
                 '', 'Pin 1 is still at', 'the antenna end.', '', 'Module, buttons and', 'chips are on the', 'other side.']
        for i, s_ in enumerate(lines):
            text(bx + bw / 2, by + 150 + i * 24, s_, 13, '#4b5158')
        return

    # Module: 18.00 x 25.50 mm, the antenna end 6.04 mm past the top edge
    mx, my = bx + (BW - MOD_W) / 2 * S, by - ANT * S
    pill(mx, my, MOD_W * S, MOD_L * S, '#2b2f36', r=3)
    pill(mx, my, MOD_W * S, ANT * S, '#c3c7cc', r=3)
    text(mx + MOD_W * S / 2, my + ANT * S / 2, 'antenna', 11, '#1f2328')
    text(mx + MOD_W * S / 2, my + (ANT + 6) * S, 'ESP32-WROOM-32', 14, '#ffffff', weight='800')
    text(mx + MOD_W * S / 2, my + (ANT + 6) * S + 20, 'Wi-Fi, Bluetooth,', 10.5, '#c3c7cc')
    text(mx + MOD_W * S / 2, my + (ANT + 6) * S + 35, 'dual core 240 MHz', 10.5, '#c3c7cc')

    # USB-UART bridge
    x, y = at(*BRIDGE)
    pill(x - 3 * S, y - 3 * S, 6 * S, 6 * S, '#2b2f36', r=3)
    text(x, y - 7, 'USB-', 10, '#ffffff', weight='700')
    text(x, y + 7, 'UART', 10, '#ffffff', weight='700')
    # Buttons
    for (px, py), l1, l2 in ((EN_BTN, 'EN', 'reset'), (BOOT_BTN, 'BOOT', 'GPIO0')):
        x, y = at(px, py)
        pill(x - 2.2 * S, y - 3.4 * S, 4.4 * S, 6.8 * S, '#1f2328', r=4)
        text(x, y - 3.4 * S - 24, l1, 11, '#1f2328', weight='800')
        text(x, y - 3.4 * S - 10, l2, 10, '#4b5158')
    text(bx + bw / 2, by + 27.4 * S, 'Power LED near the USB end.', 11, '#4b5158')
    text(bx + bw / 2, by + 27.4 * S + 16, 'LED on GPIO2: uPesy and', 11, '#4b5158')
    text(bx + bw / 2, by + 27.4 * S + 32, 'clone boards only.', 11, '#4b5158')

VIEWS = {'top': 'top view (component side)', 'bottom': 'bottom view (solder side)'}
NOTES = [
    'Pin 1 is at the antenna end; pin names are printed on the board. Left header J2, right header J3 (top view, USB at the bottom).',
    'GPIO6 to GPIO11 are wired to the module\'s SPI flash. Do not use them: the board stops working.',
    'GPIO34, 35, 36 and 39 are input only, with no internal pull-up or pull-down.',
    'Strapping pins (GPIO0, 2, 5, 12, 15) set the boot mode: GPIO0 LOW at reset = download mode; keep GPIO12 LOW at reset.',
    'ADC2 pins cannot be read while Wi-Fi is on (Blynk). Use ADC1 pins (GPIO32 to 36, 39) then. Any output pin can do PWM (LEDC).',
    'The 5V pin is USB power. 3V3 is the 3.3 V regulator output. Do not power the board from two sources at once.',
]

def draw(view):
    out.clear()
    n = len(J2)
    legend_y = TOP + n * ROW + 80
    H = legend_y + 180 + len(NOTES) * 30 + 60
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
    add(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    text(60, 62, 'ESP32 DevKit', 34, '#1f2328', anchor='start', weight='800')
    text(60, 98, f'ESP32-WROOM-32 · 38-pin DevKitC layout · header pinout, {VIEWS[view]}', 16, '#4b5158', anchor='start')
    text(W - 60, 62, 'ENCS5140', 22, '#15803d', anchor='end', weight='800')
    text(W - 60, 92, 'encs5140.birzeit.me/setup/pinout', 13, '#4b5158', anchor='end')

    sketch(view)  # first, so the header pins draw on top of it
    bw = BW * S
    lx = (W - bw) / 2 + 1.27 * S
    rx = lx + ROWS_X * S
    if view == 'top':
        header(lx, J2, 'J2 (left edge)', -1)
        header(rx, J3, 'J3 (right edge)', +1)
    else:
        header(lx, J3, 'J3 (left edge from below)', -1)
        header(rx, J2, 'J2 (right edge from below)', +1)

    # Legend
    add(f'<rect x="0" y="{legend_y - 40}" width="{W}" height="{H - legend_y + 40}" fill="#f3f5f7"/>')
    items = [('gnd', 'Ground'), ('pwr', 'Power'), ('free', 'Free GPIO'),
             ('board', 'GPIO wired on the board'), ('dbg', 'Reset (EN)'), ('nc', 'Flash: do not use')]
    for i, (cat, lbl) in enumerate(items):
        x, y = 60 + (i // 3) * 330, legend_y + (i % 3) * 38
        pill(x, y - 11, 46, 22, CAT[cat][0])
        text(x + 62, y, lbl, 15, '#1f2328', anchor='start')
    tagitems = [('use', 'BOOT button', 'On-board part'), ('adc', 'ADC1_4', 'ADC channel'),
                ('touch', 'TOUCH9', 'Touch sensor'), ('dac', 'DAC1', 'DAC output'),
                ('com', 'VSPI_MOSI', 'SPI / I2C / UART'), ('note', 'RTC9', 'RTC / SD card function'),
                ('warn', 'input only', 'Take care')]
    for i, (kind, sample, lbl) in enumerate(tagitems):
        x, y = 740 + (i // 4) * 440, legend_y + (i % 4) * 38
        fill, stroke, fg = TAG[kind]
        w = tag_w(sample)
        pill(x, y - 10, w, 20, fill, stroke, r=4)
        text(x + w / 2, y, sample, 11.5, fg)
        text(x + w + 14, y, lbl, 15, '#1f2328', anchor='start')
    text(60, legend_y + 160, 'GPIO pins are 3.3 V and are not 5 V tolerant: never connect a 5 V signal.', 15, '#c62828', anchor='start', weight='700')
    for i, s in enumerate(NOTES):
        text(60, legend_y + 194 + i * 30, s, 14, '#1f2328', anchor='start')
    text(60, H - 30, 'Source: Espressif ESP32-DevKitC V4 user guide and dimensions drawing; ESP32-WROOM-32 datasheet; uPesy pinout figure. Drawn for ENCS5140, Birzeit University.', 12, '#6b7178', anchor='start', weight='500')
    add('</svg>')
    return '\n'.join(out)

for view in VIEWS:
    path = f'{OUT_DIR}/esp32-{view}.svg'
    open(path, 'w').write(draw(view))
    print('wrote', path)
