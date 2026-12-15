#!/usr/bin/env python3
"""ENGLISH (US) version for Etsy (2026-12-01): Cleaning Business Pricing Kit. Generated from build_kit.py by string replacement.

Output: products/Kalkulations-Kit_Reinigungsfirma_v1.0.xlsx
Sheets: Start · Stundensatz · Leistungswerte · Objektkalkulation · Angebot

After building, ALWAYS recalculate and check for formula errors (LibreOffice), e.g.:
    python3 <xlsx-skill>/scripts/recalc.py products/Kalkulations-Kit_Reinigungsfirma_v1.0.xlsx 60
Expected with the example values: Mindest-Stundensatz netto 29,75 €/h;
example office 360 m² -> Monatspreis netto 1.046,71 € (2,91 €/m²).

Rules: German UI text, Arial, inputs = yellow fill + blue font, formulas black,
cross-sheet links green. Only Excel-2007-era functions (Google Sheets compatible).
"""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "products" / "Cleaning-Business-Pricing-Kit_v1.0.xlsx"

F = "Arial"
PETROL = "0F4C5C"
FOAM = "E6F6F1"
YELLOW = "FFF4C2"
GREY = "5B6975"
LINE = "D5DDDF"


def font(bold=False, size=10, color="000000", italic=False):
    return Font(name=F, bold=bold, size=size, color=color, italic=italic)


INP_FONT = font(color="0000FF")
INP_FILL = PatternFill("solid", fgColor=YELLOW)
HEAD_FILL = PatternFill("solid", fgColor=PETROL)
RES_FILL = PatternFill("solid", fgColor=FOAM)
thin = Side(style="thin", color=LINE)
BOX = Border(top=thin, bottom=thin, left=thin, right=thin)
EUR = '"$"#,##0.00;-"$"#,##0.00;"-"'
EUR0 = '"$"#,##0;-"$"#,##0;"-"'
PCT = "0.0%"
NUM1 = '#,##0.0;-#,##0.0;"-"'
NUM2 = '#,##0.00;-#,##0.00;"-"'
LINK = font(color="008000")


def base(ws, widths):
    ws.sheet_view.showGridLines = False
    for col, w in widths.items():
        ws.column_dimensions[col].width = w


def title(ws, text, sub):
    ws["A1"] = text
    ws["A1"].font = font(True, 16, PETROL)
    ws["A2"] = sub
    ws["A2"].font = font(size=10, color=GREY, italic=True)
    ws.row_dimensions[1].height = 26


def inp(c, v, fmt=None):
    c.value = v
    c.font = INP_FONT
    c.fill = INP_FILL
    c.border = BOX
    if fmt:
        c.number_format = fmt


def label(c, v, bold=False):
    c.value = v
    c.font = font(bold)


def header_row(ws, row, labels):
    for i, t in enumerate(labels):
        c = ws.cell(row=row, column=i + 1, value=t)
        c.font = font(True, 10, "FFFFFF")
        c.fill = HEAD_FILL
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = BOX
    ws.row_dimensions[row].height = 30


def section(ws, cell, text):
    ws[cell] = text
    ws[cell].font = font(True, 11, PETROL)


PR = "'Production Rates'"
JP = "'Job Pricing'"
wb = Workbook()

# ---------------- Start ----------------
ws = wb.active
ws.title = "Start"
base(ws, {"A": 4, "B": 30, "C": 70})
ws["B2"] = "Cleaning Business Pricing Kit"
ws["B2"].font = font(True, 18, PETROL)
ws["B3"] = "Hourly rate · Job pricing · Proposal  |  Version 1.0"
ws["B3"].font = font(size=10, color=GREY)
rows = [
    ("How to use this template", None),
    ("1. Hourly Rate", "Enter wages, paid time off and overhead. Result: your minimum billable hourly rate."),
    ("2. Production Rates", "Square feet per hour for each area type. Adjust them to your own experience."),
    ("3. Job Pricing", "Enter areas, square feet and cleanings per week. Result: hours and monthly price."),
    ("4. Proposal", "Fills in automatically from Job Pricing. Add your company and client details, then print or save as PDF."),
    ("", None),
    ("Colors", None),
    ("Yellow cell, blue text", "Input: enter your own numbers here."),
    ("Black text", "Formula: calculated automatically, please do not overwrite."),
    ("Green text", "Value comes from another sheet."),
    ("", None),
    ("Notes", None),
    ("Sample values", "All pre-filled numbers are examples. Replace them with your own."),
    ("Payroll costs", "Percentages are rough estimates. Your accountant or payroll provider can give you the exact figures for your state and business."),
    ("Sales tax", "Many US states do not tax janitorial services, some do. Set your rate on the Hourly Rate sheet (0% if not taxable). Not tax advice."),
    ("Google Sheets", "Upload the file to Google Drive and open it with Google Sheets. All formulas work."),
]
r = 5
for a, b in rows:
    if b is None and a:
        ws.cell(row=r, column=2, value=a).font = font(True, 11, PETROL)
    else:
        ws.cell(row=r, column=2, value=a).font = font(True)
        c = ws.cell(row=r, column=3, value=b)
        c.font = font()
        c.alignment = Alignment(wrap_text=True, vertical="top")
    r += 1
