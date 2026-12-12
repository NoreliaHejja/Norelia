#!/usr/bin/env python3
"""Meglévő KDP papírborító gerincének igazítása új oldalszámhoz (2026-11-29).
A hátsó és az elülső panelt változatlanul megtartja, csak a gerinc szélessége változik (oldalszám × 0,002252 in, fehér papír).
  python3 scripts/kdp_cover_respine.py kdp/<csomag> <régi_oldalszám> [trim_w=8.5] [trim_h=11]
Az új oldalszámot az interior.pdf-ből olvassa. A régi borító mentése: cover-regi-<régi>.pdf.
"""
import shutil, subprocess, sys
from pathlib import Path
from PIL import Image

DPI = 300
d = Path(sys.argv[1]); old_n = int(sys.argv[2])
TW = float(sys.argv[3]) if len(sys.argv) > 3 else 8.5
TH = float(sys.argv[4]) if len(sys.argv) > 4 else 11
new_n = int([l for l in subprocess.run(["pdfinfo", str(d / "interior.pdf")], capture_output=True, text=True).stdout.splitlines() if l.startswith("Pages")][0].split()[1])
old_sp, new_sp = old_n * 0.002252, new_n * 0.002252
bak = d / f"cover-regi-{old_n}.pdf"
if not bak.exists():
    shutil.copy(d / "cover.pdf", bak)
tmp = d / "_respine"
subprocess.run(["pdftoppm", "-r", str(DPI), "-png", "-singlefile", str(bak), str(tmp)], check=True)
im = Image.open(str(tmp) + ".png").convert("RGB"); Path(str(tmp) + ".png").unlink()
x0 = round((0.125 + TW) * DPI)                  # gerinc bal éle (régi = új)
ox1 = round((0.125 + TW + old_sp) * DPI)        # régi gerinc jobb éle
W, H = round((0.25 + 2 * TW + new_sp) * DPI), round((TH + 0.25) * DPI)
nx1 = W - (im.width - ox1)                      # új gerinc jobb éle
out = Image.new("RGB", (W, H), im.getpixel(((x0 + ox1) // 2, H // 2)))
out.paste(im.crop((0, 0, x0, H)), (0, 0))
out.paste(im.crop((ox1, 0, im.width, H)), (nx1, 0))
mid = im.crop((x0, 0, ox1, H)).resize((nx1 - x0, H))  # a régi gerinc tartalma, kinyújtva
out.paste(mid, (x0, 0))
out.save(d / "cover.pdf", "PDF", resolution=DPI)
from pypdf import PdfReader, PdfWriter, Transformation
Win, Hin = 0.25 + 2 * TW + new_sp, TH + 0.25
r = PdfReader(d / "cover.pdf"); pg = r.pages[0]
pg.add_transformation(Transformation().scale(Win * 72 / float(pg.mediabox.width), Hin * 72 / float(pg.mediabox.height)))
pg.mediabox.upper_right = (Win * 72, Hin * 72); pg.cropbox.upper_right = (Win * 72, Hin * 72)
w = PdfWriter(); w.add_page(pg); w.write(d / "cover.pdf")
out.resize((W // 6, H // 6)).save(d / "cover-preview.jpg", quality=85)
print(d / "cover.pdf", f"{old_n} → {new_n} oldal, gerinc {old_sp:.4f} → {new_sp:.4f} in, méret {Win:.4f} x {Hin:.3f} in")
