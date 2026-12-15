#!/usr/bin/env python3
"""Fotós könyvborító (Nóra, 2026-12-01, referencia: „Helping Mom” – Michael Crawford): teljes kifutó, valósághű fotó,
fent a szerző neve, alatta NAGY fehér talpas cím, kis fehér alcím; csak enyhe, átlátszó árnyalás a szöveg mögött (nem sötét sáv).
  python3 scripts/cover_photo.py <fotó> "Cím" "alcím" "Szerző" <kimenet.jpg>
Fotó: valósághű (film-hatás, természetes fény, arc nem látszik), a felső ~40% nyugodt, világos/elmosott háttér."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SERIF = "/usr/share/fonts/truetype/crosextra/Caladea-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"
SANS = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"


def _wrap(d, text, f, maxw):
    o, c = [], ""
    for w in text.split():
        t = (c + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: c = t
        else: o.append(c); c = w
    return o + [c]


def front(photo, title, sub, author, W=1800, H=2700, safe=170, cx=None, side=None):
    cx = W // 2 if cx is None else cx; side = safe if side is None else side
    a = Image.open(photo).convert("RGB"); r = max(W / a.width, H / a.height)
    a = a.resize((int(a.width * r), int(a.height * r)), Image.LANCZOS)
    img = a.crop(((a.width - W) // 2, 0, (a.width - W) // 2 + W, H))  # felül igazítva: a nyugodt rész fent marad
    tmp = ImageDraw.Draw(img); maxw = 2 * min(cx - side, W - side - cx)
    for size in range(300, 120, -10):
        ft = ImageFont.truetype(SERIF_B, size); tl = _wrap(tmp, title.upper(), ft, maxw)
        if len(tl) <= 3 and all(tmp.textlength(t, font=ft) <= maxw for t in tl): break
    fs = ImageFont.truetype(SANS, 46); sl = _wrap(tmp, sub, fs, maxw)
    fa = ImageFont.truetype(SERIF, 72)
    block = safe + 110 + len(tl) * int(size * .98) + 40 + len(sl) * 60 + 40
    # enyhe árnyalás csak a szövegblokk mögött (max. 32%), hogy a fehér betű olvasható legyen – nem sötét sáv
    ov = Image.new("L", (W, H), 0); od = ImageDraw.Draw(ov)
    for y in range(int(block * 1.25)): od.line([(0, y), (W, y)], fill=int(82 * max(0.0, 1 - y / (block * 1.25)) ** 0.8))
    img = Image.composite(Image.new("RGB", (W, H), (25, 22, 20)), img, ov)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); items = []
    def put(xy, t, f, fill): sd.text((xy[0] + 3, xy[1] + 4), t, font=f, fill=(0, 0, 0, 170), anchor="ma"); items.append((xy, t, f, fill))
    y = safe; put((cx, y), author, fa, (255, 255, 255)); y += 110
    for t in tl: put((cx, y), t, ft, (255, 255, 255)); y += int(size * .98)
    y += 40
    for t in sl: put((cx, y), t, fs, (255, 255, 255)); y += 60
    blur = sh.filter(ImageFilter.GaussianBlur(7)); img.paste(blur, (0, 0), blur)
    d = ImageDraw.Draw(img)
    for xy, t, f, fill in items: d.text(xy, t, font=f, fill=fill, anchor="ma")
    return img


if __name__ == "__main__":
    p, t, s, a, out = sys.argv[1:6]
    front(p, t, s, a).save(out, quality=92)