ws["B12"].fill = INP_FILL
ws["B12"].font = font(True, color="0000FF")
ws["B14"].font = font(True, color="008000")

# ---------------- Stundensatz ----------------
s = wb.create_sheet("Hourly Rate")
base(s, {"A": 44, "B": 16, "C": 58})
title(s, "Hourly Rate Calculator", "What does one billable cleaning hour need to cost at minimum?")

section(s, "A4", "Wages")
label(s["A5"], "Cleaner hourly wage"); inp(s["B5"], 16.00, EUR)
s["C5"] = "What you actually pay per hour"
label(s["A6"], "Employer payroll taxes (FICA, FUTA, SUTA)"); inp(s["B6"], 0.11, PCT)
s["C6"] = "Estimate: FICA 7.65% + unemployment taxes; check with your payroll provider"
label(s["A7"], "Workers' comp and other benefits"); inp(s["B7"], 0.06, PCT)
s["C7"] = "Varies a lot by state and carrier; estimate, please check"
label(s["A8"], "Total payroll burden"); s["B8"] = "=B6+B7"; s["B8"].number_format = PCT
label(s["A9"], "Labor cost per paid hour"); s["B9"] = "=B5*(1+B8)"; s["B9"].number_format = EUR

section(s, "A11", "Paid time not worked (per year, per full-time cleaner)")
label(s["A12"], "Workdays per year (5-day week)"); inp(s["B12"], 260, "0")
label(s["A13"], "Paid vacation days"); inp(s["B13"], 10, "0")
label(s["A14"], "Paid holidays"); inp(s["B14"], 6, "0")
label(s["A15"], "Paid sick days (average)"); inp(s["B15"], 5, "0")
label(s["A16"], "Productive days"); s["B16"] = "=B12-B13-B14-B15"; s["B16"].number_format = "0"
label(s["A17"], "Productive time (share)"); s["B17"] = "=IF(B12>0,B16/B12,0)"; s["B17"].number_format = PCT
s["C17"] = "You pay 100%, but only this share is worked"
label(s["A18"], "Labor cost per productive hour"); s["B18"] = "=IF(B17>0,B9/B17,0)"; s["B18"].number_format = EUR

section(s, "A20", "Monthly overhead")
gk = [("Office / rent", 300), ("Vehicles (payment, gas, insurance)", 900),
      ("General liability insurance and bonding", 150), ("Accountant / bookkeeping", 200),
      ("Phone, software, internet", 100), ("Owner salary (if you do not clean yourself)", 0),
      ("Marketing", 150), ("Other", 150)]
r = 21
for name, v in gk:
    label(s.cell(row=r, column=1), name); inp(s.cell(row=r, column=2), v, EUR0); r += 1
s["C26"] = "Do not forget to pay yourself if you are not cleaning"
label(s["A29"], "Total monthly overhead", True)
s["B29"] = "=SUM(B21:B28)"; s["B29"].number_format = EUR0; s["B29"].font = font(True)
label(s["A30"], "Billable hours per month (all cleaners)"); inp(s["B30"], 800, "#,##0")
s["C30"] = "Hours you actually bill to clients"
label(s["A31"], "Overhead per billable hour"); s["B31"] = "=IF(B30>0,B29/B30,0)"; s["B31"].number_format = EUR

section(s, "A33", "Supplies, profit, tax")
label(s["A34"], "Supplies and chemicals per hour"); inp(s["B34"], 1.00, EUR)
s["C34"] = "Rough guide for janitorial work: $0.75–1.50 per hour"
label(s["A35"], "Profit margin (markup on cost)"); inp(s["B35"], 0.15, PCT)
label(s["A36"], "Sales tax rate (if your state taxes cleaning)"); inp(s["B36"], 0, PCT)
s["C36"] = "0% in many states; check your state rules"

