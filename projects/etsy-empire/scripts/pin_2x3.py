#!/usr/bin/env python3
"""Álló Pinterest-pin (1000x1500, 2:3) életképből + címsáv (Nóra, 2026-11-29: napi 6 pin, álló formátum).
  python3 scripts/pin_2x3.py <kép.jpg> "Cím" "alcím" <kimenet.jpg>
Felül a fotó (1000x1140, középre vágva), alul krémszínű sáv: nagy, félkövér cím (max 2 sor) + kis alcím."""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H, PH = 1000, 1500, 1140
FB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
CREAM, DARK, ACC = (251, 246, 238), (44, 36, 32), (176, 74, 58)


def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w
    return out + [cur]


def make(src, title, sub, dst):
    im = Image.open(src).convert("RGB")
    r = max(W / im.width, PH / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - PH) // 2
    c = Image.new("RGB", (W, H), CREAM); c.paste(im.crop((x, y, x + W, y + PH)), (0, 0))
    d = ImageDraw.Draw(c)
    for size in (70, 64, 58, 52):
        f = ImageFont.truetype(FB, size); lines = wrap(d, title, f, W - 100)
        if len(lines) <= 2: break
    y0 = PH + 40
    for ln in lines:
        d.text((W // 2, y0), ln, font=f, fill=DARK, anchor="ma"); y0 += size + 12
    d.rounded_rectangle((W // 2 - 60, y0 + 8, W // 2 + 60, y0 + 14), 3, fill=ACC)
    d.text((W // 2, y0 + 36), sub, font=ImageFont.truetype(FR, 34), fill=(110, 96, 88), anchor="ma")
    c.save(dst, quality=90)


if __name__ == "__main__":
    make(*sys.argv[1:5])
