#!/usr/bin/env python3
"""„Editorial” előlap (Nóra, 2026-12-01: a jó borítók mintájára): teljes kifutó kép, sötét átmenet fent és lent,
nagy talpas, nagybetűs cím, vékony vonal, kis alcím, szerző ritkított nagybetűvel alul. Nincs fehér doboz.
  python3 scripts/cover_editorial.py <kép> "CÍM" "alcím" "SZERZŐ" <kimenet.jpg> [w_px h_px]   (alap: 1800x2700 = 6x9 in @300)
A build_book.py ezt hívja, ha book.json "cover_style": "editorial"."""
import sys
from PIL import Image, ImageDraw, ImageFont

SERIF_B = "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/crosextra/Caladea-Regular.ttf"
SANS = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"


def _font(p, s):
    try: return ImageFont.truetype(p, s)
    except OSError: return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", s)


def _wrap(d, text, f, maxw):
    o, c = [], ""
    for w in text.split():
        t = (c + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: c = t
        else: o.append(c); c = w
    return o + [c]


def front(art, title, sub, author, W=1800, H=2700, safe=150, cx=None, side=None):
    cx = W // 2 if cx is None else cx; side = safe if side is None else side
    a = Image.open(art).convert("RGB"); r = max(W / a.width, H / a.height)
    a = a.resize((int(a.width * r), int(a.height * r)), Image.LANCZOS)
    a = a.crop(((a.width - W) // 2, (a.height - H) // 2, (a.width - W) // 2 + W, (a.height - H) // 2 + H))
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10))); maxw = 2 * min(cx - side, W - side - cx)
    for size in range(230, 110, -10):
        ft = _font(SERIF_B, size); tl = _wrap(tmp, title.upper(), ft, maxw)
        if len(tl) <= 3 and all(tmp.textlength(t, font=ft) <= maxw for t in tl): break
    fs = _font(SERIF, 58); sl = _wrap(tmp, sub, fs, maxw - 80)
    block = safe + 20 + len(tl) * int(size * 1.02) + 70 + len(sl) * 72 + 60
    ov = Image.new("L", (W, H), 0); od = ImageDraw.Draw(ov); fade = int(block * 1.45)
    for y in range(fade): od.line([(0, y), (W, y)], fill=int(215 if y < block else 215 * (1 - (y - block) / (fade - block)) ** 1.2))
    for y in range(int(H * .78), H): od.line([(0, y), (W, y)], fill=int(190 * max(0.0, (y - H * .78) / (H * .22)) ** 1.4))
    img = Image.composite(Image.new("RGB", (W, H), (22, 19, 16)), a, ov)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    def txt(xy, t, f, fill, anchor):
        sd.text((xy[0] + 4, xy[1] + 5), t, font=f, fill=(0, 0, 0, 150), anchor=anchor); layers.append((xy, t, f, fill, anchor))
    layers = []; y = safe + 20
    for t in tl: txt((cx, y), t, ft, (255, 250, 240), "ma"); y += int(size * 1.02)
    liney = y + 25; y += 70
    for t in sl: txt((cx, y), t, fs, (250, 242, 228), "ma"); y += 72
    from PIL import ImageFilter
    img.paste(sh.filter(ImageFilter.GaussianBlur(6)), (0, 0), sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(img)
    for xy, t, f, fill, anchor in layers: d.text(xy, t, font=f, fill=fill, anchor=anchor)
    d.line([(cx - 140, liney), (cx + 140, liney)], fill=(235, 205, 150), width=5)
    fa = _font(SANS, 58); au = "   ".join(author.upper().split()); au = " ".join(au)
    d.text((cx, H - safe - 20), au, font=fa, fill=(255, 250, 240), anchor="md")
    return img


if __name__ == "__main__":
    art, title, sub, author, out = sys.argv[1:6]
    wh = [int(x) for x in sys.argv[6:8]] or [1800, 2700]
    front(art, title, sub, author, *wh).save(out, quality=92)
