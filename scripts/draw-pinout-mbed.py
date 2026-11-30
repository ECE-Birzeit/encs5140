"""Draws the mbed LPC1768 module's 40 DIP pins as SVGs, top and bottom view.

Pin names and order: the classic mbed LPC1768 pinout as printed in the manual's Figure 1
(public/images/exp6/mbed-pinout.png): pins 1-20 down the left edge, pins 40-21 up the right edge,
USB connector at the top.
Pin-to-MCU mapping (p5 .. p30, LED1 .. LED4, USBTX, USBRX): Arm's archived mbed-os,
targets/TARGET_NXP/TARGET_LPC176X/TARGET_MBED_LPC1768/PinNames.h
  https://github.com/ARMmbed/mbed-os/blob/mbed-os-5.15/targets/TARGET_NXP/TARGET_LPC176X/TARGET_MBED_LPC1768/PinNames.h
LPC1768 ADC / DAC / PWM / CAN functions: NXP LPC176x user manual UM10360 (pin function tables).
What the didactic board connects to each pin: the board schematic in the manual
(public/images/exp6/didactic-schematic.png) and experiments/exp6-mbed.md.
The drawing style follows encs4110's scripts/draw-pinout.py, so the lab sites match.

Scale: the pins are at the real 0.1 inch (2.54 mm) pitch. Arm's archived documentation on GitHub
carries no mechanical drawing of the module, so the board outline, the USB connector, the reset
button, the chip and the LEDs are drawn schematically (the row spacing and outline are
approximate, not from an official drawing).

Run from the repo root:  python3 scripts/draw-pinout-mbed.py
Writes public/images/pinout/mbed-top.svg and mbed-bottom.svg."""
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
}
TAG = {  # tag kind -> (fill, stroke, text)
    'use':  ('#d7f1ec', '#0f8f80', '#0b5f55'),
    'adc':  ('#fde9a8', '#d9a400', '#6b5100'),
    'tim':  ('#ffffff', '#f08c00', '#a35e00'),
    'com':  ('#e6e3fb', '#7b6fd6', '#40368f'),
    'i2c':  ('#dbeafe', '#2563eb', '#1e3a8a'),
    'can':  ('#dcf5dc', '#2e9d4b', '#1b5e2f'),
    'note': ('#eef0f2', '#c3c7cc', '#4b5158'),
    'warn': ('#fde2e1', '#c62828', '#8e1b1b'),
}

def pin(name, cat, *tags):
    return (name, cat, list(tags))

def g(name, *tags):  # free GPIO
    return pin(name, 'free', *tags)

def b(name, *tags):  # pin wired to a part on the didactic board
    return pin(name, 'board', *tags)

# Pin 1 first. LPC port pin as 'note' tag, then the mbed-library functions from the manual's figure,
# then what the didactic board wires to it.
LEFT = [
    pin('GND', 'gnd', ('note', '0 V')),
    pin('VIN', 'pwr', ('note', '4.5-9 V in'), ('use', 'from regulator')),
    pin('VB', 'pwr', ('note', 'RTC battery')),
    pin('nR', 'dbg', ('note', 'reset, active low')),
    b('p5', ('note', 'P0.9'), ('com', 'SPI mosi'), ('use', 'SW1')),
    b('p6', ('note', 'P0.8'), ('com', 'SPI miso'), ('use', 'SW2')),
    b('p7', ('note', 'P0.7'), ('com', 'SPI sck'), ('use', 'SW3')),
    b('p8', ('note', 'P0.6'), ('use', 'motor FLAG')),
    b('p9', ('note', 'P0.0'), ('com', 'Serial tx'), ('i2c', 'I2C sda'), ('use', 'I2C connector')),
    b('p10', ('note', 'P0.1'), ('com', 'Serial rx'), ('i2c', 'I2C scl'), ('use', 'I2C connector')),
    b('p11', ('note', 'P0.18'), ('com', 'SPI mosi'), ('use', 'motor DIR')),
    b('p12', ('note', 'P0.17'), ('com', 'SPI miso'), ('use', 'motor BRAKE')),
    b('p13', ('note', 'P0.15'), ('com', 'Serial tx'), ('com', 'SPI sck'), ('use', 'encoder SA')),
    b('p14', ('note', 'P0.16'), ('com', 'Serial rx'), ('use', 'encoder SB')),
    b('p15', ('note', 'P0.23'), ('adc', 'AnalogIn'), ('use', 'motor CURR sense')),
    b('p16', ('note', 'P0.24'), ('adc', 'AnalogIn'), ('use', 'A_IN (BNC)')),
    b('p17', ('note', 'P0.25'), ('adc', 'AnalogIn'), ('use', 'C_IN')),
    b('p18', ('note', 'P0.26'), ('adc', 'AnalogIn'), ('adc', 'AnalogOut'), ('use', 'A_OUT')),
    b('p19', ('note', 'P1.30'), ('adc', 'AnalogIn'), ('use', 'POT 1')),
    b('p20', ('note', 'P1.31'), ('adc', 'AnalogIn'), ('use', 'POT 2')),
]
RIGHT = [  # pin 40 first, going down to pin 21
    pin('VOUT', 'pwr', ('note', '3.3 V out'), ('use', 'board 3.3 V rail')),
    pin('VU', 'pwr', ('note', '5 V from USB'), ('use', 'to 5 V selector')),
    pin('IF-', 'dbg', ('warn', 'reserved, leave open')),
    pin('IF+', 'dbg', ('warn', 'reserved, leave open')),
    b('RD-', ('com', 'Ethernet'), ('use', 'RJ45')),
    b('RD+', ('com', 'Ethernet'), ('use', 'RJ45')),
    b('TD-', ('com', 'Ethernet'), ('use', 'RJ45')),
    b('TD+', ('com', 'Ethernet'), ('use', 'RJ45')),
    b('D-', ('com', 'USB host'), ('use', 'USB-A')),
    b('D+', ('com', 'USB host'), ('use', 'USB-A')),
    b('p30', ('note', 'P0.4'), ('can', 'CAN rd'), ('use', 'RJ45 LED (R2)')),
    b('p29', ('note', 'P0.5'), ('can', 'CAN td'), ('use', 'RJ45 LED (R1)')),
    b('p28', ('note', 'P0.10'), ('com', 'Serial tx'), ('i2c', 'I2C sda'), ('use', 'LCD RS')),
    b('p27', ('note', 'P0.11'), ('com', 'Serial rx'), ('i2c', 'I2C scl'), ('use', 'LCD E')),
    b('p26', ('note', 'P2.0'), ('tim', 'PwmOut'), ('use', 'LCD D4')),
    b('p25', ('note', 'P2.1'), ('tim', 'PwmOut'), ('use', 'LCD D5')),
    b('p24', ('note', 'P2.2'), ('tim', 'PwmOut'), ('use', 'LCD D6')),
    b('p23', ('note', 'P2.3'), ('tim', 'PwmOut'), ('use', 'LCD D7')),
    b('p22', ('note', 'P2.4'), ('tim', 'PwmOut'), ('use', 'TOP connector')),
    b('p21', ('note', 'P2.5'), ('tim', 'PwmOut'), ('use', 'motor PWM')),
]
# Header pin numbers as printed: left 1..20, right 40..21.
LNUM = list(range(1, 21))
RNUM = list(range(40, 20, -1))

