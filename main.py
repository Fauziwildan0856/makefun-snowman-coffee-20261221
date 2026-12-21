#!/usr/bin/env python3
"""He Brought an Oven Mitt.

One flat-vector frame, drawn with hand-rolled stdlib raster primitives:
a snowman queues politely behind two cafe customers for a steaming red
cup of coffee on the counter -- and he has come prepared, wearing a
checkered oven mitt on one twig arm so he can hold the hot cup.
Supersampled 2x, downsampled to 1024x1024, PNG encoded with zlib.
No text anywhere in the picture.
"""
import math
import os
import struct
import zlib

SS = 2
W = H = 1024 * SS
buf = bytearray(W * H * 3)


def C(hexcode):
    return bytes((int(hexcode[1:3], 16), int(hexcode[3:5], 16),
                  int(hexcode[5:7], 16)))


# palette -- warm cafe against cold window light
WALL = C("#F2DFC2")
WALL_D = C("#E7CDA4")
FLOOR = C("#A9713F")
FLOOR_D = C("#8F5A30")
WOOD = C("#7A4A26")
WOOD_L = C("#96622F")
ICE = C("#BFE0EE")
ICE_D = C("#93C4DC")
SNOW = C("#FFFFFF")
SNOW_SH = C("#DCEBF4")
COAL = C("#2B2B33")
CARROT = C("#F07D1A")
CARROT_D = C("#D9650D")
SCARF = C("#D93A2B")
SCARF_D = C("#B32A1E")
CUP = C("#D93A2B")
CUP_D = C("#B32A1E")
COFFEE = C("#4A2A16")
STEAM = C("#FFFFFF")
TEAL = C("#2E7D7B")
TEAL_D = C("#22635F")
MUSTARD = C("#E0A52E")
MUSTARD_D = C("#C28B1D")
SKIN1 = C("#F2C49B")
SKIN2 = C("#C98A5E")
BOARD = C("#23403E")
STEEL = C("#9AA7B0")
STEEL_D = C("#6E7C86")
GOLD = C("#F2C14E")
PUDDLE = C("#A9D4E8")
MITT = C("#F6E7D8")
MITT_R = C("#D93A2B")
ROPE = C("#B32A1E")
GLOW = C("#F9EBC8")


def span(y, x0, x1, col):
    if y < 0 or y >= H:
        return
    x0 = max(0, x0)
    x1 = min(W - 1, x1)
    if x1 < x0:
        return
    i = (y * W + x0) * 3
    buf[i:i + (x1 - x0 + 1) * 3] = col * (x1 - x0 + 1)


def rect(x, y, w, h, col):
    x, y, w, h = int(x * SS), int(y * SS), int(w * SS), int(h * SS)
    for yy in range(y, y + h):
        span(yy, x, x + w - 1, col)


def ellipse(cx, cy, rx, ry, col):
    cx, cy, rx, ry = cx * SS, cy * SS, rx * SS, ry * SS
    for yy in range(int(cy - ry), int(cy + ry) + 1):
        t = (yy - cy) / ry
        if abs(t) >= 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        span(yy, int(cx - dx), int(cx + dx), col)


def circle(cx, cy, r, col):
    ellipse(cx, cy, r, r, col)