section(s, "A38", "Result")
res = [("Labor cost per productive hour", "=B18"), ("Overhead per hour", "=B31"),
       ("Supplies per hour", "=B34"), ("Total cost per hour", "=B39+B40+B41"),
       ("Profit", "=B42*B35"), ("Minimum billable rate (before tax)", "=B42+B43"),
       ("Minimum rate incl. sales tax", "=B44*(1+B36)")]
r = 39
for name, f in res:
    a = s.cell(row=r, column=1, value=name)
    b = s.cell(row=r, column=2, value=f)
    b.number_format = EUR
    for c in (a, b):
        c.fill = RES_FILL; c.border = BOX
    a.font = font(r in (42, 44)); b.font = font(r in (42, 44))
    r += 1
s["A44"].font = font(True, 12, PETROL); s["B44"].font = font(True, 12, PETROL)
s["C44"] = "Job Pricing uses this value automatically"
for rr in range(4, 46):
    s.cell(row=rr, column=3).font = font(size=9, color=GREY)
s.freeze_panes = "A4"

# ---------------- Leistungswerte ----------------
l = wb.create_sheet("Production Rates")
base(l, {"A": 34, "B": 18, "C": 60})
title(l, "Production Rates, Commercial Cleaning",
      "Rough guide: square feet one cleaner can clean per hour. Adjust to your buildings.")
header_row(l, 4, ["Area type", "Production rate (sq ft/h)", "Note"])
lw = [("Office, hard floor", 2200, "Average furniture"), ("Office, carpet", 2000, "Vacuuming takes longer"),
      ("Office, heavily furnished", 1500, "Many workstations, lots of clutter"),
      ("Hallway / corridor", 3200, "Little furniture"),
      ("Lobby / entrance", 2400, "Glass doors and entry mats"),
      ("Stairwell", 1600, "Per sq ft of floor incl. stairs"), ("Restroom", 650, "High effort, hygiene"),
      ("Breakroom / kitchenette", 1200, "Sink, appliance exteriors"), ("Conference room", 2400, ""), ("Locker room / showers", 1000, ""),
      ("Medical / exam room", 1300, "Price disinfection separately if needed"),
      ("Storage room", 4300, "Floor only"),
      ("Warehouse / workshop", 2700, "Depends heavily on soil level"),
      ("Custom area 1", 1600, "Rename and set your own rate"),
      ("Custom area 2", 1600, "Rename and set your own rate")]
r = 5
for name, v, h in lw:
    inp(l.cell(row=r, column=1), name); inp(l.cell(row=r, column=2), v, "#,##0")
    c = l.cell(row=r, column=3, value=h); c.font = font(size=9, color=GREY); c.border = BOX
    r += 1
l["A21"] = ("Rough guide values from day-to-day janitorial work. Real rates depend on furniture, "
            "soil level and staff. Time a test cleaning in every new building.")
l["A21"].font = font(size=9, color=GREY, italic=True)
l.merge_cells("A21:C22")
l["A21"].alignment = Alignment(wrap_text=True, vertical="top")

# ---------------- Objektkalkulation ----------------
o = wb.create_sheet("Job Pricing")
base(o, {"A": 26, "B": 28, "C": 12, "D": 13, "E": 13, "F": 13, "G": 13, "H": 15})
title(o, "Job Pricing", "Enter areas and frequency; hours and monthly price are calculated.")
label(o["A4"], "Client"); inp(o["B4"], "Sample Dental Group LLC")
label(o["A5"], "Building / address"); inp(o["B5"], "120 Main Street, Suite 200")
label(o["D4"], "Hourly rate")
o["F4"] = "='Hourly Rate'!B44"; o["F4"].number_format = EUR; o["F4"].font = LINK
o["G4"] = "from Hourly Rate sheet"; o["G4"].font = font(size=9, color=GREY)
label(o["D5"], "Weeks per month"); inp(o["F5"], 4.33, NUM2)
o["G5"] = "52 weeks ÷ 12"; o["G5"].font = font(size=9, color=GREY)

header_row(o, 7, ["Area", "Area type", "Size (sq ft)", "Rate\n(sq ft/h)", "Cleanings\nper week",
                  "Hours per\ncleaning", "Hours\nper month", "Cost\nper month"])
ex = [("Offices", "Office, carpet", 2600, 3), ("Hallway", "Hallway / corridor", 650, 3),
      ("Restrooms", "Restroom", 200, 5), ("Breakroom", "Breakroom / kitchenette", 130, 5),
      ("Conference", "Conference room", 320, 1)]