FONT = "ui-monospace, 'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace"
ROW = 40          # 0.1 inch pitch drawn at 40 px
TOP = 200
NAME_W = 62
CH = 7.3
W = 2200
CX = W / 2
HALF = 180        # half the spacing between the two pin rows (about 0.9 inch / 2, schematic)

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
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{r}" fill="{fill}"{s}/>')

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

def column(x, pins, nums, side):
    """One header row of 20 pins. side -1: labels to the left; +1: labels to the right."""
    y0, y1 = TOP - 16, TOP + 19 * ROW + 16
    pill(x - 11, y0, 22, y1 - y0, '#2b2f36', r=5)
    for i in range(20):
        cy = TOP + i * ROW
        if nums[i] in (1, 40):
            add(f'<rect x="{x - 7:.1f}" y="{cy - 7:.1f}" width="14" height="14" fill="#d9a400"/>')
        else:
            add(f'<circle cx="{x:.1f}" cy="{cy}" r="6.5" fill="#d9a400"/>')
        text(x, cy, str(nums[i]), 7.5, '#2b2f36', weight='800')
        nx = x + side * (11 + 10 + NAME_W / 2)
        name_pill(nx, cy, pins[i])
        tags(nx + side * (NAME_W / 2 + 6), cy, pins[i], side)

def sketch(view):
    """Schematic of the module between the two pin rows (not an official drawing)."""
    mirror = view == 'bottom'
    x0, x1 = CX - HALF - 26, CX + HALF + 26
    y0, y1 = TOP - 46, TOP + 19 * ROW + 46
    pill(x0, y0, x1 - x0, y1 - y0, '#1f3a8a' if not mirror else '#e3e6f0', '#16295f' if not mirror else '#9aa0b8',
         r=8, dash='8 6' if mirror else None)
    text(CX, y0 - 40, f'module, {view} view (schematic, not to scale)', 13, '#4b5158')
    # USB mini-B (programming and serial), sticks out of the top edge, seen from both sides
    pill(CX - 38, y0 - 22, 76, 56, '#9aa4ae', r=5)
    text(CX, y0 + 52, 'USB', 11, '#1f2328' if mirror else '#ffffff', weight='700')
    if mirror:
        lines = ['Seen from below,', 'flipped left-to-right:', 'pins 40 to 21 on the left,',
                 'pins 1 to 20 on the right.', '', 'USB connector at the top.', '',
                 'Chip, reset button and', 'LEDs are on the', 'other side.']
        for i, s_ in enumerate(lines):
            text(CX, TOP + 200 + i * 24, s_, 13, '#4b5158')
        return
    # reset button
    add(f'<rect x="{CX - 26}" y="{TOP + 150}" width="52" height="52" rx="6" fill="#d8dce6"/>')
    add(f'<circle cx="{CX}" cy="{TOP + 176}" r="15" fill="#2563eb"/>')
    text(CX, TOP + 222, 'RESET', 11, '#ffffff', weight='700')
    # LPC1768 chip
    pill(CX - 70, TOP + 260, 140, 140, '#12141a', r=4)
    text(CX, TOP + 316, 'LPC1768', 16, '#ffffff', weight='800')
    text(CX, TOP + 340, 'Cortex-M3', 12, '#c3c7cc')
    text(CX, TOP + 360, '100 MHz', 12, '#c3c7cc')
    # four user LEDs along the bottom edge
    ly = TOP + 19 * ROW + 12
    for i, (nm, pt) in enumerate((('LED1', 'P1.18'), ('LED2', 'P1.20'), ('LED3', 'P1.21'), ('LED4', 'P1.23'))):
        lx = CX - 105 + i * 70
        pill(lx - 17, ly - 8, 34, 16, '#f2d04b', r=3)
        text(lx, ly - 22, nm, 11, '#ffffff', weight='700')
        text(lx, ly + 22, pt, 9.5, '#c9d2ee')
    text(CX, TOP + 19 * ROW + 66, 'four user LEDs', 11, '#4b5158')

