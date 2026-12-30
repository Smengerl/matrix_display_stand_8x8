#!/usr/bin/env python3
"""Writes schematic.svg next to this file. Change the wiring here, then run: python3 schematics/schematic.py"""
from pathlib import Path
from xml.sax.saxutils import escape

W, H = 1100, 640
RED, BLACK, GREEN = '#c62828', '#222', '#2e7d32'
out = []


def add(tag, _text=None, **attrs):
    a = ' '.join(f'{k.rstrip("_").replace("_", "-")}="{v}"' for k, v in attrs.items())
    out.append(f'<{tag} {a}/>' if _text is None else f'<{tag} {a}>{escape(_text)}</{tag}>')


def text(x, y, s, size=14, anchor='start', fill=BLACK, weight='normal'):
    add('text', s, x=x, y=y, font_size=size, text_anchor=anchor, fill=fill, font_weight=weight)


def box(x, y, w, h, fill='none', stroke=BLACK, width=2, dash=None):
    extra = {'stroke_dasharray': dash} if dash else {}
    add('rect', x=x, y=y, width=w, height=h, rx=4, fill=fill, stroke=stroke, stroke_width=width, **extra)


def wire(points, color=BLACK, width=3.5):
    add('polyline', points=' '.join(f'{x},{y}' for x, y in points), fill='none', stroke=color, stroke_width=width)


def pad(x, y):
    add('circle', cx=x, cy=y, r=5, fill='#fff', stroke='#a07800', stroke_width=2.5)


# ---------------------------------------------------------------- ESP32 DevKit V1, 30 pins
ESP_X, ESP_W = 800, 220
LEFT = ['EN', 'VP', 'VN', 'D34', 'D35', 'D32', 'D33', 'D25', 'D26', 'D27', 'D14', 'D12', 'D13', 'GND', 'VIN']
RIGHT = ['D23', 'D22', 'TX0', 'RX0', 'D21', 'D19', 'D18', 'D5', 'TX2', 'RX2', 'D4', 'D2', 'D15', 'GND', '3V3']
TOP, STEP = 110, 30
# seen from the component side, USB socket at the bottom; the used pins point to the matrix
box(ESP_X, TOP - 40, ESP_W, 15 * STEP + 70, fill='#1f2933')
box(ESP_X + 60, TOP, 100, 130, fill='#b8c0c8', stroke='#8a939c')
text(ESP_X + 110, TOP + 70, 'ESP32', 16, 'middle', weight='bold')
box(ESP_X + 80, TOP + 15 * STEP + 2, 60, 34, fill='#d5d9dd', stroke='#8a939c')
text(ESP_X + 110, TOP + 15 * STEP + 24, 'USB', 13, 'middle')
text(ESP_X + ESP_W / 2, TOP - 55, 'ESP32 DevKit V1, 30 pins (in the base)', 16, 'middle', weight='bold')
pins = {}
for i, (l, r) in enumerate(zip(LEFT, RIGHT)):
    y = TOP + 10 + i * STEP
    pins[l] = (ESP_X, y)
    pad(ESP_X, y)
    pad(ESP_X + ESP_W, y)
    used = l in ('D32', 'GND', 'VIN')
    text(ESP_X + 12, y + 5, l, 13, fill='#ffd54f' if used else '#fff', weight='bold' if used else 'normal')
    text(ESP_X + ESP_W - 12, y + 5, r, 13, 'end', fill='#fff')

# ---------------------------------------------------------------- LED matrix, seen from the back
MX, MY, MS = 50, 110, 340
box(MX, MY, MS, MS, fill='#1f2933')
text(MX + MS / 2, MY - 15, 'WS2812B 8 x 8 matrix, back side', 16, 'middle', weight='bold')
for x in (MX + 45, MX + MS - 45):
    for y in (MY + 30, MY + MS / 2, MY + MS - 30):
        add('circle', cx=x, cy=y, r=8, fill='#fff', stroke='#a07800', stroke_width=2.5)
inputs = {'5V': MY + 150, 'DIN': MY + 200, 'GND': MY + 250}
for name, y in inputs.items():
    pad(MX + MS - 12, y)
    text(MX + MS - 26, y + 5, name, 14, 'end', fill='#fff', weight='bold')
for i, name in enumerate(('5V', 'DOUT', 'GND')):
    y = MY + 150 + 50 * i
    pad(MX + 12, y)
    text(MX + 26, y + 5, name, 13, fill='#9aa5b1')
text(MX + MS / 2, MY + MS - 25, 'use the IN side; OUT stays free', 13, 'middle', fill='#9aa5b1')

# ---------------------------------------------------------------- plug connector and wires
PX = 570
box(PX - 45, 195, 90, 200, fill='#fafafa', stroke='#555', dash='7 4')
box(PX - 32, 210, 30, 170, fill='#e0e0e0')
box(PX + 2, 210, 30, 170, fill='#e0e0e0')
text(PX, 170, '3-pin plug connector', 15, 'middle', weight='bold')
text(PX, 188, 'to take base and frame apart', 13, 'middle')
ends = {'VIN': ('5V', RED, 750, 235), 'D32': ('DIN', GREEN, 730, 295), 'GND': ('GND', BLACK, 770, 355)}
for esp, (matrix, color, bend, y) in ends.items():
    ex, ey = pins[esp]
    mbend = {'5V': 480, 'DIN': 460, 'GND': 440}[matrix]
    mx, my = MX + MS - 12, inputs[matrix]
    wire([(mx, my), (mbend, my), (mbend, y), (PX - 32, y)], color)
    wire([(PX - 2, y), (PX + 2, y)], color)
    wire([(PX + 32, y), (bend, y), (bend, ey), (ex, ey)], color)

for i, (color, label) in enumerate(((RED, 'VIN (5 V) to 5V'), (GREEN, 'D32 (GPIO 32) to DIN'), (BLACK, 'GND to GND'))):
    wire([(450, 500 + 30 * i), (500, 500 + 30 * i)], color)
    text(515, 505 + 30 * i, label, 15)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="Helvetica, Arial, sans-serif">\n<rect width="{W}" height="{H}" fill="#fff"/>\n'
       + '\n'.join(out) + '\n</svg>\n')
(Path(__file__).parent / 'schematic.svg').write_text(svg, encoding='utf-8')
