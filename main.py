# SPDX-License-Identifier: MIT
"""Deny Everything: cat on the keyboard, paw still on the keys.

One close-up frame, stdlib PNG at 1024x1024. A round orange cat sits
squarely on a big keyboard, one paw planted on the keys, the other
raised in denial, eyes wide and innocent, while the monitor behind
glows with the gibberish it just typed. The gag reads at thumbnail
size: huge face, guilty paw, screen full of nonsense.
"""
import math
import os
import struct
import zlib
from pathlib import Path

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        base = y * W * 3
        row = bytes(rgb) * (min(W, x1) - max(0, x0))
        px[base + max(0, x0) * 3: base + max(0, x0) * 3 + len(row)] = row


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        rect(cx - dx, y, cx + dx, y + 1, rgb)


def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)


def line(x0, y0, x1, y1, thick, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        circle(x, y, thick, rgb)


def tri(ax, ay, bx, by, cx, cy, rgb):
    minx, maxx = min(ax, bx, cx), max(ax, bx, cx)
    miny, maxy = min(ay, by, cy), max(ay, by, cy)
    den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    if den == 0:
        return
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            a = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / den
            b = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / den
            if a >= 0 and b >= 0 and a + b <= 1:
                put(x, y, rgb)


# Room: deep blue wall, warm desk.
rect(0, 0, W, H, (24, 28, 52))
rect(0, 700, W, H, (96, 62, 40))
rect(0, 700, W, 724, (122, 80, 50))

# Monitor behind, glowing with gibberish lines and one red error bar.
rect(212, 70, 812, 470, (16, 18, 26))
rect(232, 90, 792, 430, (196, 226, 240))
rect(232, 90, 792, 138, (90, 140, 180))
gibberish = [420, 300, 520, 240, 470, 350, 540, 280]
for i, wlen in enumerate(gibberish):
    y = 168 + i * 32
    rect(262, y, 262 + wlen, y + 16, (40, 60, 90) if i % 3 else (150, 60, 140))
rect(262, 400, 700, 424, (200, 50, 50))
rect(482, 470, 542, 540, (16, 18, 26))
rect(412, 540, 612, 562, (16, 18, 26))

# Keyboard: big slab across the desk, rows of pale keys.
rect(92, 760, 932, 986, (38, 40, 54))
rect(92, 760, 932, 786, (70, 74, 96))
for row in range(4):
    for col in range(13):
        x = 122 + col * 62
        y = 800 + row * 44
        shade = (214, 218, 228) if (row + col) % 5 else (170, 196, 220)
        rect(x, y, x + 50, y + 34, shade)
rect(332, 946, 692, 976, (214, 218, 228))

# Cat body sitting on the keyboard, tail curling off the left edge.
ORANGE = (238, 140, 52)
DARK = (196, 102, 34)
CREAM = (252, 230, 198)
line(300, 860, 150, 930, 34, ORANGE)
line(150, 930, 120, 850, 30, ORANGE)
circle(120, 845, 34, DARK)
ellipse(512, 730, 250, 190, ORANGE)
ellipse(512, 770, 150, 130, CREAM)
for sx in (360, 440, 580, 660):
    line(sx, 600, sx + 18, 680, 13, DARK)

# Ears, then the huge innocent head.
tri(330, 430, 380, 240, 470, 380, ORANGE)
tri(694, 430, 644, 240, 554, 380, ORANGE)
tri(362, 400, 392, 300, 440, 372, (244, 170, 170))
tri(662, 400, 632, 300, 584, 372, (244, 170, 170))
circle(512, 470, 215, ORANGE)
ellipse(512, 545, 130, 95, CREAM)
for sx in (452, 512, 572):
    line(sx, 285, sx, 345, 12, DARK)

# Wide eyes looking up and away: innocence, overacted.
for ex in (425, 599):
    ellipse(ex, 455, 52, 62, (255, 255, 255))
    circle(ex + 16, 430, 30, (30, 90, 60))
    circle(ex + 18, 428, 15, (10, 10, 14))
    circle(ex + 26, 416, 7, (255, 255, 255))
# Raised brows, tiny nose, flat denying mouth.
line(378, 372, 468, 356, 9, DARK)
line(646, 372, 556, 356, 9, DARK)
tri(494, 528, 530, 528, 512, 550, (220, 110, 130))
line(512, 550, 512, 572, 6, (120, 60, 40))
line(512, 572, 478, 588, 6, (120, 60, 40))
line(512, 572, 546, 588, 6, (120, 60, 40))
for side in (-1, 1):
    for k in range(3):
        line(512 + side * 90, 540 + k * 22, 512 + side * 235, 522 + k * 30, 4, (250, 240, 220))

# One paw planted on the keys (guilty), one raised in denial.
line(360, 720, 300, 880, 52, ORANGE)
ellipse(292, 905, 78, 46, ORANGE)
for toe in (-44, -15, 15, 44):
    line(292 + toe, 878, 292 + toe, 918, 6, DARK)
line(672, 700, 806, 560, 50, ORANGE)
ellipse(826, 532, 62, 78, ORANGE)
for toe in (-36, -12, 12, 36):
    line(826 + toe, 486, 826 + toe, 540, 6, DARK)
ellipse(826, 548, 30, 24, (244, 170, 170))


def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)


raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 6))
       + chunk(b"IEND", b""))
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.png").write_bytes(png)
print("wrote", len(png), "bytes")
