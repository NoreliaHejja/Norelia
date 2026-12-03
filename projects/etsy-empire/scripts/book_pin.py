#!/usr/bin/env python3
"""Könyv-pin AI nélkül (1000x1500): cím fent, a valódi borító árnyékkal, 3 pont (csak a könyvben valóban szereplő állítás), sáv alul.
  python3 scripts/book_pin.py <front.jpg> "Cím" "Alsó sáv" "pont1|pont2|pont3" <kimenet.jpg> [hex_háttér] [hex_sáv]"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"; FR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"


def hx(s): s = s.lstrip("#"); return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def wrap(d, t, f, w):
    out, cur = [], ""
    for x in t.split():
        s = (cur + " " + x).strip()
        if d.textlength(s, font=f) <= w: cur = s
        else: out.append(cur); cur = x
    return out + [cur]


def make(front, title, sub, bullets, dst, bg="ecf4f0", acc="b04a3a"):
    W, H = 1000, 1500; c = Image.new("RGB", (W, H), hx(bg)); d = ImageDraw.Draw(c)
    f = ImageFont.truetype(FB, 64); y = 70
    for ln in wrap(d, title, f, 880): d.text((W // 2, y), ln, font=f, fill=(44, 36, 32), anchor="ma"); y += 76
    bl = [b for b in bullets.split("|") if b]
    room = H - 150 - (y + 30) - 40 - 48 * len(bl)
    cv = Image.open(front).convert("RGB"); cv.thumbnail((620, room))
    sh = Image.new("RGBA", (cv.width + 60, cv.height + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([30, 30, cv.width + 30, cv.height + 30], fill=(0, 0, 0, 90)); sh = sh.filter(ImageFilter.GaussianBlur(18))
    x = (W - cv.width) // 2; cy = y + 30
    c.paste(sh, (x - 18, cy - 12), sh); c.paste(cv, (x, cy))
    yy = cy + cv.height + 40; fb = ImageFont.truetype(FR, 34)
    for b in bl: d.text((W // 2, yy), "✓ " + b, font=fb, fill=(70, 60, 55), anchor="ma"); yy += 48
    d.rounded_rectangle([200, H - 120, 800, H - 50], 35, fill=hx(acc))
    d.text((W // 2, H - 85), sub, font=ImageFont.truetype(FB, 32), fill="white", anchor="mm")
    c.save(dst, quality=92)


if __name__ == "__main__":
    make(*sys.argv[1:])
