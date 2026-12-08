#!/usr/bin/env python3
"""Valódi képernyőképek a táblázat-termékekről: munkalaponként 1 oldal (LibreOffice render).
python3 scripts/sheet_screens.py <Example.xlsx> <out_dir>  -> out_dir/<nn>-<Sheet>.png (2400 px széles)
"""
import sys, subprocess, tempfile, re
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
wb = load_workbook(src)
ROWS = {"Start Here": 30, "Dashboard": 58, "Profit and Loss": 40, "Year-End Summary": 35, "Settings": 32,
        "Monthly Summary": 19, "Pricing Calculator": 14, "Seating Plan": 16,
        "Client List": 14, "Supplies Tracker": 14, "Recurring Clients": 14, "Payment Schedule": 15, "Vendors": 12,
        "Budget Tracker": 22, "Invoice Tracker": 20, "Wedding Day Timeline": 15}
for ws in wb.worksheets:
    last_col = ws.max_column
    if ws.title == "Dashboard":
        last_col = 12
    if ws.title in ("Start Here",):
        last_col = 2
    rows = ROWS.get(ws.title, 26)
    ws.print_area = f"A1:{get_column_letter(last_col)}{rows}"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.gridLines = False
    ws.page_margins.left = ws.page_margins.right = ws.page_margins.top = ws.page_margins.bottom = 0.3
with tempfile.TemporaryDirectory() as td:
    tmp = Path(td) / "screens.xlsx"
    wb.save(tmp)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", td, str(tmp)], check=True, capture_output=True)
    subprocess.run(["pdftoppm", "-png", "-r", "220", str(Path(td) / "screens.pdf"), str(Path(td) / "p")], check=True)
    pages = sorted(Path(td).glob("p-*.png"))
    for i, (pg, ws) in enumerate(zip(pages, wb.worksheets), 1):
        name = re.sub(r"[^A-Za-z0-9]+", "-", ws.title).strip("-")
        pg.replace(out / f"{i:02d}-{name}.png")
    print(len(pages), "pages for", len(wb.worksheets), "sheets")
