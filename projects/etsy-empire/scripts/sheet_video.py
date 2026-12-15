#!/usr/bin/env python3
"""Listing-videó (12 s, hang nélkül, 1080x1080): a Dashboard valódi renderje, ahogy az adat bekerül.
python3 scripts/sheet_video.py <slug> <Example.xlsx>
Lépések: a naplólapok kitöltött sorainak 0/25/50/75/100%-a marad -> LibreOffice újraszámol -> Dashboard PNG -> ffmpeg átúsztatás.
"""
import sys, subprocess, tempfile, json
from pathlib import Path
from openpyxl import load_workbook
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
slug, src = sys.argv[1], Path(sys.argv[2])
P = ROOT / "termekek" / slug
LOGS = ["Income Log", "Expense Log", "Mileage Log", "Invoice Tracker", "Job Log", "Budget Tracker", "Guest List",
        "12-Month Checklist", "Payment Schedule"]
td = Path(tempfile.mkdtemp())
frames = []
for i, frac in enumerate((0.1, 0.3, 0.55, 0.8, 1.0)):
    wb = load_workbook(src)
    for ws in wb.worksheets:
        if ws.title not in LOGS:
            continue
        filled = [r for r in range(5, ws.max_row + 1) if ws.cell(row=r, column=1).value not in (None, "")]
        if ws.title == "12-Month Checklist":
            filled = [r for r in range(5, ws.max_row + 1) if ws.cell(row=r, column=4).value]
            for r in filled[int(len(filled) * frac):]:
                ws.cell(row=r, column=4).value = None
            continue
        for r in filled[max(1, int(len(filled) * frac)):]:
            for c in range(1, ws.max_column + 1):
                cell = ws.cell(row=r, column=c)
                if not (isinstance(cell.value, str) and cell.value.startswith("=")):
                    cell.value = None
    d = wb["Dashboard"]
    for ws in wb.worksheets:
        ws.sheet_state = "visible" if ws.title == "Dashboard" else "hidden"
    wb.active = wb.worksheets.index(d)
    d.print_area = "A1:L58"
    d.page_setup.fitToWidth = d.page_setup.fitToHeight = 1
    d.sheet_properties.pageSetUpPr.fitToPage = True
    x = td / f"f{i}.xlsx"
    wb.save(x)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(td), str(x)], check=True, capture_output=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", "1", "-l", "1", str(td / f"f{i}.pdf"), str(td / f"p{i}")], check=True)
    png = sorted(td.glob(f"p{i}*.png"))[0]
    im = Image.open(png).convert("RGB")
    bb = ImageChops.difference(im, Image.new("RGB", im.size, "white")).getbbox()
    im = im.crop((max(0, bb[0] - 30), max(0, bb[1] - 30), bb[2] + 30, bb[3] + 30))
    side = max(im.size)
    sq = Image.new("RGB", (side, side), "white")
    sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
    f = td / f"frame{i}.png"
    sq.resize((1080, 1080), Image.LANCZOS).save(f)
    frames.append(f)
out = P / "video" / "dashboard-fills-in.mp4"
out.parent.mkdir(exist_ok=True)
# 5 kép, 2.4 s mindegyik, 0.6 s átúsztatás -> ~12 s
args = ["ffmpeg", "-y", "-loglevel", "error"]
for f in frames:
    args += ["-loop", "1", "-t", "3.0", "-i", str(f)]
flt, prev, off = [], "0:v", 0.0
for k in range(1, len(frames)):
    off += 2.4
    lab = f"v{k}"
    flt.append(f"[{prev}][{k}:v]xfade=transition=fade:duration=0.6:offset={off:.1f}[{lab}]")
    prev = lab
args += ["-filter_complex", ";".join(flt), "-map", f"[{prev}]", "-an", "-r", "30", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "20", str(out)]
subprocess.run(args, check=True)
dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)], capture_output=True, text=True).stdout.strip()
print(out.relative_to(ROOT), dur, "s", round(out.stat().st_size / 1024), "KB")