FIRST, LAST = 8, 27
dv = DataValidation(type="list", formula1="='Production Rates'!$A$5:$A$19", allow_blank=True)
o.add_data_validation(dv)
for r in range(FIRST, LAST + 1):
    vals = ex[r - FIRST] if r - FIRST < len(ex) else (None, None, None, None)
    inp(o.cell(row=r, column=1), vals[0]); inp(o.cell(row=r, column=2), vals[1])
    inp(o.cell(row=r, column=3), vals[2], "#,##0"); inp(o.cell(row=r, column=5), vals[3], "0")
    dv.add(o.cell(row=r, column=2))
    o.cell(row=r, column=4, value=f'=IF(B{r}="","",IFERROR(INDEX({PR}!$B$5:$B$19,MATCH(B{r},{PR}!$A$5:$A$19,0)),""))')
    o.cell(row=r, column=6, value=f'=IF(OR(C{r}="",D{r}="",D{r}=0),"",C{r}/D{r})')
    o.cell(row=r, column=7, value=f'=IF(OR(F{r}="",E{r}=""),"",F{r}*E{r}*$F$5)')
    o.cell(row=r, column=8, value=f'=IF(G{r}="","",G{r}*$F$4)')
    for col, fmt in ((4, "#,##0"), (6, NUM2), (7, NUM1), (8, EUR)):
        c = o.cell(row=r, column=col); c.number_format = fmt; c.border = BOX; c.font = font()
    o.cell(row=r, column=4).font = LINK

T = LAST + 2  # Summenzeile (29)
label(o.cell(row=T, column=1), "Total", True)
o.cell(row=T, column=3, value=f"=SUM(C{FIRST}:C{LAST})").number_format = "#,##0"
o.cell(row=T, column=7, value=f"=SUM(G{FIRST}:G{LAST})").number_format = NUM1
o.cell(row=T, column=8, value=f"=SUM(H{FIRST}:H{LAST})").number_format = EUR
for col in (1, 3, 7, 8):
    o.cell(row=T, column=col).font = font(True)

section(o, f"A{T+2}", "Extras and monthly price")
rr = T + 3  # 32
label(o.cell(row=rr, column=1), "Travel cost per visit"); inp(o.cell(row=rr, column=3), 10, EUR)
label(o.cell(row=rr + 1, column=1), "Visits per week"); inp(o.cell(row=rr + 1, column=3), 5, "0")
label(o.cell(row=rr + 2, column=1), "Travel per month")
o.cell(row=rr + 2, column=3, value=f"=C{rr}*C{rr+1}*F5").number_format = EUR
label(o.cell(row=rr + 3, column=1), "Surcharge (e.g. nights, weekends)")
inp(o.cell(row=rr + 3, column=3), 0, PCT)

P = rr + 5  # 37
out = [("Monthly price", f"=H{T}*(1+C{rr+3})+C{rr+2}", EUR),
       ("Sales tax", f"=C{P}*'Hourly Rate'!B36", EUR),
       ("Monthly price incl. tax", f"=C{P}+C{P+1}", EUR),
       ("Price per sq ft per month", f"=IF(C{T}>0,C{P}/C{T},0)", '"$"#,##0.000'),
       ("Annual contract value", f"=C{P}*12", EUR0)]
for i, (name, f, fmt) in enumerate(out):
    r = P + i
    a = o.cell(row=r, column=1, value=name)
    b = o.cell(row=r, column=3, value=f)
    o.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    b.number_format = fmt
    for c in (a, o.cell(row=r, column=2), b):
        c.fill = RES_FILL; c.border = BOX
    a.font = font(i == 0); b.font = font(i == 0)
o.cell(row=P, column=1).font = font(True, 12, PETROL)
o.cell(row=P, column=3).font = font(True, 12, PETROL)
o.cell(row=P + 3, column=4, value="Compare with local market prices per sq ft").font = font(size=9, color=GREY)
o.freeze_panes = "A8"

