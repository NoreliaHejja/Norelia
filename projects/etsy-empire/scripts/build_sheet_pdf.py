#!/usr/bin/env python3
"""Vevői PDF (Google Sheets másolási link + útmutató) és Excel ZIP egy táblázat-termékhez.

python3 scripts/build_sheet_pdf.py <slug>
listing.json "sheets_links": {"blank": "https://docs.google.com/spreadsheets/d/<ID>/copy", "example": "..."}
Ha még nincs link, a PDF-ben PLACEHOLDER áll, és a szkript figyelmeztet: ilyen PDF NEM mehet fel.
"""
import json, sys, subprocess, tempfile, zipfile, html
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sheet_themes import THEMES, css as theme_css

ROOT = Path(__file__).resolve().parent.parent
slug = sys.argv[1]
P = ROOT / "termekek" / slug
L = json.loads((P / "listing.json").read_text())
files = P / "files"
links = L.get("sheets_links") or {}
blank = links.get("blank") or "PLACEHOLDER-LINK-BLANK"
example = links.get("example") or "PLACEHOLDER-LINK-EXAMPLE"
name = L["kepek_terv"][0]["felirat"]
pdf_path = P / L["files"][0]
zip_path = P / L["files"][1]
finance = "bookkeeping" in slug
e = html.escape

tabs = "".join(f"<tr><td><b>{e(a)}</b></td><td>{e(b)}</td></tr>" for a, b in L["tabs"])
HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@page{{size:Letter;margin:0.7in}}
body{{font-family:Inter,sans-serif;color:#22393C;font-size:12.5pt;line-height:1.45}}
h1{{color:#2F5D62;font-size:28pt;line-height:1.1;margin:0 0 6pt}}
h2{{color:#2F5D62;font-size:16pt;margin:22pt 0 6pt}}
.sub{{color:#5B6B6D;font-size:13pt;margin-bottom:18pt}}
.btn{{display:block;background:#2F5D62;color:#fff;text-decoration:none;padding:14pt 18pt;border-radius:10pt;font-weight:700;font-size:15pt;margin:10pt 0 4pt;text-align:center}}
.btn.alt{{background:#D9A441}}
.url{{font-size:9pt;color:#5B6B6D;word-break:break-all}}
ol li,ul li{{margin:4pt 0}}
table{{border-collapse:collapse;width:100%;font-size:11pt}}
td{{border-bottom:1px solid #E2E6E6;padding:5pt 6pt;vertical-align:top}}
.note{{background:#FFF9EC;border-left:4pt solid #D9A441;padding:10pt 14pt;margin:14pt 0;font-size:11pt}}
.small{{font-size:9.5pt;color:#5B6B6D}}
.pb{{page-break-before:always}}
</style></head><body>
<h1>{e(name)}</h1>
<div class="sub">Thank you for your purchase! Your Google Sheets links and quick-start guide are below.</div>

<h2>1. Google Sheets</h2>
<a class="btn" href="{e(blank)}">MAKE A COPY: BLANK VERSION</a>
<div class="url">{e(blank)}</div>
<a class="btn alt" href="{e(example)}">MAKE A COPY: EXAMPLE VERSION (sample data)</a>
<div class="url">{e(example)}</div>
<ol>
<li>Sign in to your free Google account.</li>
<li>Click a button above. Google asks: <i>"Would you like to make a copy?"</i> Click <b>Make a copy</b>.</li>
<li>Your own copy opens in your Google Drive. Only you can see it until you share it.</li>
<li>Rename it if you like (click the file name at the top).</li>
</ol>
<div class="note">Tip: if your dates look wrong, go to <b>File &gt; Settings &gt; Locale</b> and pick your country. Dates are shown as e.g. <i>Jan 5, 2027</i>, so they read the same everywhere.</div>

<h2>2. Microsoft Excel</h2>
<ol>
<li>Download the ZIP file from your Etsy purchase page.</li>
<li>Unzip it (double-click on Mac; right-click &gt; Extract All on Windows).</li>
<li>Open the <b>Blank</b> .xlsx file in Excel 2016 or newer. The <b>Example</b> file shows sample data.</li>
<li>If Excel shows a yellow "Protected View" bar, click <b>Enable Editing</b>.</li>
</ol>

<h2>3. Start on the "Start Here" tab</h2>
<ul>
<li><b>Cream cells</b> are for you to type in. <b>Grey cells</b> calculate by themselves.</li>
<li>Grey cells are protected so formulas don't break by accident. No password: Google Sheets: Data &gt; Protect sheets and ranges. Excel: Review &gt; Unprotect Sheet.</li>
<li>Fill in the <b>Settings</b> tab first. Drop-down lists and reports use it.</li>
</ul>

<h2 class="pb">What's inside</h2>
<table>{tabs}</table>

<h2>Good to know</h2>
<ul>
<li>For {"use in one business" if finance else "personal use"}. Please do not resell or share the file or the links.</li>
{"<li>This template is an organizing tool. It is not financial, tax or legal advice. Please check your figures with your bank statements and your accountant.</li>" if finance else "<li>Planning aid only. Always check contracts and payment terms with your vendors.</li>"}
<li>Need help? Message us on Etsy. We answer every message.</li>
</ul>
<p class="small">Designed by AureliaVenn. This template was created with the help of digital tools, including AI, and was reviewed and tested by us.</p>
</body></html>"""

HTML = theme_css(HTML, slug).replace("h1{{", "h1{{").replace("</style>", "h1,h2{" + THEMES[slug]["head_css"].replace("letter-spacing:-2px", "").replace("letter-spacing:-1.5px", "") + "}</style>", 1)
NODE = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[1]);await p.pdf({path:process.argv[2],format:'Letter',printBackground:true});await b.close();})();"""
with tempfile.TemporaryDirectory() as td:
    h = Path(td) / "guide.html"
    h.write_text(HTML)
    subprocess.run(["node", "-e", NODE, str(h), str(pdf_path)], check=True)

xl = sorted(files.glob("*.xlsx"))
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for f in xl:
        z.write(f, f.name)
for f in (pdf_path, zip_path):
    assert len(f.name) <= 70, f.name
    print(f.name, round(f.stat().st_size / 1024), "KB")
if "PLACEHOLDER" in blank + example:
    print("FIGYELEM: nincs Google Sheets link a listing.json-ban -> ez a PDF NEM tölthető fel.")
