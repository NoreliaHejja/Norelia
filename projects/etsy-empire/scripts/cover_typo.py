#!/usr/bin/env python3
"""Tipográfiai könyvborító AI-kép nélkül (Nóra, 2026-12-01: „ne legyen sötét a teteje, könyvborítósabb, ne legyen AI-hatása”).
Világos, papírszerű, enyhén texturált háttér, nagy talpas cím, színes kiemelés, egyszerű vonalas motívum (PIL-rajz),
alcím, szerző alul. A self-help bestsellerek tipografikus borítóinak logikája.
  python3 scripts/cover_typo.py "Cím" "alcím" "Szerző" <motívum> "#színkód" <kimenet.jpg>
  motívum: heart | sprig | candle | house | star | none"""
import math, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SERIF_B = "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/crosextra/Caladea-Italic.ttf"
SANS = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
SANS_B = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
INK = (38, 34, 32)


def hx(s): s = s.lstrip("#"); return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def _wrap(d, text, f, maxw):
    o, c = [], ""
    for w in text.split():
        t = (c + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: c = t
        else: o.append(c); c = w
    return o + [c]


def paper(W, H, base=(247, 242, 233)):
    random.seed(7)
    img = Image.new("RGB", (W, H), base)
    n = Image.effect_noise((W // 4, H // 4), 18).resize((W, H)).filter(ImageFilter.GaussianBlur(1.2))
    return Image.blend(img, Image.merge("RGB", (n, n, n)).point(lambda v: v * 0 + v), 0.035)


def motif(d, kind, cx, cy, s, col, w):
    if kind == "heart":
        pts = [(cx + s * 16 * math.sin(t) ** 3 / 17, cy - s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17) for t in [i / 200 * 2 * math.pi for i in range(201)]]
        d.line(pts, fill=col, width=w, joint="curve")
    elif kind == "sprig":
        d.line([(cx, cy + s), (cx + s * .08, cy - s)], fill=col, width=w)
        for i in range(4):
            t = i / 3.5; bx, by = cx + s * .08 * (1 - t) , cy + s * .55 - i * s * .45
            for side in (-1, 1):
                L = s * (.55 - i * .07); ang = math.radians(-35 if side > 0 else -145)
                tipx, tipy = bx + L * math.cos(ang), by + L * math.sin(ang)
                mx, my = (bx + tipx) / 2, (by + tipy) / 2; nx, ny = -(tipy - by) * .28, (tipx - bx) * .28
                pts = [(bx + (tipx - bx) * u + nx * math.sin(math.pi * u) * sg, by + (tipy - by) * u + ny * math.sin(math.pi * u) * sg) for sg in (1, -1) for u in ([k / 20 for k in range(21)] if sg == 1 else [k / 20 for k in range(20, -1, -1)])]
                d.line(pts + [pts[0]], fill=col, width=w, joint="curve")
    elif kind == "candle":
        d.rectangle([cx - s * .28, cy - s * .2, cx + s * .28, cy + s], outline=col, width=w)
        d.line([(cx, cy - s * .2), (cx, cy - s * .38)], fill=col, width=w)
        d.ellipse([cx - s * .16, cy - s * .85, cx + s * .16, cy - s * .38], outline=col, width=w)
    elif kind == "house":
        d.line([(cx - s, cy), (cx, cy - s * .85), (cx + s, cy)], fill=col, width=w, joint="curve")
        d.rectangle([cx - s * .75, cy, cx + s * .75, cy + s], outline=col, width=w)
        d.rectangle([cx - s * .18, cy + s * .45, cx + s * .18, cy + s], outline=col, width=w)
    elif kind == "star":
        pts = []
        for i in range(11):
            r = s if i % 2 == 0 else s * .42; a = -math.pi / 2 + i * math.pi / 5
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        d.line(pts, fill=col, width=w, joint="curve")


def front(title, sub, author, kind, color, W=1800, H=2700, safe=170, cx=None, side=None):
    cx = W // 2 if cx is None else cx; side = safe if side is None else side
    acc = hx(color) if isinstance(color, str) else color
    img = paper(W, H); d = ImageDraw.Draw(img); maxw = 2 * min(cx - side, W - side - cx)
    # felső vékony színes sáv + sorozatnév
    d.rectangle([0, 0, W, int(H * .018)], fill=acc)
    d.text((cx, safe + 10), "A  GENTLE  LIFE  GUIDE", font=ImageFont.truetype(SANS_B, 40), fill=acc, anchor="ma")
    words = title.split()
    for size in range(250, 110, -10):
        ft = ImageFont.truetype(SERIF_B, size); tl = _wrap(d, title, ft, maxw)
        if len(tl) <= 4 and all(d.textlength(t, font=ft) <= maxw for t in tl): break
    y = int(H * .17)
    for i, t in enumerate(tl):
        d.text((cx, y), t, font=ft, fill=acc if i == len(tl) - 1 and len(tl) > 1 else INK, anchor="ma"); y += int(size * 1.0)
    y += 50; d.line([(cx - 120, y), (cx + 120, y)], fill=acc, width=5); y += 60
    fs = ImageFont.truetype(SERIF_I, 64)
    for t in _wrap(d, sub, fs, maxw - 60):
        d.text((cx, y), t, font=fs, fill=(80, 72, 66), anchor="ma"); y += 82
    ay = H - safe - 20
    mid = (y + ay - 120) // 2
    if kind != "none": motif(d, kind, cx, mid, min(220, (ay - 120 - y) // 3), acc, 9)
    au = " ".join("  ".join(author.upper().split()))
    d.text((cx, ay), au, font=ImageFont.truetype(SANS, 60), fill=INK, anchor="md")
    return img


if __name__ == "__main__":
    t, s, a, k, c, out = sys.argv[1:7]
    front(t, s, a, k, c).save(out, quality=92)