VIEWS = {'top': 'top view (component side)', 'bottom': 'bottom view (pin side)'}
NOTES = [
    'Pins 1 to 20 run down the left edge and pins 40 to 21 up the right edge, with the USB connector at the top. Pin 1 (GND) is the square pad.',
    'Teal pins are wired to a part on the BZU didactic board (named in the green tag). Check that tag before you connect anything else to the pin.',
    'GPIO is 3.3 V. Do not apply more than 3.3 V to a pin. IF- and IF+ are reserved: leave them unconnected.',
    'PwmOut p21 to p26 share one period. AnalogOut (DAC) is p18 only. p27/p28 are also the LCD E and RS lines on the didactic board.',
]

def draw(view):
    out.clear()
    legend_y = TOP + 19 * ROW + 130
    H = legend_y + 150 + len(NOTES) * 30 + 50
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
    add(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    text(60, 62, 'mbed LPC1768', 34, '#1f2328', anchor='start', weight='800')
    text(60, 98, f'NXP LPC1768 · 40-pin DIP, {VIEWS[view]}', 16, '#4b5158', anchor='start')
    text(W - 60, 62, 'ENCS5140', 22, '#15803d', anchor='end', weight='800')
    text(W - 60, 92, 'encs5140.birzeit.me/setup/pinout', 13, '#4b5158', anchor='end')

    if view == 'top':
        column(CX - HALF, LEFT, LNUM, -1)
        column(CX + HALF, RIGHT, RNUM, +1)
    else:
        column(CX - HALF, RIGHT, RNUM, -1)
        column(CX + HALF, LEFT, LNUM, +1)
    sketch(view)

    add(f'<rect x="0" y="{legend_y - 40}" width="{W}" height="{H - legend_y + 40}" fill="#f3f5f7"/>')
    items = [('gnd', 'Ground'), ('pwr', 'Power'),
             ('board', 'Wired on the didactic board'), ('dbg', 'Reset / reserved')]
    for i, (cat, lbl) in enumerate(items):
        x, y = 60 + (i // 3) * 400, legend_y + (i % 3) * 38
        pill(x, y - 11, 46, 22, CAT[cat][0])
        text(x + 62, y, lbl, 15, '#1f2328', anchor='start')
    tagitems = [('use', 'POT 1', 'Didactic board part'), ('adc', 'AnalogIn', 'ADC / DAC'),
                ('tim', 'PwmOut', 'PWM output'), ('com', 'Serial tx', 'Serial / SPI / Ethernet / USB'),
                ('i2c', 'I2C sda', 'I2C'), ('can', 'CAN rd', 'CAN'),
                ('note', 'P0.9', 'LPC1768 port pin'), ('warn', 'reserved', 'Take care')]
    for i, (kind, sample, lbl) in enumerate(tagitems):
        x, y = 900 + (i // 3) * 440, legend_y + (i % 3) * 38
        fill, stroke, fg = TAG[kind]
        w = tag_w(sample)
        pill(x, y - 10, w, 20, fill, stroke, r=4)
        text(x + w / 2, y, sample, 11.5, fg)
        text(x + w + 14, y, lbl, 15, '#1f2328', anchor='start')
    for i, s in enumerate(NOTES):
        text(60, legend_y + 130 + i * 30, s, 14, '#1f2328', anchor='start')
    text(60, H - 30, "Source: mbed-os PinNames.h (mbed LPC1768 target), NXP UM10360, and the ENCS5140 Experiment 6 manual. Outline schematic. Drawn for ENCS5140, Birzeit University.", 12, '#6b7178', anchor='start', weight='500')
    add('</svg>')
    return '\n'.join(out)

for view in VIEWS:
    path = f'{OUT_DIR}/mbed-{view}.svg'
    open(path, 'w').write(draw(view))
    print('wrote', path)