def poly(points, col):
    pts = [(x * SS, y * SS) for x, y in points]
    ys = [p[1] for p in pts]
    for yy in range(int(min(ys)), int(max(ys)) + 1):
        xs = []
        n = len(pts)
        for i in range(n):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % n]
            if (y1 <= yy < y2) or (y2 <= yy < y1):
                xs.append(x1 + (yy - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            span(yy, int(xs[i]), int(xs[i + 1]), col)


def line(x1, y1, x2, y2, width, col):
    dist = math.hypot(x2 - x1, y2 - y1)
    steps = max(2, int(dist * SS / 2))
    for i in range(steps + 1):
        t = i / steps
        circle(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, width / 2, col)


def arc(cx, cy, r, a0, a1, width, col):
    steps = max(8, int(abs(a1 - a0) * r * SS / 3))
    for i in range(steps + 1):
        a = a0 + (a1 - a0) * i / steps
        circle(cx + r * math.cos(a), cy + r * math.sin(a), width / 2, col)


def bezier(p0, p1, p2, p3, width, col):
    steps = 90
    prev = p0
    for i in range(1, steps + 1):
        t = i / steps
        u = 1 - t
        x = (u**3 * p0[0] + 3 * u * u * t * p1[0] +
             3 * u * t * t * p2[0] + t**3 * p3[0])
        y = (u**3 * p0[1] + 3 * u * u * t * p1[1] +
             3 * u * t * t * p2[1] + t**3 * p3[1])
        line(prev[0], prev[1], x, y, width, col)
        prev = (x, y)


def steam_curl(x, y, lean, col, width=13):
    bezier((x, y), (x - 26 + lean, y - 52), (x + 30 + lean, y - 96),
           (x - 8 + lean * 2, y - 150), width, col)


# ---------------------------------------------------------------- scene
def draw():
    # room
    rect(0, 0, 1024, 770, WALL)
    rect(0, 770, 1024, 254, FLOOR)
    for i in range(6):
        rect(0, 812 + i * 42, 1024, 5, FLOOR_D)
    rect(0, 756, 1024, 16, WALL_D)

    # pendant lamp glow, top centre
    circle(520, 108, 118, GLOW)
    line(520, 0, 520, 58, 7, COAL)
    poly([(472, 118), (568, 118), (540, 58), (500, 58)], WOOD)
    circle(520, 124, 17, GOLD)

    # window, left: snow outside vs warmth inside
    rect(34, 84, 252, 404, WOOD)
    rect(54, 104, 212, 364, ICE)
    rect(54, 104, 212, 120, ICE_D)
    ellipse(118, 456, 62, 36, SNOW)
    ellipse(212, 464, 54, 32, SNOW)
    for fx, fy in [(88, 150), (150, 196), (222, 142), (112, 262),
                   (196, 300), (86, 340), (240, 238), (160, 372)]:
        circle(fx, fy, 9, SNOW)
        circle(fx + 26, fy + 34, 6, SNOW)
    rect(150, 104, 14, 364, WOOD)
    rect(54, 272, 212, 14, WOOD)
    rect(24, 480, 272, 22, WOOD_L)
    ellipse(104, 478, 48, 13, SNOW)
    ellipse(222, 478, 46, 12, SNOW)

    # menu board, top right: cup icon only, no words
    rect(664, 62, 326, 178, WOOD)
    rect(682, 80, 290, 142, BOARD)
    poly([(790, 138), (866, 138), (856, 196), (800, 196)], SNOW)
    arc(878, 166, 22, -1.2, 1.2, 11, SNOW)
    ellipse(828, 138, 38, 9, COFFEE)
    steam_curl(812, 124, 0, SNOW, width=9)
    steam_curl(844, 124, 0, SNOW, width=9)
    for i, wdt in enumerate((64, 46, 56)):
        rect(706, 116 + i * 34, wdt, 13, C("#7FA8A2"))
        rect(884, 116 + i * 34, 62 - i * 10, 13, C("#7FA8A2"))

    # espresso machine behind the counter
    rect(806, 356, 150, 196, STEEL)
    rect(806, 356, 150, 34, STEEL_D)
    rect(826, 410, 52, 66, COAL)
    rect(842, 476, 22, 30, STEEL_D)
    circle(922, 430, 17, COAL)
    circle(922, 430, 8, GOLD)
    rect(820, 516, 122, 14, STEEL_D)

    # counter, right
    rect(786, 552, 238, 308, WOOD_L)
    for i in range(3):
        rect(812 + i * 72, 592, 52, 232, WOOD)
    rect(762, 524, 262, 34, WOOD)
    rect(762, 524, 262, 10, C("#8A5A30"))

    # THE cup: big, red, steaming, on the counter
    steam_curl(892, 390, -18, C("#B9CBD6"), width=16)
    steam_curl(930, 390, -24, C("#B9CBD6"), width=14)
    arc(958, 464, 32, -1.25, 1.25, 17, CUP)
    poly([(838, 408), (948, 408), (930, 526), (856, 526)], CUP)
    poly([(838, 408), (870, 408), (864, 526), (856, 526)], CUP_D)
    ellipse(893, 408, 55, 15, COFFEE)
    ellipse(880, 404, 26, 7, C("#6B4226"))

    # ---- the two customers ahead of him in line (muted, backs turned)
    # customer B, nearer the counter, smaller
    ellipse(716, 838, 58, 13, FLOOR_D)
    poly([(682, 520), (752, 520), (762, 800), (672, 800)], MUSTARD)
    poly([(682, 520), (706, 520), (700, 800), (672, 800)], MUSTARD_D)
    rect(690, 792, 20, 52, COAL)
    rect(724, 792, 20, 52, COAL)
    ellipse(700, 852, 20, 9, COAL)
    ellipse(734, 852, 20, 9, COAL)
    line(752, 560, 782, 664, 30, MUSTARD_D)
    circle(717, 462, 44, SKIN2)
    ellipse(717, 438, 47, 34, TEAL_D)
    ellipse(717, 478, 40, 28, SKIN2)
    rect(668, 440, 98, 18, TEAL_D)
    circle(717, 400, 15, TEAL)

    # customer A, between snowman and B
    ellipse(596, 862, 66, 14, FLOOR_D)
    poly([(556, 548), (638, 548), (650, 828), (544, 828)], TEAL)
    poly([(556, 548), (584, 548), (578, 828), (544, 828)], TEAL_D)
    rect(566, 820, 22, 50, COAL)
    rect(606, 820, 22, 50, COAL)
    ellipse(577, 878, 22, 10, COAL)
    ellipse(617, 878, 22, 10, COAL)
    line(638, 590, 668, 700, 32, TEAL_D)
    circle(597, 486, 48, SKIN1)
    ellipse(597, 460, 51, 37, SCARF_D)
    ellipse(597, 502, 43, 30, SKIN1)
    rect(544, 462, 106, 20, SCARF_D)
    circle(597, 418, 16, SCARF)

    # ---- the snowman: biggest figure, front of frame
    ellipse(332, 946, 215, 30, PUDDLE)          # tiny melt puddle
    ellipse(332, 946, 150, 20, C("#C4E4F2"))
    ellipse(332, 828, 188, 138, SNOW_SH)        # base ball, shaded rim
    ellipse(326, 820, 182, 132, SNOW)
    ellipse(332, 632, 146, 122, SNOW_SH)        # middle ball
    ellipse(326, 624, 140, 116, SNOW)
    circle(332, 438, 112, SNOW_SH)              # head
    circle(326, 432, 108, SNOW)
    # coal buttons
    for by in (600, 656, 712):
        circle(352, by, 11, COAL)
    # scarf
    ellipse(332, 528, 104, 34, SCARF)
    ellipse(332, 518, 104, 30, C("#E34A38"))
    poly([(262, 540), (316, 540), (306, 660), (252, 646)], SCARF)
    poly([(252, 646), (306, 660), (302, 690), (258, 676)], SCARF_D)
    for i in range(3):
        rect(258 + i * 16, 682, 7, 26, SCARF_D)
    # face: eyes looking right, toward the cup; patient gentle smile
    circle(362, 414, 13, COAL)
    circle(416, 414, 13, COAL)
    circle(367, 409, 4, SNOW)
    circle(421, 409, 4, SNOW)
    arc(366, 382, 26, math.pi * 1.15, math.pi * 1.75, 8, COAL)
    arc(418, 382, 26, math.pi * 1.25, math.pi * 1.85, 8, COAL)
    ellipse(300, 468, 24, 14, C("#F6B8A6"))     # warm blush
    ellipse(452, 462, 22, 13, C("#F6B8A6"))
    poly([(388, 436), (392, 470), (528, 450)], CARROT)   # carrot nose
    poly([(388, 436), (392, 454), (472, 448)], CARROT_D)
    arc(390, 448, 34, math.pi * 0.15, math.pi * 0.75, 9, COAL)  # smile
    # one anticipation drip hanging off the carrot tip
    poly([(518, 450), (528, 450), (523, 484)], PUDDLE)
    circle(523, 486, 9, PUDDLE)
    circle(520, 482, 3, SNOW)

    # left twig arm, politely holding a coin
    line(212, 620, 118, 706, 15, WOOD)
    line(150, 678, 116, 648, 10, WOOD)
    line(132, 692, 104, 726, 10, WOOD)
    circle(112, 716, 26, GOLD)
    circle(112, 716, 26, GOLD)
    arc(112, 716, 19, 0, 2 * math.pi, 5, C("#D9A62E"))
    circle(112, 716, 6, C("#D9A62E"))

    # right twig arm bent forward, wearing the oven mitt -- he came prepared
    line(448, 620, 478, 662, 15, WOOD)
    line(466, 644, 478, 604, 10, WOOD)
    # mitt body: rounded paddle with thumb, checks clipped to its shape
    mx, my, mrx, mry = 518, 632, 52, 70
    ellipse(mx, my, mrx, mry, MITT)
    ellipse(478, 664, 25, 36, MITT)
    cell = 24
    for gy in range(int(my - mry), int(my + mry), cell):
        for gx in range(int(mx - mrx), int(mx + mrx), cell):
            if ((gx - mx) // cell + (gy - my) // cell) % 2:
                continue
            for yy in range(gy, gy + cell, 4):
                for xx in range(gx, gx + cell, 4):
                    if (((xx + 2 - mx) / mrx) ** 2 +
                            ((yy + 2 - my) / mry) ** 2 <= 0.92):
                        rect(xx, yy, 4, 4, MITT_R)
    for gy in range(640, 700, cell):
        for gx in range(456, 504, cell):
            if ((gx // cell) + (gy // cell)) % 2:
                continue
            for yy in range(gy, gy + cell, 4):
                for xx in range(gx, gx + cell, 4):
                    if (((xx + 2 - 478) / 25) ** 2 +
                            ((yy + 2 - 664) / 36) ** 2 <= 0.92):
                        rect(xx, yy, 4, 4, MITT_R)
    poly([(472, 682), (564, 682), (560, 720), (476, 720)], MITT_R)
    rect(472, 702, 90, 8, SCARF_D)

    # queue rope in the foreground: this is a line, and he is in it
    for px in (96, 560):
        ellipse(px, 978, 44, 12, COAL)
        rect(px - 8, 862, 16, 112, STEEL_D)
        circle(px, 854, 17, GOLD)
    bezier((96, 868), (240, 934), (420, 934), (560, 868), 17, ROPE)
    bezier((560, 868), (680, 922), (790, 900), (852, 852), 17, ROPE)
    ellipse(852, 964, 40, 11, COAL)
    rect(844, 856, 16, 104, STEEL_D)
    circle(852, 848, 17, GOLD)


def encode_png(pixels, size):
    raw = bytearray()
    stride = size * 3
    for y in range(size):
        raw.append(0)
        raw += pixels[y * stride:(y + 1) * stride]

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data +
                struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) +
            chunk(b"IDAT", zlib.compress(bytes(raw), 9)) +
            chunk(b"IEND", b""))


def main():
    draw()
    size = 1024
    out = bytearray(size * size * 3)
    for y in range(size):
        r0 = (2 * y) * W * 3
        r1 = (2 * y + 1) * W * 3
        o = y * size * 3
        for x in range(size):
            i0 = r0 + 6 * x
            i1 = r1 + 6 * x
            j = o + 3 * x
            out[j] = (buf[i0] + buf[i0 + 3] + buf[i1] + buf[i1 + 3]) >> 2
            out[j + 1] = (buf[i0 + 1] + buf[i0 + 4] + buf[i1 + 1] +
                          buf[i1 + 4]) >> 2
            out[j + 2] = (buf[i0 + 2] + buf[i0 + 5] + buf[i1 + 2] +
                          buf[i1 + 5]) >> 2
    dest = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "entry.png"), "wb") as fh:
        fh.write(encode_png(out, size))


if __name__ == "__main__":
    main()
