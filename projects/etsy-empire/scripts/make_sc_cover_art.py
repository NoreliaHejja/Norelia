#!/usr/bin/env python3
"""Borító-előlap (szöveg nélküli háttér) a Self-Compassion Journal KDP-könyvhöz: zsálya háttér, saját rajzolású ágak és szív (nem AI).
   python3 scripts/make_sc_cover_art.py → kdp/self-compassion-journal/front-art.png"""
import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent
W, H = 2588, 3375; BG = (94, 122, 107); LEAF = (236, 228, 210); ACC = (214, 170, 140)
img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
d.ellipse((W // 2 - 950, H - 1900, W // 2 + 950, H), fill=(108, 138, 121))


def branch(x0, y0, ang, length, leaves, flip=1):
    x1 = x0 + length * math.cos(ang); y1 = y0 - length * math.sin(ang)
    d.line((x0, y0, x1, y1), fill=LEAF, width=14)
    for i in range(1, leaves + 1):
        t = i / (leaves + 1); cx = x0 + (x1 - x0) * t; cy = y0 + (y1 - y0) * t
        for s in (1, -1):
            a = ang + s * 0.9; L = 170 * (1 - t * 0.4)
            ex = cx + L * math.cos(a); ey = cy - L * math.sin(a)
            mx, my = (cx + ex) / 2, (cy + ey) / 2; w = L * 0.28
            nx, ny = -math.sin(a) * w, -math.cos(a) * w
            d.polygon([(cx, cy), (mx + nx, my + ny), (ex, ey), (mx - nx, my - ny)], fill=LEAF)


branch(W // 2 - 120, H - 300, math.radians(112), 1250, 7)
branch(W // 2 + 120, H - 300, math.radians(68), 1250, 7)
# szív a két ág között
cx, cy, s = W // 2, H - 1050, 15
pts = [(cx + s * 16 * math.sin(t) ** 3, cy - s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [i / 200 * 2 * math.pi for i in range(200)]]
d.polygon(pts, fill=ACC)
out = ROOT / "kdp" / (sys.argv[1] if len(sys.argv) > 1 else "self-compassion-journal") / "front-art.png"; img.save(out); print(out)
