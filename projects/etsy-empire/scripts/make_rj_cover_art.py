#!/usr/bin/env python3
"""Borító-előlap (szöveg nélküli háttér) a Reading Journal KDP-könyvhöz: sötétkék háttér, saját rajzolású könyvkupac + bögre (nem AI).
   python3 scripts/make_rj_cover_art.py → kdp/reading-journal/front-art.png"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent
W, H = 2588, 3375; BG = (62, 74, 107)
img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
cols = [(214, 170, 140), (236, 228, 210), (150, 172, 150), (196, 120, 110), (236, 200, 120), (170, 186, 214)]
y = H - 380; x0 = W // 2 - 760
for i, (w, h) in enumerate([(1500, 210), (1400, 170), (1460, 230), (1340, 160), (1420, 200), (1300, 180)]):
    off = [0, 60, 20, 90, 40, 110][i]
    d.rounded_rectangle((x0 + off, y - h, x0 + off + w, y), 22, fill=cols[i])
    d.rectangle((x0 + off + 70, y - h + 30, x0 + off + 100, y - 30), fill=BG)
    d.rectangle((x0 + off + w - 100, y - h + 30, x0 + off + w - 70, y - 30), fill=BG)
    y -= h + 14
# bögre a kupac tetején
mx, my = W // 2 + 120, y
d.rounded_rectangle((mx - 230, my - 380, mx + 230, my), 40, fill=(236, 228, 210))
d.ellipse((mx + 170, my - 300, mx + 380, my - 90), outline=(236, 228, 210), width=46)
for k in range(3):
    sx = mx - 110 + k * 110
    d.arc((sx - 40, my - 640, sx + 40, my - 440), 90, 270, fill=(236, 228, 210), width=14)
    d.arc((sx - 40, my - 520, sx + 40, my - 360), 270, 90, fill=(236, 228, 210), width=14)
out = ROOT / "kdp" / (sys.argv[1] if len(sys.argv)>1 else "reading-journal") / "front-art.png"; img.save(out); print(out)