# ---------------- Angebot ----------------
a = wb.create_sheet("Proposal")
base(a, {"A": 26, "B": 26, "C": 12, "D": 16, "E": 16})
inp(a["A1"], "Your Cleaning Company LLC"); a["A1"].font = Font(name=F, bold=True, size=14, color="0000FF")
inp(a["A2"], "100 Your Street · Your City, ST 00000 · hello@yourcompany.com")
a["D1"] = "PROPOSAL"; a["D1"].font = font(True, 18, PETROL)
label(a["D3"], "Proposal no."); inp(a["E3"], "2026-001")
label(a["D4"], "Date"); inp(a["E4"], "=TODAY()", "MM/DD/YYYY")
label(a["A4"], "Prepared for:", True)
a["A5"] = "='Job Pricing'!B4"; a["A5"].font = LINK
a["A6"] = "='Job Pricing'!B5"; a["A6"].font = LINK
a["A8"] = "Recurring Commercial Cleaning"; a["A8"].font = font(True, 13, PETROL)
a["A9"] = ("Thank you for the opportunity to quote your cleaning. We are happy to offer "
           "recurring cleaning of your facility as follows:")
a["A9"].font = font(); a["A9"].alignment = Alignment(wrap_text=True, vertical="top")
a.merge_cells("A9:E10"); a.row_dimensions[9].height = 18

header_row(a, 12, ["Area", "Area type", "Size (sq ft)", "Cleanings\nper week", "Hours\nper month"])
for i in range(FIRST, LAST + 1):
    r = 13 + (i - FIRST)
    a.cell(row=r, column=1, value=f'=IF({JP}!A{i}="","",{JP}!A{i})')
    a.cell(row=r, column=2, value=f'=IF({JP}!B{i}="","",{JP}!B{i})')
    a.cell(row=r, column=3, value=f'=IF({JP}!C{i}="","",{JP}!C{i})').number_format = "#,##0"
    a.cell(row=r, column=4, value=f'=IF({JP}!E{i}="","",{JP}!E{i})').number_format = "0"
    a.cell(row=r, column=5, value=f'=IF({JP}!G{i}="","",{JP}!G{i})').number_format = NUM1
    for col in range(1, 6):
        c = a.cell(row=r, column=col); c.font = font(); c.border = Border(bottom=thin)
end = 13 + (LAST - FIRST)
Q = end + 2
rows = [("Total area", f"='Job Pricing'!C{T}", '#,##0 "sq ft"'),
        ("Monthly flat rate", f"='Job Pricing'!C{P}", EUR),
        ("Sales tax", f"='Job Pricing'!C{P+1}", EUR),
        ("Monthly total", f"='Job Pricing'!C{P+2}", EUR)]
for i, (name, f, fmt) in enumerate(rows):
    r = Q + i
    a.cell(row=r, column=2, value=name).font = font(i in (1, 3))
    a.cell(row=r, column=2).alignment = Alignment(horizontal="right")
    a.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
    c = a.cell(row=r, column=5, value=f); c.number_format = fmt; c.font = font(i in (1, 3), color="008000")
    if i == 3:
        for col in (2, 3, 4, 5):
            a.cell(row=r, column=col).fill = RES_FILL
a.cell(row=Q + 3, column=2).font = font(True, 11, PETROL)

B = Q + 6
section(a, f"A{B}", "Terms")
conds = ["Scope of work as listed in the attached cleaning checklist.",
         "Cleaning supplies and equipment are included in the price.",
         "Invoiced monthly, payment due within 15 days.",
         "12-month agreement, then month to month with 30 days written notice.",
         "This proposal is valid for 30 days."]
for i, t in enumerate(conds):
    inp(a.cell(row=B + 1 + i, column=1), "• " + t)
    a.merge_cells(start_row=B + 1 + i, start_column=1, end_row=B + 1 + i, end_column=5)
inp(a.cell(row=B + 7, column=1), "Sincerely, Your Name")
a.merge_cells(start_row=B + 7, start_column=1, end_row=B + 7, end_column=3)

a.print_area = f"A1:E{B+8}"
a.page_setup.orientation = "portrait"
a.page_setup.paperSize = a.PAPERSIZE_LETTER
a.page_setup.fitToWidth = 1
a.page_setup.fitToHeight = 1
a.sheet_properties.pageSetUpPr.fitToPage = True

ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.page_setup.fitToHeight = 1
for sh in (s, l, o):
    sh.page_setup.paperSize = sh.PAPERSIZE_LETTER
    sh.sheet_properties.pageSetUpPr.fitToPage = True
    sh.page_setup.fitToHeight = 0

s.sheet_properties.tabColor = PETROL
o.sheet_properties.tabColor = PETROL
a.sheet_properties.tabColor = "9FE3D1"

OUT.parent.mkdir(parents=True, exist_ok=True)
wb.save(OUT)
print("saved", OUT.relative_to(ROOT))
