#!/usr/bin/env python3
"""Borító-előlap (szöveg nélküli háttér) a Large Print Word Search KDP-könyvhöz: kék háttér, nagy betűrács, 4 bekarikázott szó.
   python3 scripts/make_ws_cover_art.py → kdp/large-print-word-search/front-art.png"""
import sys
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H = 2588, 3375; BG = (47, 93, 124)
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 120)
rnd = random.Random(7); n = 9; cell = 230
g = [[rnd.choice("ABCDEFGHIKLMNOPRSTUWY") for _ in range(n)] for _ in range(n)]
words = [("RELAX", 1, 2, 0, 1), ("SMILE", 4, 3, 0, 1), ("PUZZLE", 6, 1, 0, 1), ("CALM", 0, 7, 1, 0)]
if len(sys.argv) > 1 and sys.argv[1] == "wortsuche-grossdruck":  # német borító: német szavak
    words = [("RUHE", 1, 2, 0, 1), ("FREUDE", 4, 1, 0, 1), ("RAETSEL", 6, 1, 0, 1), ("LACHEN", 0, 8, 1, 0)]
for w, r, c, dr, dc in words:
    for i, ch in enumerate(w): g[r + dr * i][c + dc * i] = ch
img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
x0 = (W - n * cell) // 2; y0 = H - n * cell - 330
d.rounded_rectangle((x0 - 60, y0 - 60, x0 + n * cell + 60, y0 + n * cell + 60), 70, fill=(250, 248, 240))
for w, r, c, dr, dc in words:
    a = (x0 + c * cell + 18, y0 + r * cell + 18); L = len(w) - 1
    b = (x0 + (c + dc * L) * cell + cell - 18, y0 + (r + dr * L) * cell + cell - 18)
    d.rounded_rectangle((a, b), 100, outline=(217, 164, 65), width=22)
for r in range(n):
    for c in range(n):
        d.text((x0 + c * cell + cell // 2, y0 + r * cell + cell // 2), g[r][c], font=F, fill=(31, 42, 68), anchor="mm")
out = ROOT / "kdp" / (sys.argv[1] if len(sys.argv) > 1 else "large-print-word-search") / "front-art.png"; img.save(out); print(out)
