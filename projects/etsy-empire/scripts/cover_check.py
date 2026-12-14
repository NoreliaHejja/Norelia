#!/usr/bin/env python3
"""Borító-ellenőrző lap (konyvborito skill). Egy képen: teljes méret, Amazon-találati bélyeg (160 px és 80 px széles),
szürkeárnyalat, és ha megadod, versenytárs-borítók bélyegei mellé téve. Kiírja a cím-sáv kontrasztját is.
  python3 scripts/cover_check.py <borito.jpg> <kimenet.png> [--cim-sav 0.05-0.40] [versenytars1.jpg ...]
--cim-sav: a cím függőleges helye a borító magasságának arányában (alap: 0.05-0.40, a photo/editorial stílusé).
Mérce: cím-sáv Michelson-kontraszt (szöveg vs. háttér, 5/95 percentilis) >= 0.55, és a 80 px-es bélyegen a cím olvasható."""
import sys
from PIL import Image, ImageDraw, ImageOps

args = sys.argv[1:]
if len(args) < 2: sys.exit(__doc__)
src, out = args[0], args[1]; rest = args[2:]
band = (0.05, 0.40)
if "--cim-sav" in rest:
    i = rest.index("--cim-sav"); a, b = rest[i + 1].split("-"); band = (float(a), float(b)); rest = rest[:i] + rest[i + 2:]
cov = Image.open(src).convert("RGB")

def thumb(im, w):
    r = w / im.width; return im.resize((w, int(im.height * r)), Image.LANCZOS)

g = ImageOps.grayscale(cov)
crop = g.crop((0, int(g.height * band[0]), g.width, int(g.height * band[1])))
px = sorted(crop.getdata()); lo = px[int(len(px) * .05)]; hi = px[int(len(px) * .95)]
mich = (hi - lo) / (hi + lo + 1e-6)
H = 900
full = thumb(cov, int(H * cov.width / cov.height))
t160, t80 = thumb(cov, 160), thumb(cov, 80)
gray = thumb(ImageOps.grayscale(cov).convert("RGB"), 160)
comps = [thumb(Image.open(p).convert("RGB"), 160) for p in rest]
W = full.width + 40 + 160 + 40 + max(1, len(comps) + 1) * 180 + 40
sheet = Image.new("RGB", (W, H + 80), "white"); d = ImageDraw.Draw(sheet)
sheet.paste(full, (20, 60)); x = full.width + 60
sheet.paste(t160, (x, 60)); sheet.paste(t80, (x, 60 + t160.height + 30)); sheet.paste(gray, (x, 60 + t160.height + t80.height + 60))
d.text((x, 30), "160px / 80px / szurke", fill="black")
cx = x + 220; d.text((cx, 30), "belyeg-sor (sajat + versenytars)", fill="black")
for i, im in enumerate([t160] + comps): sheet.paste(im, (cx + i * 180, 60))
ok = mich >= 0.55
d.text((20, 20), f"cim-sav kontraszt: {mich:.2f} ({'OK' if ok else 'GYENGE'})", fill="green" if ok else "red")
sheet.save(out)
print(f"kontraszt={mich:.2f} {'OK' if ok else 'GYENGE'} -> {out}")
