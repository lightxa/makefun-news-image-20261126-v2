#!/usr/bin/env python3
"""news-image-20261126 variant 2: one front page summing up the world news
of Thursday 26 November 2026, drawn by this program to /output/entry.png.

Pure standard library. Deterministic: both runs write byte-identical PNGs.
No network at runtime. The picture is drawn pixel by pixel with a small
built-in 5x7 bitmap font; nothing is copied in from any other file.

Framing, different from variant 1: a storm front page. The anchor is the
day's most striking image, the 100th Macy's Thanksgiving Day Parade
postponed by an East Coast storm, the first postponement in its 100 years.
Around it, seven more stories from four regions: Norse Atlantic grounding
its fleet, Nvidia pausing chip shipments, a US judge blocking the
birthright citizenship order, missiles hitting Kyiv, the FCC clearing
SpaceX for a million satellites, Altria's bid for Imperial Brands, and
New Zealand cutting rates. Eight stories, four regions.

Every story happened, or was first reported, on 26 November 2026:
the parade postponement (Reuters, 25-26 Nov), the Norse suspension
(WSJ/CNBC, Thursday), the Nvidia shipment pause (Dow Jones, 26 Nov),
the birthright ruling (US District Court, 26 Nov), the Kyiv strike
(morning briefings, 26 Nov), the FCC SpaceX approval (CNBC, 26 Nov),
the Altria-Imperial bid (Dow Jones, 26 Nov), the RBNZ cut (26 Nov).
"""

import math
import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- PNG output

def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def encode_png(pixels):
    """pixels: list of H rows, each a bytearray of W*3 RGB bytes."""
    raw = b"".join(b"\x00" + bytes(row) for row in pixels)
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + _chunk(b"IHDR", ihdr)
        + _chunk(b"IDAT", zlib.compress(raw, 6))
        + _chunk(b"IEND", b"")
    )


# ---------------------------------------------------------------- 5x7 font
# Each glyph is 7 rows of 5 bits, most significant bit on the left.
# Typed out by hand for this entry.

FONT = {
    "A": [0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11],
    "B": [0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E],
    "C": [0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E],
    "D": [0x1E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1E],
    "E": [0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F],
    "F": [0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10],
    "G": [0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F],
    "H": [0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11],
    "I": [0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E],
    "J": [0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C],
    "K": [0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11],
    "L": [0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F],
    "M": [0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11],
    "N": [0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11],
    "O": [0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E],
    "P": [0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10],
    "Q": [0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D],
    "R": [0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11],
    "S": [0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E],
    "T": [0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04],
    "U": [0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E],
    "V": [0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04],
    "W": [0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11],
    "X": [0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11],
    "Y": [0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04],
    "Z": [0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F],
    "0": [0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E],
    "1": [0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E],
    "2": [0x0E, 0x11, 0x01, 0x06, 0x08, 0x10, 0x1F],
    "3": [0x1F, 0x02, 0x04, 0x02, 0x01, 0x11, 0x0E],
    "4": [0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02],
    "5": [0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E],
    "6": [0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E],
    "7": [0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08],
    "8": [0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E],
    "9": [0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C],
    " ": [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00],
    ".": [0x00, 0x00, 0x00, 0x00, 0x00, 0x0C, 0x0C],
    ",": [0x00, 0x00, 0x00, 0x00, 0x0C, 0x04, 0x08],
    ":": [0x00, 0x0C, 0x0C, 0x00, 0x0C, 0x0C, 0x00],
    "'": [0x04, 0x04, 0x08, 0x00, 0x00, 0x00, 0x00],
    "-": [0x00, 0x00, 0x00, 0x0E, 0x00, 0x00, 0x00],
    "!": [0x04, 0x04, 0x04, 0x04, 0x04, 0x00, 0x04],
    "?": [0x0E, 0x11, 0x01, 0x06, 0x04, 0x00, 0x04],
    "%": [0x19, 0x1A, 0x02, 0x04, 0x08, 0x0B, 0x13],
    "/": [0x01, 0x02, 0x02, 0x04, 0x08, 0x08, 0x10],
    "(": [0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02],
    ")": [0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08],
    "&": [0x0C, 0x12, 0x14, 0x08, 0x15, 0x12, 0x0D],
    "+": [0x00, 0x04, 0x04, 0x0E, 0x04, 0x04, 0x00],
    "$": [0x04, 0x0F, 0x14, 0x0E, 0x05, 0x1E, 0x04],
    "*": [0x00, 0x04, 0x15, 0x0E, 0x15, 0x04, 0x00],
}


