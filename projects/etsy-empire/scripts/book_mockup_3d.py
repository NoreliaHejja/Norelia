#!/usr/bin/env python3
"""3D könyv-látványterv AI nélkül (Nóra, 2026-12-01): az előlap perspektívában, látszó gerinccel és lapélekkel,
árnyékkal, világos háttéren. Pinhez, Instagramhoz, A+ tartalomhoz, Etsy-képhez.
  python3 scripts/book_mockup_3d.py <front.jpg> <kimenet.jpg> [gerinc_szín_hex] [háttér_hex] [w h]
  (alap: 2000x2000, háttér meleg krém)"""
import sys
from PIL import Image, ImageDraw, ImageFilter


def hx(s): s = s.lstrip("#"); return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def coeffs(src, dst):
    import numpy as np
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def mockup(front, out, spine="#7a5a48", bg="#f3ece2", W=2000, H=2000):
    f = Image.open(front).convert("RGB")
    canvas = Image.new("RGB", (W, H), hx(bg))
    # enyhe háttér-átmenet
    g = Image.new("L", (W, H)); gd = ImageDraw.Draw(g)
    for y in range(H): gd.line([(0, y), (W, y)], fill=int(30 * y / H))
    canvas = Image.composite(Image.new("RGB", (W, H), (200, 188, 172)), canvas, g)
    bh = int(H * .72); bw = int(bh * f.width / f.height)
    x0, y0 = int(W * .30), int((H - bh) / 2) - 20
    sk = int(bw * .07)  # perspektíva: a jobb él rövidebb
    depth = int(bw * .11)  # gerinc szélessége a képen
    # előlap négyszög (bal él hosszabb, jobb él kicsit rövidebb)
    TL, BL = (x0, y0), (x0, y0 + bh)
    TR, BR = (x0 + bw, y0 + sk * .35), (x0 + bw, y0 + bh - sk * .35)
    # árnyék
    sh = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sh)
    sd.polygon([(x0 - depth + 30, y0 + bh - 10), (x0 + bw + 60, y0 + bh - sk * .35 - 10), (x0 + bw + 160, y0 + bh + 40), (x0 - depth + 60, y0 + bh + 70)], fill=150)
    sh = sh.filter(ImageFilter.GaussianBlur(45))
    canvas = Image.composite(Image.new("RGB", (W, H), (60, 48, 40)), canvas, sh.point(lambda v: int(v * .6)))
    d = ImageDraw.Draw(canvas)
    # gerinc (bal oldalt, perspektívában)
    sp = hx(spine); spd = tuple(int(c * .78) for c in sp)
    d.polygon([(x0 - depth, y0 + sk * .5), TL, BL, (x0 - depth, y0 + bh - sk * .5)], fill=spd)
    for i in range(6):  # finom gerinc-fény
        xx = x0 - depth + int(depth * (.15 + i * .02))
        d.line([(xx, y0 + sk * .5 + 4), (xx, y0 + bh - sk * .5 - 4)], fill=tuple(min(255, c + 18 - i * 3) for c in spd), width=2)
    # lapélek (jobb oldalt, kicsit kilógnak)
    pe = int(bw * .018)
    d.polygon([TR, (TR[0] + pe, TR[1] + pe * .6), (BR[0] + pe, BR[1] - pe * .2), BR], fill=(238, 232, 220))
    for k in range(0, pe, 3): d.line([(TR[0] + k, TR[1] + k * .6), (BR[0] + k, BR[1] - k * .2)], fill=(214, 206, 192), width=1)
    # előlap perspektívában
    src = [(0, 0), (f.width, 0), (f.width, f.height), (0, f.height)]
    dst = [TL, TR, BR, BL]
    c = coeffs(src, dst)
    warped = f.transform((W, H), Image.PERSPECTIVE, c, Image.BICUBIC, fillcolor=f.getpixel((f.width // 2, f.height - 3)))
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(dst, fill=255)
    canvas.paste(warped, (0, 0), m)
    # gerinc melletti hajtás-árnyék + fényfolt az előlapon
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    for i in range(40): ld.line([(x0 + i, y0 + 2), (x0 + i, y0 + bh - 2)], fill=(0, 0, 0, int(70 * (1 - i / 40))))
    for i in range(0, 260, 2): ld.line([(x0 + bw * .55 + i, y0), (x0 + bw * .35 + i, y0 + bh)], fill=(255, 255, 255, int(16 * (1 - abs(i - 130) / 130))))
    lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", (W, H), 0), m))
    canvas.paste(lay, (0, 0), lay)
    canvas.save(out, quality=92)


if __name__ == "__main__":
    a = sys.argv[1:]
    mockup(a[0], a[1], *(a[2:4]), *[int(x) for x in a[4:6]])