def text_width(text, scale):
    return len(text) * 6 * scale - scale


class Canvas:
    def __init__(self):
        self.px = [bytearray(W * 3) for _ in range(H)]

    def fill(self, color):
        r, g, b = color
        row = bytes((r, g, b)) * W
        for y in range(H):
            self.px[y][:] = row

    def rect(self, x0, y0, x1, y1, color):
        r, g, b = color
        x0 = max(0, x0)
        y0 = max(0, y0)
        x1 = min(W, x1)
        y1 = min(H, y1)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes((r, g, b)) * (x1 - x0)
        for y in range(y0, y1):
            self.px[y][x0 * 3:x1 * 3] = row

    def set_px(self, x, y, color):
        if 0 <= x < W and 0 <= y < H:
            i = x * 3
            self.px[y][i:i + 3] = bytes(color)

    def disc(self, cx, cy, rad, color):
        for y in range(cy - rad, cy + rad + 1):
            for x in range(cx - rad, cx + rad + 1):
                if (x - cx) * (x - cx) + (y - cy) * (y - cy) <= rad * rad:
                    self.set_px(x, y, color)

    def ellipse(self, cx, cy, rx, ry, color):
        for y in range(cy - ry, cy + ry + 1):
            for x in range(cx - rx, cx + rx + 1):
                dx = (x - cx) / float(rx)
                dy = (y - cy) / float(ry)
                if dx * dx + dy * dy <= 1.0:
                    self.set_px(x, y, color)

    def ring(self, cx, cy, rad, thick, color):
        for y in range(cy - rad - thick, cy + rad + thick + 1):
            for x in range(cx - rad - thick, cx + rad + thick + 1):
                d2 = (x - cx) * (x - cx) + (y - cy) * (y - cy)
                if (rad - thick) * (rad - thick) <= d2 <= (rad + thick) * (rad + thick):
                    self.set_px(x, y, color)

    def line(self, x0, y0, x1, y1, color, thick=1):
        dx = x1 - x0
        dy = y1 - y0
        steps = max(abs(dx), abs(dy), 1)
        for i in range(steps + 1):
            x = x0 + dx * i // steps
            y = y0 + dy * i // steps
            for a in range(thick):
                for b in range(thick):
                    self.set_px(x + a, y + b, color)

    def poly(self, pts, color, thick=1):
        for i in range(len(pts) - 1):
            self.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
                      color, thick)

    def grain(self, x0, y0, x1, y1, amount):
        """Deterministic paper grain: tiny hash-based brightness jitter."""
        for y in range(y0, y1):
            row = self.px[y]
            for x in range(x0, x1):
                h = (x * 2654435761 + y * 40503) & 0xFFFFFFFF
                h ^= h >> 13
                d = (h % (2 * amount + 1)) - amount
                if d:
                    i = x * 3
                    for ch in range(3):
                        v = row[i + ch] + d
                        row[i + ch] = 0 if v < 0 else (255 if v > 255 else v)

    def text(self, x, y, s, scale, color):
        """Draw uppercase text; y is the top row. Returns width used."""
        cx = x
        for ch in s:
            glyph = FONT.get(ch, FONT["?"])
            for gy in range(7):
                bits = glyph[gy]
                for gx in range(5):
                    if bits & (1 << (4 - gx)):
                        for dy in range(scale):
                            for dx in range(scale):
                                self.set_px(cx + gx * scale + dx,
                                            y + gy * scale + dy, color)
            cx += 6 * scale
        return cx - x - scale

    def text_center(self, cx, y, s, scale, color):
        self.text(cx - text_width(s, scale) // 2, y, s, scale, color)

    def para(self, x, y, s, scale, color, max_w, leading):
        """Word-wrapped paragraph; returns the y after the last line."""
        words = s.split(" ")
        lines = []
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if text_width(trial, scale) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        for ln in lines:
            self.text(x, y, ln, scale, color)
            y += 7 * scale + leading
        return y

# ---------------------------------------------------------------- palette

PAPER = (250, 244, 232)
SLATE = (30, 42, 58)
SLATE2 = (44, 60, 82)
SLATE3 = (62, 78, 102)
GOLD = (216, 164, 64)
RED = (178, 34, 44)
INK = (24, 24, 28)
WHITE = (255, 255, 255)
BLUE = (36, 80, 164)
TEAL = (14, 122, 110)
PURPLE = (104, 62, 150)
GREEN = (46, 125, 60)
ORANGE = (196, 98, 16)
BRONZE = (150, 110, 20)
GREY = (120, 118, 110)
LIGHT = (255, 255, 255)
SKY = (96, 116, 142)
RAIN = (140, 160, 185)


def card(c, x0, y0, x1, y1, fill):
    c.rect(x0, y0, x1, y1, fill)
    c.rect(x0, y0, x1, y0 + 3, INK)
    c.rect(x0, y1 - 3, x1, y1, INK)
    c.rect(x0, y0, x0 + 3, y1, INK)
    c.rect(x1 - 3, y0, x1, y1, INK)


def band(c, x0, y0, x1, color, label):
    c.rect(x0, y0, x1, y0 + 34, color)
    c.text(x0 + 12, y0 + 7, label, 2, WHITE)


# ---------------------------------------------------------------- scene art

def draw_skyline(c, x0, y0, x1, y1):
    """Manhattan silhouettes with lit windows, deterministic heights."""
    heights = [150, 210, 120, 260, 180, 90, 230, 140, 200, 110, 170, 240,
               100, 190, 130, 220, 160, 95, 205, 145]
    bw = (x1 - x0) // len(heights)
    for i, hh in enumerate(heights):
        bx = x0 + i * bw
        top = y1 - hh
        c.rect(bx + 2, top, bx + bw - 2, y1, SLATE)
        # Spire on the tallest tower.
        if hh >= 250:
            c.line(bx + bw // 2, top - 34, bx + bw // 2, top, GOLD, 3)
            c.disc(bx + bw // 2, top - 36, 3, GOLD)
        # Lit windows: deterministic scatter.
        for wy in range(top + 12, y1 - 8, 16):
            for wx in range(bx + 6, bx + bw - 8, 12):
                if ((wx * 31 + wy * 17) % 7) < 2:
                    c.rect(wx, wy, wx + 4, wy + 6, GOLD)


def draw_storm_scene(c, x0, y0, x1, y1):
    """Rainy sky over the skyline, a deflated parade balloon under netting,
    and a lightning bolt: the parade that stayed home."""
    # Sky bands, darker toward the top.
    c.rect(x0, y0, x1, y0 + 90, (24, 34, 50))
    c.rect(x0, y0 + 90, x1, y0 + 170, SLATE)
    c.rect(x0, y0 + 170, x1, y1, SLATE2)
    # Low storm clouds.
    for cx, cy, rx, ry in [(x0 + 90, y0 + 46, 110, 26),
                           (x0 + 260, y0 + 30, 130, 30),
                           (x0 + 430, y0 + 52, 120, 26)]:
        c.ellipse(cx, cy, rx, ry, SLATE3)
    # Lightning bolt, gold, top right.
    bolt = [(x1 - 96, y0 + 12), (x1 - 118, y0 + 62), (x1 - 96, y0 + 62),
            (x1 - 122, y0 + 128), (x1 - 84, y0 + 52), (x1 - 102, y0 + 52),
            (x1 - 96, y0 + 12)]
    c.poly(bolt, GOLD, 3)
    c.poly([(x1 - 96, y0 + 12), (x1 - 118, y0 + 62), (x1 - 96, y0 + 62),
            (x1 - 122, y0 + 128)], (250, 210, 110), 1)
    # Rain: diagonal streaks across the whole scene.
    for i in range(90):
        rx = x0 + (i * 53) % (x1 - x0 - 20)
        ry = y0 + (i * 97) % (y1 - y0 - 40)
        c.line(rx, ry, rx - 8, ry + 22, RAIN, 1)
    # Skyline along the bottom.
    draw_skyline(c, x0, y1 - 170, x1, y1)
    # The grounded balloon: a sagging red envelope under netting,
    # slumped on the street in front of the skyline.
    bx, by = (x0 + x1) // 2 - 40, y1 - 96
    c.ellipse(bx, by, 118, 46, RED)
    c.ellipse(bx, by - 8, 96, 34, (200, 60, 66))
    c.ellipse(bx - 30, by - 18, 30, 14, (228, 120, 120))
    # Wrinkle lines across the sagging envelope.
    for i in range(7):
        wx = bx - 90 + i * 28
        c.line(wx, by - 34, wx + 12, by + 8, (140, 20, 30), 2)
    # Netting: a loose grid over the balloon.
    for nx in range(bx - 110, bx + 112, 22):
        c.line(nx, by - 44, nx + 10, by + 40, (210, 205, 190), 1)
    for ny in range(by - 40, by + 42, 16):
        c.line(bx - 116, ny, bx + 116, ny - 6, (210, 205, 190), 1)
    # Ropes trailing on the ground.
    c.line(bx - 100, by + 40, bx - 150, by + 52, (220, 210, 190), 2)
    c.line(bx + 96, by + 40, bx + 148, by + 50, (220, 210, 190), 2)
    # Street line.
    c.rect(x0, y1 - 12, x1, y1 - 8, GOLD)


def draw_plane(c, cx, cy, color):
    """Side view of an airliner, crossed by a red grounding bar."""
    # Fuselage.
    c.rect(cx - 62, cy - 8, cx + 62, cy + 8, color)
    c.disc(cx + 62, cy, 8, color)
    c.disc(cx - 62, cy, 8, color)
    # Nose windows.
    c.rect(cx + 44, cy - 6, cx + 58, cy - 1, WHITE)
    # Tail fin.
    c.line(cx - 58, cy - 6, cx - 72, cy - 26, color, 5)
    c.line(cx - 58, cy - 6, cx - 40, cy - 6, color, 4)
    # Wing.
    c.line(cx - 6, cy + 6, cx + 20, cy + 26, color, 5)
    c.line(cx + 10, cy + 6, cx + 30, cy + 22, color, 4)
    # Windows.
    for wx in range(cx - 44, cx + 40, 12):
        c.rect(wx, cy - 3, wx + 5, cy + 2, WHITE)
    # Grounding bar.
    c.line(cx - 62, cy - 28, cx + 62, cy + 28, RED, 5)


def draw_chip(c, cx, cy):
    """A processor: dark square, gold core, pins on four sides."""
    c.rect(cx - 28, cy - 28, cx + 28, cy + 28, SLATE)
    c.rect(cx - 28, cy - 28, cx + 28, cy - 23, GOLD)
    c.rect(cx - 16, cy - 16, cx + 16, cy + 16, GOLD)
    c.rect(cx - 10, cy - 10, cx + 10, cy + 10, SLATE2)
    for i in range(5):
        off = -22 + i * 11
        c.rect(cx + off - 2, cy - 36, cx + off + 2, cy - 28, GOLD)
        c.rect(cx + off - 2, cy + 28, cx + off + 2, cy + 36, GOLD)
        c.rect(cx - 36, cy + off - 2, cx - 28, cy + off + 2, GOLD)
        c.rect(cx + 28, cy + off - 2, cx + 36, cy + off + 2, GOLD)


def draw_scales(c, cx, cy):
    """Scales of justice: pole, beam, two pans."""
    c.line(cx, cy - 30, cx, cy + 30, SLATE, 4)
    c.line(cx - 32, cy - 26, cx + 32, cy - 26, SLATE, 4)
    c.disc(cx, cy - 30, 5, GOLD)
    for s in (-1, 1):
        px = cx + s * 32
        c.line(px, cy - 26, px - 11, cy - 4, SLATE, 2)
        c.line(px, cy - 26, px + 11, cy - 4, SLATE, 2)
        c.line(px - 11, cy - 4, px + 11, cy - 4, GOLD, 3)
        c.disc(px, cy, 4, GOLD)
    c.rect(cx - 20, cy + 26, cx + 20, cy + 32, SLATE)


def draw_blast(c, cx, cy):
    """A building struck: silhouette, burst and smoke, within +/-33 of cy."""
    c.rect(cx - 30, cy - 16, cx - 5, cy + 30, SLATE)
    c.rect(cx + 5, cy - 24, cx + 30, cy + 30, SLATE2)
    for wy in range(cy - 10, cy + 26, 12):
        c.rect(cx - 25, wy, cx - 19, wy + 5, GOLD)
        c.rect(cx + 11, wy, cx + 17, wy + 5, GOLD)
    # Burst at the roofline.
    for ang in range(12):
        a = ang * math.pi / 6
        x1 = cx + int(12 * math.cos(a))
        y1 = cy - 22 + int(12 * math.sin(a))
        c.line(cx, cy - 22, x1, y1, GOLD, 3)
    c.disc(cx, cy - 22, 8, (240, 150, 50))
    c.disc(cx, cy - 22, 4, WHITE)
    # Smoke puffs, kept above the roofline but below the band.
    c.disc(cx - 12, cy - 26, 5, GREY)
    c.disc(cx + 6, cy - 28, 5, GREY)
    c.disc(cx + 18, cy - 25, 4, GREY)


def draw_satellite(c, cx, cy):
    """A satellite with two solar wings on an orbit arc."""
    c.ring(cx, cy, 32, 2, GOLD)
    # Gap the ring behind the body.
    c.rect(cx - 18, cy - 12, cx + 18, cy + 12, LIGHT)
    c.rect(cx - 12, cy - 10, cx + 12, cy + 10, SLATE)
    c.rect(cx - 12, cy - 10, cx + 12, cy - 5, GOLD)
    # Solar wings with cell grids.
    for s in (-1, 1):
        x0 = cx + s * 14 if s > 0 else cx - 46
        x1 = cx + 46 if s > 0 else cx - 14
        c.rect(x0, cy - 9, x1, cy + 9, BLUE)
        for gx in range(x0 + 6, x1 - 4, 8):
            c.line(gx, cy - 9, gx, cy + 9, WHITE, 1)
        c.line(x0, cy, x1, cy, WHITE, 1)
    c.disc(cx - 46, cy - 16, 3, GOLD)
    c.disc(cx + 52, cy + 18, 3, GOLD)


def draw_bid(c, cx, cy):
    """A rising bid: bars climbing left to right under a gold trend line."""
    heights = [12, 20, 28, 38]
    for i, hh in enumerate(heights):
        bx = cx - 40 + i * 22
        c.rect(bx, cy + 18 - hh, bx + 15, cy + 18, TEAL)
    c.line(cx - 44, cy + 18 - 12, cx + 40, cy + 18 - 38, GOLD, 3)


def draw_down_arrow(c, cx, cy):
    """A falling rate: a red arrow diving down over fading bars."""
    heights = [38, 28, 20, 12]
    for i, hh in enumerate(heights):
        bx = cx - 40 + i * 22
        c.rect(bx, cy + 18 - hh, bx + 15, cy + 18, SLATE3)
    c.line(cx - 42, cy - 32, cx + 36, cy + 16, RED, 5)
    c.line(cx + 36, cy + 16, cx + 36, cy - 2, RED, 5)
    c.line(cx + 36, cy + 16, cx + 18, cy + 16, RED, 5)


# ---------------------------------------------------------------- front page

TILE_W = 236
TILE_X = [24, 272, 520, 768]


def tile(c, col, y0, y1, color, label, h1, h2, sub, icon):
    x0 = TILE_X[col]
    x1 = x0 + TILE_W
    card(c, x0, y0, x1, y1, LIGHT)
    band(c, x0, y0, x1, color, label)
    iy = y0 + 67
    cx = (x0 + x1) // 2
    if icon == "plane":
        draw_plane(c, cx, iy, SLATE2)
    elif icon == "chip":
        draw_chip(c, cx, iy)
    elif icon == "scales":
        draw_scales(c, cx, iy)
    elif icon == "blast":
        draw_blast(c, cx, iy)
    elif icon == "satellite":
        draw_satellite(c, cx, iy)
    elif icon == "bid":
        draw_bid(c, cx, iy)
    elif icon == "down":
        draw_down_arrow(c, cx, iy)
    # Headline two lines, then a two-line sub, all inside the tile.
    c.text(x0 + 14, y0 + 104, h1, 3, SLATE)
    c.text(x0 + 14, y0 + 128, h2, 3, SLATE)
    c.para(x0 + 14, y0 + 160, sub, 2, INK, TILE_W - 28, 3)


def numbers_box(c, col, y0, y1):
    x0 = TILE_X[col]
    x1 = x0 + TILE_W
    card(c, x0, y0, x1, y1, SLATE)
    band(c, x0, y0, x1, GOLD, "BY THE NUMBERS")
    rows = [
        ("100TH", "PARADE OFF"),
        ("1M", "SATELLITES"),
        ("25BP", "RBNZ CUT"),
        ("18%", "SHARES UP"),
    ]
    y = y0 + 48
    for num, lab in rows:
        c.text(x0 + 14, y, num, 3, GOLD)
        c.text(x0 + 108, y + 2, lab, 2, WHITE)
        y += 30


def build():
    c = Canvas()
    c.fill(PAPER)
    c.grain(0, 0, W, H, 5)

    # Masthead.
    c.rect(0, 0, W, 112, SLATE)
    c.text_center(W // 2, 14, "THE WORLD TODAY", 6, WHITE)
    c.rect(40, 68, W - 40, 72, GOLD)
    c.text(40, 84, "THURSDAY 26 NOVEMBER 2026", 3, GOLD)
    c.text(W - 40 - text_width("8 STORIES * 4 REGIONS", 3), 84,
           "8 STORIES * 4 REGIONS", 3, WHITE)

    # Anchor story: the parade that stayed home.
    card(c, 24, 124, 1000, 500, LIGHT)
    draw_storm_scene(c, 40, 140, 560, 484)
    c.text(584, 152, "USA * THANKSGIVING", 3, RED)
    c.text(584, 190, "THE PARADE", 6, SLATE)
    c.text(584, 236, "STAYED HOME", 6, SLATE)
    c.para(584, 296,
           "100TH MACY'S PARADE MOVED TO SATURDAY. FIRST "
           "POSTPONEMENT IN 100 YEARS AS A STORM HITS THE "
           "EAST COAST.", 3, INK, 396, 5)
    c.rect(584, 440, 980, 444, GOLD)
    c.text(584, 454, "560,000 HOMES LOSE POWER.", 2, SLATE2)
    c.text(584, 476, "400 FLIGHTS CANCELLED.", 2, SLATE2)

    # Row A: four stories.
    row_a = [
        (0, RED, "AIRLINES", "NORSE HALTS", "ALL FLIGHTS",
         "FLIGHTS HALTED. BANKRUPTCY LOOMS.", "plane"),
        (1, GREEN, "TECH", "NVIDIA", "CHIP FREEZE",
         "SHIPMENTS PAUSED. AA ON WATCH.", "chip"),
        (2, BLUE, "USA * COURTS", "JUDGE HALTS", "BIRTHRIGHT",
         "TRUMP ORDER BLOCKED BY JUDGE.", "scales"),
        (3, ORANGE, "EUROPE * WAR", "KYIV HIT", "BY MISSILES",
         "MISSILES HIT KYIV SHOPPING CENTRE.", "blast"),
    ]
    for col, color, label, h1, h2, sub, icon in row_a:
        tile(c, col, 512, 712, color, label, h1, h2, sub, icon)

    # Row B: three stories plus the numbers box.
    row_b = [
        (0, PURPLE, "SPACE", "FCC CLEARS", "1M SATS",
         "1M SATELLITES FOR ORBITAL CENTRES.", "satellite"),
        (1, TEAL, "MARKETS", "ALTRIA EYES", "26BN BID",
         "IMPERIAL BID. SHARES JUMP 18%.", "bid"),
        (2, BRONZE, "ASIA PACIFIC", "RBNZ CUTS", "RATES 25BP",
         "NEW ZEALAND CUTS 25BP.", "down"),
    ]
    for col, color, label, h1, h2, sub, icon in row_b:
        tile(c, col, 724, 924, color, label, h1, h2, sub, icon)
    numbers_box(c, 3, 724, 924)

    # Footer.
    c.rect(0, 936, W, 1012, SLATE)
    c.text_center(W // 2, 946,
                  "8 STORIES * 4 REGIONS * THURSDAY 26 NOVEMBER 2026", 3, WHITE)
    c.text_center(W // 2, 974, "SOURCES: REUTERS * WSJ * CNBC * DOW JONES * AP", 2, GOLD)

    # Light print grain over the whole sheet for a dense file.
    c.grain(0, 0, W, H, 2)
    return c


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    png = encode_png(build().px)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(png)


if __name__ == "__main__":
    main()
