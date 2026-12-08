#!/usr/bin/env python3
"""Táblázat-termékek generátora (Nóra, 2026-12-08: Etsy-táblázatok).

python3 scripts/build_sheets.py  -> termekek/<slug>/files/<Name>-Example.xlsx + <Name>-Blank.xlsx

Termékek: small-business-bookkeeping-spreadsheet, cleaning-business-bookkeeping-spreadsheet,
wedding-planner-spreadsheet. Csak Excel 2016 + Google Sheets kompatibilis képletek
(SUMIFS, COUNTIFS, IFERROR, DATE, TODAY), dinamikus tömb nélkül.
"""
import random
import datetime as dt
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.formatting.rule import CellIsRule, FormulaRule

ROOT = Path(__file__).resolve().parent.parent
import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent))
BRAND = "2F5D62"      # mély petrol
ACCENT = "D9A441"     # meleg arany
LIGHT = "EAF2F1"      # világos petrol
INPUT = "FFF9EC"      # beírható cella
CALC = "F3F4F4"       # képlet cella
TAB, SERIES2, XLFONT = "8FB3AE", "BFD3D0", "Calibri"


def set_theme(slug):
    """Termékenként más dizájn (sheet_themes.py)."""
    from sheet_themes import THEMES
    t = THEMES[slug]
    g = globals()
    g.update(BRAND=t["brand"], ACCENT=t["accent"], LIGHT=t["light"], INPUT=t["input"], CALC=t["calc"],
             TAB=t["tab"], SERIES2=t["series2"], XLFONT=t["xl_font"])
DATEF = "mmm d, yyyy"  # egyértelmű US és nemzetközi olvasónak is
MONEY = '#,##0.00'
N = 500               # naplósorok
FIRST = 5             # első adatsor
LAST = FIRST + N - 1
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]

thin = Side(style="thin", color="D5DBDB")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)


def title(ws, text, sub=None, width=8):
    ws.sheet_view.showGridLines = False
    ws["A1"] = text
    ws["A1"].font = Font(name=XLFONT, size=20 if XLFONT == "Georgia" else 18, bold=True, color=BRAND)
    if sub:
        ws["A2"] = sub
        ws["A2"].font = Font(size=10, italic=True, color="5F6B6D")
    ws.row_dimensions[1].height = 28


def header(ws, row, labels, widths=None):
    for i, lab in enumerate(labels, 1):
        c = ws.cell(row=row, column=i, value=lab)
        c.font = Font(name=XLFONT, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=BRAND)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER
    ws.row_dimensions[row].height = 30
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[chr(64 + i) if i <= 26 else "A" + chr(64 + i - 26)].width = w


def col(i):
    s = ""
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


def style_range(ws, r1, r2, c1, c2, kind, fmt=None):
    fill = PatternFill("solid", fgColor=INPUT if kind == "in" else CALC)
    for r in range(r1, r2 + 1):
        for c in range(c1, c2 + 1):
            cell = ws.cell(row=r, column=c)
            cell.fill = fill
            cell.border = BORDER
            cell.protection = Protection(locked=(kind != "in"))
            if fmt:
                cell.number_format = fmt


def protect(ws):
    p = ws.protection
    p.sheet = True
    # engedélyezett: rendezés, szűrés, formázás, sorbeszúrás
    p.sort = False
    p.autoFilter = False
    p.formatCells = False
    p.formatColumns = False
    p.formatRows = False
    p.insertRows = False


def dv_list(ws, formula, rng):
    dv = DataValidation(type="list", formula1=formula, allow_blank=True, showDropDown=False)
    dv.error = "Please pick a value from the list (you can edit the list on the Settings tab)."
    dv.errorTitle = "Choose from the list"
    ws.add_data_validation(dv)
    dv.add(rng)


def kpi(ws, cell, label, formula, fmt=MONEY):
    r, c = ws[cell].row, ws[cell].column
    lab = ws.cell(row=r, column=c, value=label)
    lab.font = Font(size=9, bold=True, color="5F6B6D")
    lab.fill = PatternFill("solid", fgColor=LIGHT)
    val = ws.cell(row=r + 1, column=c, value=formula)
    val.font = Font(size=16, bold=True, color=BRAND)
    val.fill = PatternFill("solid", fgColor=LIGHT)
    val.number_format = fmt
    val.alignment = Alignment(horizontal="left")
    for x in (lab, val):
        x.border = BORDER


def start_here(wb, name, lines):
    ws = wb.active
    ws.title = "Start Here"
    title(ws, name, "Designed by AureliaVenn · Google Sheets + Excel")
    ws.column_dimensions["A"].width = 4
    ws.column_dimensions["B"].width = 110
    r = 4
    for ln in lines:
        c = ws.cell(row=r, column=2, value=ln)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if ln and (ln.isupper() or ln.endswith(":")):
            c.font = Font(bold=True, color=BRAND, size=12)
        r += 1
    r += 1
    ws.cell(row=r, column=2, value="Cell colors: cream = type here · grey = calculated for you (protected, no password: Review > Unprotect if you want to customize).").font = Font(italic=True, color="5F6B6D")
    ws.cell(row=r + 1, column=2, value="This template is an organizing tool. It is not financial, tax or legal advice.").font = Font(italic=True, color="5F6B6D")
    return ws


# ---------------------------------------------------------------- KÖNYVELÉS
INCOME_CATS = ["Sales", "Services", "Products", "Commissions", "Affiliate income", "Refunds received", "Other income", "", "", ""]
EXPENSE_CATS = ["Advertising and marketing", "Bank and payment fees", "Contract labor", "Equipment",
                "Insurance", "Meals (business)", "Office supplies", "Phone and internet", "Professional fees",
                "Rent or workspace", "Software and subscriptions", "Supplies and materials", "Travel",
                "Utilities", "Vehicle and fuel", "Education and training", "Shipping and postage", "Other expenses", "", ""]
CLEAN_EXPENSE_CATS = ["Cleaning supplies", "Equipment", "Vehicle and fuel", "Insurance", "Advertising and marketing",
                      "Subcontractors", "Employee wages", "Uniforms", "Phone and internet", "Software and apps",
                      "Bank and payment fees", "Licenses and permits", "Professional fees", "Training",
                      "Laundry", "Office supplies", "Other expenses", "", "", ""]
CLEAN_INCOME_CATS = ["Tips", "Product sales", "Referral bonus", "Refunds received", "Other income", "", "", "", "", ""]
PAYMENTS = ["Bank transfer", "Card", "Cash", "PayPal", "Stripe", "Check", "Other", ""]
SERVICES = ["Regular clean", "Deep clean", "Move-in / move-out", "Office clean", "Post-construction",
            "Carpet cleaning", "Window cleaning", "Add-on", "", ""]
FREQ = ["Weekly", "Bi-weekly", "Monthly", "One-time"]


def settings_sheet(wb, year, cleaning):
    ws = wb.create_sheet("Settings")
    title(ws, "Settings", "Change these first. Categories feed every drop-down list and report.")
    rows = [("Business name", "Your Business Name" if year else ""), ("Year", year or 2027),
            ("Currency symbol", "$"), ("Mileage rate (per mile or km)", 0.70)]
    for i, (k, v) in enumerate(rows):
        ws.cell(row=4 + i, column=1, value=k).font = Font(bold=True)
        ws.cell(row=4 + i, column=2, value=v)
    style_range(ws, 4, 7, 2, 2, "in")
    ws["B7"].number_format = '0.000'
    ws.cell(row=8, column=1, value="Mileage rate: use your own country's official rate. Check it every year.").font = Font(italic=True, size=9, color="5F6B6D")
    heads = ["Income categories", "", "Expense categories", "", "Payment methods"]
    if cleaning:
        heads += ["", "Services"]
    for i, h in enumerate(heads, 1):
        if h:
            c = ws.cell(row=11, column=i, value=h)
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor=BRAND)
    inc = CLEAN_INCOME_CATS if cleaning else INCOME_CATS
    exp = CLEAN_EXPENSE_CATS if cleaning else EXPENSE_CATS
    for i in range(10):
        ws.cell(row=12 + i, column=1, value=inc[i] or None)
    for i in range(20):
        ws.cell(row=12 + i, column=3, value=exp[i] or None)
    for i in range(8):
        ws.cell(row=12 + i, column=5, value=PAYMENTS[i] or None)
    style_range(ws, 12, 21, 1, 1, "in")
    style_range(ws, 12, 31, 3, 3, "in")
    style_range(ws, 12, 19, 5, 5, "in")
    if cleaning:
        for i in range(10):
            ws.cell(row=12 + i, column=7, value=SERVICES[i] or None)
        style_range(ws, 12, 21, 7, 7, "in")
    for c, w in zip("ABCDEFG", (34, 22, 30, 3, 20, 3, 22)):
        ws.column_dimensions[c].width = w
    protect(ws)
    return ws


YR = "Settings!$B$5"


def date_crit(rng, m):
    return f'{rng},">="&DATE({YR},{m},1),{rng},"<"&DATE({YR},{m + 1},1)'


def year_crit(rng):
    return f'{rng},">="&DATE({YR},1,1),{rng},"<"&DATE({YR}+1,1,1)'


def log_sheet(wb, name, sub, labels, widths, money_col, date_cols, dv):
    ws = wb.create_sheet(name)
    title(ws, name, sub)
    header(ws, 4, labels, widths)
    ncol = len(labels)
    style_range(ws, FIRST, LAST, 1, ncol, "in")
    for dc in date_cols:
        for r in range(FIRST, LAST + 1):
            ws.cell(row=r, column=dc).number_format = DATEF
    for mc in money_col:
        for r in range(FIRST, LAST + 1):
            ws.cell(row=r, column=mc).number_format = MONEY
    for formula, rng in dv:
        dv_list(ws, formula, rng)
    ws.freeze_panes = "A5"
    ws.auto_filter.ref = f"A4:{col(ncol)}{LAST}"
    return ws


def calc_col(ws, c, formula_fn, fmt=None):
    for r in range(FIRST, LAST + 1):
        cell = ws.cell(row=r, column=c, value=formula_fn(r))
        cell.fill = PatternFill("solid", fgColor=CALC)
        cell.protection = Protection(locked=True)
        cell.border = BORDER
        if fmt:
            cell.number_format = fmt


def bookkeeping(cleaning, example):
    name = "Cleaning Business Bookkeeping Spreadsheet" if cleaning else "Small Business Bookkeeping Spreadsheet"
    wb = Workbook()
    intro = [
        "WELCOME:",
        "Thank you for your purchase. This workbook keeps your business numbers in one place. Every total, report and chart fills itself in from what you type in the log tabs.",
        "",
        "STEP 1. SETTINGS:",
        "Open the Settings tab. Type your business name, the year, your currency symbol and your mileage rate. Edit the category lists so they match your business. Blank lines are fine.",
        "",
        "STEP 2. LOG AS YOU GO:",
    ]
    if cleaning:
        intro += [
            "Client List: add each client once (address, frequency, price per visit, access notes).",
            "Job Log: one line per job. Pick the client and service from the drop-down. Job income flows into every report automatically.",
            "Income Log: only for other income (tips, product sales, referral bonuses). Do not enter jobs twice.",
            "Expense Log: every business expense with its category. Supplies Tracker: what is on your shelf and when to reorder.",
            "Mileage Log: trips between jobs. Invoice Tracker: invoices you sent and whether they are paid.",
        ]
    else:
        intro += [
            "Income Log: every payment you receive, with its category and payment method.",
            "Expense Log: every business expense with its category. Tick the receipt column when you have the receipt filed.",
            "Mileage Log: business trips. The deduction column uses the rate on the Settings tab.",
            "Invoice Tracker: invoices you sent. Status changes to Paid, Due or Overdue by itself.",
        ]
    intro += [
        "",
        "STEP 3. READ YOUR NUMBERS:",
        "Monthly Summary and Profit and Loss total everything by month and by category. The Dashboard shows your year at a glance. Year-End Summary is a one-page overview you can hand to your accountant.",
        "",
        "TIPS:",
        "Dates: type them the usual way for your country (Google Sheets: File > Settings > Locale). They are shown as e.g. Jan 5, 2027 so they read the same everywhere.",
        "Only entries from the year on the Settings tab are counted. For a new year, make a fresh copy of the blank file.",
        "Google Sheets: use File > Make a copy from the link in your PDF. Excel: open the .xlsx from the ZIP file.",
        "The Example file shows sample numbers so you can see how it works. Start your own records in the Blank file.",
    ]
    start_here(wb, name, intro)
    st = settings_sheet(wb, 2026 if example else None, cleaning)
    INC_DV = ("=Settings!$A$12:$A$21", f"D{FIRST}:D{LAST}")
    EXP_DV = ("=Settings!$C$12:$C$31", f"D{FIRST}:D{LAST}")
    PAY_DV_I = ("=Settings!$E$12:$E$19", f"E{FIRST}:E{LAST}")

    if cleaning:
        cl = wb.create_sheet("Client List")
        title(cl, "Client List", "One line per client. Frequency and price per visit feed the Recurring Clients forecast.")
        header(cl, 4, ["Client name", "Address", "Phone", "Email", "Frequency", "Price per visit", "Preferred day",
                       "Access notes (keys, alarm, pets)", "Start date", "Active?"],
               [24, 30, 15, 24, 13, 13, 13, 34, 14, 10])
        style_range(cl, FIRST, FIRST + 199, 1, 10, "in")
        for r in range(FIRST, FIRST + 200):
            cl.cell(row=r, column=6).number_format = MONEY
            cl.cell(row=r, column=9).number_format = DATEF
        dv_list(cl, '"Weekly,Bi-weekly,Monthly,One-time"', f"E{FIRST}:E{FIRST + 199}")
        dv_list(cl, '"Yes,No"', f"J{FIRST}:J{FIRST + 199}")
        dv_list(cl, '"Monday,Tuesday,Wednesday,Thursday,Friday,Saturday,Sunday,Flexible"', f"G{FIRST}:G{FIRST + 199}")
        cl.freeze_panes = "B5"
        protect(cl)

        jl = log_sheet(wb, "Job Log", "One line per job. Income from jobs goes into every report automatically.",
                       ["Date", "Client", "Service", "Hours", "Amount", "Paid?", "Payment method", "Notes"],
                       [14, 24, 20, 8, 12, 8, 16, 30], [5], [1],
                       [("='Client List'!$A$5:$A$204", f"B{FIRST}:B{LAST}"), ("=Settings!$G$12:$G$21", f"C{FIRST}:C{LAST}"),
                        ('"Yes,No"', f"F{FIRST}:F{LAST}"), ("=Settings!$E$12:$E$19", f"G{FIRST}:G{LAST}")])
        protect(jl)

    inc = log_sheet(wb, "Income Log", "Other income (tips, product sales)." if cleaning else "Every payment you receive.",
                    ["Date", "Client or source", "Description", "Category", "Payment method", "Amount"],
                    [14, 24, 32, 20, 16, 13], [6], [1], [INC_DV, PAY_DV_I])
    protect(inc)
    exp = log_sheet(wb, "Expense Log", "Every business expense.",
                    ["Date", "Vendor", "Description", "Category", "Payment method", "Amount", "Receipt filed?"],
                    [14, 22, 32, 26, 16, 13, 10], [6], [1], [EXP_DV, PAY_DV_I, ('"Yes,No"', f"G{FIRST}:G{LAST}")])
    protect(exp)
    mil = log_sheet(wb, "Mileage Log", "Business trips. Deduction = distance x the rate on the Settings tab.",
                    ["Date", "From", "To", "Purpose", "Distance", "Deduction"], [14, 22, 22, 30, 10, 13], [6], [1], [])
    calc_col(mil, 6, lambda r: f'=IF(E{r}="","",E{r}*Settings!$B$7)', MONEY)
    protect(mil)

    if cleaning:
        sup = wb.create_sheet("Supplies Tracker")
        title(sup, "Supplies Tracker", "What is on your shelf, what it is worth and when to reorder.")
        header(sup, 4, ["Product", "Unit", "In stock", "Reorder at", "Cost per unit", "Stock value", "Status", "Supplier"],
               [28, 10, 10, 11, 13, 13, 12, 22])
        style_range(sup, FIRST, FIRST + 99, 1, 5, "in")
        style_range(sup, FIRST, FIRST + 99, 8, 8, "in")
        style_range(sup, FIRST, FIRST + 99, 6, 7, "calc")
        for r in range(FIRST, FIRST + 100):
            sup.cell(row=r, column=5).number_format = MONEY
            sup.cell(row=r, column=6, value=f'=IF(A{r}="","",C{r}*E{r})').number_format = MONEY
            sup.cell(row=r, column=7, value=f'=IF(OR(A{r}="",D{r}=""),"",IF(C{r}<=D{r},"Reorder","OK"))')
        sup.conditional_formatting.add(f"G{FIRST}:G{FIRST + 99}", CellIsRule(operator="equal", formula=['"Reorder"'], font=Font(bold=True, color="B03A2E"), fill=PatternFill("solid", fgColor="FADBD8")))
        sup["J4"] = "Total stock value"
        sup["J4"].font = Font(bold=True)
        sup["J5"] = f"=SUM(F{FIRST}:F{FIRST + 99})"
        sup["J5"].number_format = MONEY
        sup["J7"] = "Items to reorder"
        sup["J7"].font = Font(bold=True)
        sup["J8"] = f'=COUNTIF(G{FIRST}:G{FIRST + 99},"Reorder")'
        sup.column_dimensions["J"].width = 18
        sup.freeze_panes = "A5"
        protect(sup)

    iv = log_sheet(wb, "Invoice Tracker", "Status updates by itself: Paid, Due or Overdue.",
                   ["Invoice #", "Client", "Issue date", "Due date", "Amount", "Paid date", "Status", "Days overdue"],
                   [12, 24, 14, 14, 13, 14, 11, 12], [5], [3, 4, 6], [])
    calc_col(iv, 7, lambda r: f'=IF(E{r}="","",IF(F{r}<>"","Paid",IF(D{r}="","Due",IF(D{r}<TODAY(),"Overdue","Due"))))')
    calc_col(iv, 8, lambda r: f'=IF(G{r}="Overdue",TODAY()-D{r},"")', "0")
    iv.conditional_formatting.add(f"G{FIRST}:G{LAST}", CellIsRule(operator="equal", formula=['"Overdue"'], font=Font(bold=True, color="B03A2E"), fill=PatternFill("solid", fgColor="FADBD8")))
    iv.conditional_formatting.add(f"G{FIRST}:G{LAST}", CellIsRule(operator="equal", formula=['"Paid"'], font=Font(color="1E8449"), fill=PatternFill("solid", fgColor="D5F5E3")))
    protect(iv)

    if cleaning:
        rc = wb.create_sheet("Recurring Clients")
        title(rc, "Recurring Clients", "Filled in from the Client List. Visits per month: weekly 4.33 · bi-weekly 2.17 · monthly 1.")
        header(rc, 4, ["Client", "Frequency", "Price per visit", "Visits per month", "Monthly income", "Yearly income", "Active?"],
               [26, 13, 14, 14, 15, 15, 10])
        for i in range(200):
            r, s = FIRST + i, FIRST + i
            rc.cell(row=r, column=1, value=f"=IF('Client List'!A{s}=\"\",\"\",'Client List'!A{s})")
            rc.cell(row=r, column=2, value=f"=IF('Client List'!A{s}=\"\",\"\",'Client List'!E{s})")
            rc.cell(row=r, column=3, value=f"=IF('Client List'!A{s}=\"\",\"\",'Client List'!F{s})")
            rc.cell(row=r, column=4, value=f'=IF(B{r}="","",IF(B{r}="Weekly",52/12,IF(B{r}="Bi-weekly",26/12,IF(B{r}="Monthly",1,0))))')
            rc.cell(row=r, column=7, value=f"=IF('Client List'!A{s}=\"\",\"\",IF('Client List'!J{s}=\"No\",\"No\",\"Yes\"))")
            rc.cell(row=r, column=5, value=f'=IF(OR(A{r}="",G{r}="No",C{r}=""),"",C{r}*D{r})')
            rc.cell(row=r, column=6, value=f'=IF(E{r}="","",E{r}*12)')
        style_range(rc, FIRST, FIRST + 199, 1, 7, "calc")
        for r in range(FIRST, FIRST + 200):
            rc.cell(row=r, column=3).number_format = MONEY
            rc.cell(row=r, column=4).number_format = "0.00"
            rc.cell(row=r, column=5).number_format = MONEY
            rc.cell(row=r, column=6).number_format = MONEY
        rc["I4"] = "Monthly recurring income"
        rc["I5"] = f"=SUM(E{FIRST}:E{FIRST + 199})"
        rc["I7"] = "Yearly recurring income"
        rc["I8"] = f"=SUM(F{FIRST}:F{FIRST + 199})"
        rc["I10"] = "Active recurring clients"
        rc["I11"] = f'=COUNTIFS(G{FIRST}:G{FIRST + 199},"Yes",B{FIRST}:B{FIRST + 199},"<>One-time",B{FIRST}:B{FIRST + 199},"<>")'
        for a in ("I4", "I7", "I10"):
            rc[a].font = Font(bold=True)
        for a in ("I5", "I8"):
            rc[a].number_format = MONEY
            rc[a].font = Font(size=14, bold=True, color=BRAND)
        rc["I11"].font = Font(size=14, bold=True, color=BRAND)
        rc.column_dimensions["I"].width = 26
        rc.freeze_panes = "A5"
        protect(rc)

        pc = wb.create_sheet("Pricing Calculator")
        title(pc, "Pricing Calculator", "A starting point for quotes. Check your local market and your real costs.")
        pc.column_dimensions["A"].width = 44
        pc.column_dimensions["B"].width = 16
        pc.column_dimensions["C"].width = 4
        pc.column_dimensions["D"].width = 60
        pc.column_dimensions["E"].width = 16
        inputs = [("Hourly rate you charge", 45), ("Estimated hours for this job", 3), ("Number of cleaners", 1),
                  ("Home or office size (sq ft or m²)", 1800), ("Your rate per sq ft or m²", 0.12),
                  ("Supplies for this job", 8), ("Travel cost for this job", 6),
                  ("Your labor cost per cleaner per hour (wage + taxes)", 22), ("Target profit margin", 0.30)]
        pc["A4"] = "YOUR NUMBERS"
        pc["A4"].font = Font(bold=True, color=BRAND, size=12)
        for i, (k, v) in enumerate(inputs):
            pc.cell(row=5 + i, column=1, value=k)
            pc.cell(row=5 + i, column=2, value=v)
        style_range(pc, 5, 13, 2, 2, "in")
        for r in (5, 9, 10, 11, 12):
            pc.cell(row=r, column=2).number_format = MONEY
        pc["B13"].number_format = "0%"
        pc["D4"] = "THREE WAYS TO PRICE THIS JOB"
        pc["D4"].font = Font(bold=True, color=BRAND, size=12)
        outs = [("1. Hourly price (rate x hours x cleaners + supplies + travel)", "=B5*B6*B7+B10+B11"),
                ("2. Size-based price (size x rate + supplies + travel)", "=B8*B9+B10+B11"),
                ("Your cost for this job (labor + supplies + travel)", "=B12*B6*B7+B10+B11"),
                ("3. Price for your target margin (cost ÷ (1 − margin))", "=IFERROR(E7/(1-B13),0)"),
                ("Suggested quote (highest of the three)", "=MAX(E5,E6,E8)"),
                ("Profit on the suggested quote", "=E9-E7"),
                ("Profit margin on the suggested quote", "=IFERROR(E10/E9,0)")]
        for i, (k, f) in enumerate(outs):
            pc.cell(row=5 + i, column=4, value=k)
            pc.cell(row=5 + i, column=5, value=f).number_format = MONEY
        pc["E11"].number_format = "0%"
        style_range(pc, 5, 11, 5, 5, "calc")
        for a in ("D9", "E9"):
            pc[a].font = Font(bold=True, size=13, color=BRAND)
        protect(pc)

    # ---- Monthly Summary
    ms = wb.create_sheet("Monthly Summary")
    title(ms, "Monthly Summary", "Everything totals itself from the log tabs for the year on the Settings tab.")
    header(ms, 4, ["Month", "Income", "Expenses", "Mileage deduction", "Net profit", "Profit margin"], [16, 15, 15, 17, 15, 13])
    for m in range(1, 13):
        r = 4 + m
        ms.cell(row=r, column=1, value=MONTHS[m - 1])
        inc_f = f"SUMIFS('Income Log'!$F$5:$F${LAST},{date_crit(chr(39) + 'Income Log' + chr(39) + '!$A$5:$A$' + str(LAST), m)})"
        if cleaning:
            inc_f += f"+SUMIFS('Job Log'!$E$5:$E${LAST},{date_crit(chr(39) + 'Job Log' + chr(39) + '!$A$5:$A$' + str(LAST), m)})"
        ms.cell(row=r, column=2, value="=" + inc_f)
        ms.cell(row=r, column=3, value=f"=SUMIFS('Expense Log'!$F$5:$F${LAST},{date_crit(chr(39) + 'Expense Log' + chr(39) + '!$A$5:$A$' + str(LAST), m)})")
        ms.cell(row=r, column=4, value=f"=SUMIFS('Mileage Log'!$E$5:$E${LAST},{date_crit(chr(39) + 'Mileage Log' + chr(39) + '!$A$5:$A$' + str(LAST), m)})*Settings!$B$7")
        ms.cell(row=r, column=5, value=f"=B{r}-C{r}")
        ms.cell(row=r, column=6, value=f'=IFERROR(E{r}/B{r},0)')
    ms.cell(row=17, column=1, value="Total").font = Font(bold=True)
    for c in "BCDE":
        ms[f"{c}17"] = f"=SUM({c}5:{c}16)"
        ms[f"{c}17"].font = Font(bold=True)
    ms["F17"] = "=IFERROR(E17/B17,0)"
    style_range(ms, 5, 17, 1, 6, "calc", MONEY)
    for r in range(5, 18):
        ms.cell(row=r, column=6).number_format = "0%"
        ms.cell(row=r, column=1).number_format = "General"
    ms["A19"] = "Net profit here is income minus expenses. The mileage deduction is shown separately because the rules differ by country."
    ms["A19"].font = Font(italic=True, size=9, color="5F6B6D")
    protect(ms)

    # ---- Profit and Loss
    pl = wb.create_sheet("Profit and Loss")
    title(pl, "Profit and Loss", "By category and month. Category names come from the Settings tab.")
    header(pl, 4, ["Category"] + [m[:3] for m in MONTHS] + ["Total"], [28] + [11] * 12 + [13])
    r = 5
    pl.cell(row=r, column=1, value="INCOME").font = Font(bold=True, color=BRAND)
    r += 1
    inc_rows = []
    if cleaning:
        pl.cell(row=r, column=1, value="Cleaning jobs (Job Log)")
        for m in range(1, 13):
            pl.cell(row=r, column=1 + m, value=f"=SUMIFS('Job Log'!$E$5:$E${LAST},{date_crit(chr(39) + 'Job Log' + chr(39) + '!$A$5:$A$' + str(LAST), m)})")
        pl.cell(row=r, column=14, value=f"=SUM(B{r}:M{r})")
        inc_rows.append(r)
        r += 1
    for i in range(10):
        pl.cell(row=r, column=1, value=f'=IF(Settings!A{12 + i}="","",Settings!A{12 + i})')
        for m in range(1, 13):
            pl.cell(row=r, column=1 + m, value=f"=IF($A{r}=\"\",\"\",SUMIFS('Income Log'!$F$5:$F${LAST},'Income Log'!$D$5:$D${LAST},$A{r},{date_crit(chr(39) + 'Income Log' + chr(39) + '!$A$5:$A$' + str(LAST), m)}))")
        pl.cell(row=r, column=14, value=f'=IF($A{r}="","",SUM(B{r}:M{r}))')
        inc_rows.append(r)
        r += 1
    tot_inc = r
    pl.cell(row=r, column=1, value="Total income").font = Font(bold=True)
    for c in range(2, 15):
        L = col(c)
        pl.cell(row=r, column=c, value=f"=SUM({L}{inc_rows[0]}:{L}{inc_rows[-1]})").font = Font(bold=True)
    r += 2
    pl.cell(row=r, column=1, value="EXPENSES").font = Font(bold=True, color=BRAND)
    r += 1
    exp_first = r
    for i in range(20):
        pl.cell(row=r, column=1, value=f'=IF(Settings!C{12 + i}="","",Settings!C{12 + i})')
        for m in range(1, 13):
            pl.cell(row=r, column=1 + m, value=f"=IF($A{r}=\"\",\"\",SUMIFS('Expense Log'!$F$5:$F${LAST},'Expense Log'!$D$5:$D${LAST},$A{r},{date_crit(chr(39) + 'Expense Log' + chr(39) + '!$A$5:$A$' + str(LAST), m)}))")
        pl.cell(row=r, column=14, value=f'=IF($A{r}="","",SUM(B{r}:M{r}))')
        r += 1
    exp_last = r - 1
    tot_exp = r
    pl.cell(row=r, column=1, value="Total expenses").font = Font(bold=True)
    for c in range(2, 15):
        L = col(c)
        pl.cell(row=r, column=c, value=f"=SUM({L}{exp_first}:{L}{exp_last})").font = Font(bold=True)
    r += 2
    net = r
    pl.cell(row=r, column=1, value="NET PROFIT").font = Font(bold=True, color=BRAND)
    for c in range(2, 15):
        L = col(c)
        pl.cell(row=r, column=c, value=f"={L}{tot_inc}-{L}{tot_exp}").font = Font(bold=True, color=BRAND)
    style_range(pl, 5, net, 1, 14, "calc", MONEY)
    for rr in range(5, net + 1):
        pl.cell(row=rr, column=1).number_format = "General"
    pl.freeze_panes = "B5"
    protect(pl)

    # ---- Dashboard
    db = wb.create_sheet("Dashboard")
    title(db, "Dashboard", None)
    db["A2"] = '=IF(Settings!B4="","",Settings!B4)&"  ·  "&Settings!B5'
    db["A2"].font = Font(size=11, color="5F6B6D")
    for c in "ABCDEFGHIJKL":
        db.column_dimensions[c].width = 14
    kpi(db, "A4", "INCOME", "='Monthly Summary'!B17")
    kpi(db, "C4", "EXPENSES", "='Monthly Summary'!C17")
    kpi(db, "E4", "NET PROFIT", "='Monthly Summary'!E17")
    kpi(db, "G4", "PROFIT MARGIN", "='Monthly Summary'!F17", "0%")
    kpi(db, "I4", "UNPAID INVOICES", f"=SUMIFS('Invoice Tracker'!E5:E{LAST},'Invoice Tracker'!G5:G{LAST},\"Due\")+SUMIFS('Invoice Tracker'!E5:E{LAST},'Invoice Tracker'!G5:G{LAST},\"Overdue\")")
    kpi(db, "K4", "OVERDUE INVOICES", f"=COUNTIF('Invoice Tracker'!G5:G{LAST},\"Overdue\")", "0")
    if cleaning:
        kpi(db, "A7", "JOBS THIS YEAR", f"=COUNTIFS({year_crit(chr(39) + 'Job Log' + chr(39) + '!A5:A' + str(LAST))})", "0")
        kpi(db, "C7", "UNPAID JOBS", f"=SUMIFS('Job Log'!E5:E{LAST},'Job Log'!F5:F{LAST},\"No\")")
        kpi(db, "E7", "MONTHLY RECURRING", "='Recurring Clients'!I5")
        kpi(db, "G7", "SUPPLIES TO REORDER", "='Supplies Tracker'!J8", "0")
        top = 10
    else:
        kpi(db, "A7", "MILEAGE DEDUCTION", "='Monthly Summary'!D17")
        kpi(db, "C7", "BEST MONTH (PROFIT)", "=IF(MAX('Monthly Summary'!E5:E16)<=0,\"–\",INDEX('Monthly Summary'!A5:A16,MATCH(MAX('Monthly Summary'!E5:E16),'Monthly Summary'!E5:E16,0)))", "General")
        kpi(db, "E7", "RECEIPTS MISSING", f"=COUNTIFS('Expense Log'!F5:F{LAST},\"<>\",'Expense Log'!G5:G{LAST},\"<>Yes\")", "0")
        top = 10
    ch = BarChart()
    ch.type = "col"
    ch.title = "Income vs expenses by month"
    ch.y_axis.title = None
    data = Reference(ms, min_col=2, max_col=3, min_row=4, max_row=16)
    cats = Reference(ms, min_col=1, min_row=5, max_row=16)
    ch.add_data(data, titles_from_data=True)
    ch.set_categories(cats)
    ch.height, ch.width = 8, 16
    ch.series[0].graphicalProperties.solidFill = BRAND
    ch.series[1].graphicalProperties.solidFill = ACCENT
    db.add_chart(ch, f"A{top}")
    lc = LineChart()
    lc.title = "Net profit by month"
    lc.add_data(Reference(ms, min_col=5, min_row=4, max_row=16), titles_from_data=True)
    lc.set_categories(cats)
    lc.height, lc.width = 8, 14
    lc.series[0].graphicalProperties.line.solidFill = BRAND
    lc.series[0].graphicalProperties.line.width = 28000
    lc.legend = None
    lc.series[0].smooth = False
    db.add_chart(lc, f"G{top}")
    bc = BarChart()
    bc.type = "bar"
    bc.title = "Expenses by category"
    bc.add_data(Reference(pl, min_col=14, min_row=exp_first, max_row=exp_last), titles_from_data=False)
    bc.set_categories(Reference(pl, min_col=1, min_row=exp_first, max_row=exp_last))
    bc.legend = None
    bc.height, bc.width = 14, 30
    bc.gapWidth = 40
    bc.series[0].graphicalProperties.solidFill = ACCENT
    db.add_chart(bc, f"A{top + 17}")
    protect(db)

    # ---- Year-End Summary
    ye = wb.create_sheet("Year-End Summary")
    title(ye, "Year-End Summary", "A one-page overview for your records or your accountant.")
    ye.column_dimensions["A"].width = 34
    ye.column_dimensions["B"].width = 16
    ye.column_dimensions["C"].width = 4
    ye.column_dimensions["D"].width = 34
    ye.column_dimensions["E"].width = 16
    ye["A4"] = '="Business: "&Settings!B4'
    ye["A5"] = '="Year: "&Settings!B5'
    ye["A7"] = "INCOME BY CATEGORY"
    ye["D7"] = "EXPENSES BY CATEGORY"
    for a in ("A7", "D7"):
        ye[a].font = Font(bold=True, color=BRAND)
    for i, src in enumerate(inc_rows):
        ye.cell(row=8 + i, column=1, value=f"='Profit and Loss'!A{src}")
        ye.cell(row=8 + i, column=2, value=f"='Profit and Loss'!N{src}").number_format = MONEY
    ir = 8 + len(inc_rows)
    ye.cell(row=ir, column=1, value="Total income").font = Font(bold=True)
    ye.cell(row=ir, column=2, value=f"='Profit and Loss'!N{tot_inc}").number_format = MONEY
    for i in range(20):
        ye.cell(row=8 + i, column=4, value=f"='Profit and Loss'!A{exp_first + i}")
        ye.cell(row=8 + i, column=5, value=f"='Profit and Loss'!N{exp_first + i}").number_format = MONEY
    ye.cell(row=28, column=4, value="Total expenses").font = Font(bold=True)
    ye.cell(row=28, column=5, value=f"='Profit and Loss'!N{tot_exp}").number_format = MONEY
    ye["A30"] = "NET PROFIT"
    ye["B30"] = f"='Profit and Loss'!N{net}"
    ye["A31"] = "Business distance logged"
    ye["B31"] = f"=SUMIFS('Mileage Log'!E5:E{LAST},{year_crit(chr(39) + 'Mileage Log' + chr(39) + '!A5:A' + str(LAST))})"
    ye["A32"] = "Mileage deduction (your rate)"
    ye["B32"] = "='Monthly Summary'!D17"
    ye["A33"] = "Unpaid invoices at year end"
    ye["B33"] = "=Dashboard!I5"
    for a in ("B30", "B32", "B33"):
        ye[a].number_format = MONEY
    ye["B31"].number_format = "#,##0.0"
    ye["A30"].font = ye["B30"].font = Font(bold=True, color=BRAND, size=13)
    style_range(ye, 8, 28, 2, 2, "calc")
    style_range(ye, 8, 28, 5, 5, "calc")
    for rr in range(8, 29):
        ye.cell(row=rr, column=2).number_format = MONEY
        ye.cell(row=rr, column=5).number_format = MONEY
    ye["A35"] = "Prepared with this spreadsheet. Please check every figure against your bank statements. Not financial, tax or legal advice."
    ye["A35"].font = Font(italic=True, size=9, color="5F6B6D")
    protect(ye)

    # füllek sorrendje
    order = ["Start Here", "Settings", "Dashboard"]
    if cleaning:
        order += ["Client List", "Job Log", "Recurring Clients", "Pricing Calculator"]
    order += ["Income Log", "Expense Log", "Mileage Log", "Invoice Tracker"]
    if cleaning:
        order += ["Supplies Tracker"]
    order += ["Monthly Summary", "Profit and Loss", "Year-End Summary"]
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = BRAND if ws.title in ("Start Here", "Dashboard") else (ACCENT if ws.title in ("Settings",) else TAB)
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True

    if example:
        fill_bookkeeping(wb, cleaning)
    return wb


def fill_bookkeeping(wb, cleaning):
    rnd = random.Random(7)
    y = 2026
    st = wb["Settings"]
    st["B4"] = "Sunny Day Cleaning Co." if cleaning else "Maple Lane Studio"

    def d(m, day):
        return dt.date(y, m, min(day, 28))
    if cleaning:
        clients = [("Johnson family", "12 Oak St", "Weekly", 120, "Monday", "Key under the mat, dog Bella"),
                   ("Patel residence", "48 Pine Ave", "Bi-weekly", 140, "Wednesday", "Alarm code in app"),
                   ("Green Dental Office", "200 Main St", "Weekly", 180, "Friday", "After 6 pm"),
                   ("Lopez apartment", "9 River Rd #4", "Monthly", 110, "Tuesday", "Buzz 4"),
                   ("Miller house", "77 Hill Ct", "Bi-weekly", 130, "Thursday", "Cat stays inside"),
                   ("Brightside Realty", "15 Market Sq", "Weekly", 160, "Monday", "Front desk key"),
                   ("Chen family", "3 Elm Way", "One-time", 260, "Flexible", "Move-out clean")]
        cl = wb["Client List"]
        for i, c in enumerate(clients):
            r = FIRST + i
            for j, v in enumerate([c[0], c[1], "555-01" + str(20 + i), c[0].split()[0].lower() + "@example.com", c[2], c[3], c[4], c[5], d(1, 3 + i), "Yes"]):
                cl.cell(row=r, column=j + 1, value=v)
        jl = wb["Job Log"]
        r = FIRST
        for m in range(1, 13):
            for c in clients[:6]:
                n = {"Weekly": 4, "Bi-weekly": 2, "Monthly": 1}[c[2]]
                if m > 6 and c[0] == "Lopez apartment":
                    continue
                for k in range(n):
                    if r > LAST:
                        break
                    svc = "Office clean" if c[0] in ("Green Dental Office", "Brightside Realty") else "Regular clean"
                    paid = "No" if (m == 12 and k == n - 1 and rnd.random() < 0.5) else "Yes"
                    for j, v in enumerate([d(m, 2 + k * 7), c[0], svc, rnd.choice([2, 2.5, 3]), c[3], paid, rnd.choice(["Card", "Bank transfer", "Cash"])]):
                        jl.cell(row=r, column=j + 1, value=v)
                    r += 1
            if m in (3, 8):
                for j, v in enumerate([d(m, 20), "Chen family", "Move-in / move-out", 6, 260, "Yes", "Card"]):
                    jl.cell(row=r, column=j + 1, value=v)
                r += 1
        inc_rows = [("Tips", "Various clients", "Holiday tips"), ("Product sales", "Johnson family", "Eco spray refill"), ("Referral bonus", "Brightside Realty", "New client referral")]
        exp_items = [("Cleaning supplies", "CleanCo Wholesale", 160, 260), ("Subcontractors", "Helper (contract)", 600, 950), ("Equipment", "Vacuum and tools", 40, 220), ("Vehicle and fuel", "Gas station", 60, 110), ("Insurance", "SafeGuard Insurance", 95, 95),
                     ("Advertising and marketing", "Local Facebook ads", 30, 60), ("Phone and internet", "Mobile carrier", 45, 45), ("Software and apps", "Scheduling app", 29, 29),
                     ("Laundry", "Laundromat", 20, 35), ("Bank and payment fees", "Card processor", 18, 40)]
        sup = wb["Supplies Tracker"]
        for i, (p, u, s, ro, c) in enumerate([("All-purpose cleaner", "bottle", 6, 4, 4.5), ("Glass cleaner", "bottle", 3, 4, 3.8), ("Microfiber cloths", "pack", 5, 2, 12),
                                               ("Disinfectant spray", "bottle", 2, 3, 6.2), ("Mop pads", "pack", 4, 2, 15), ("Trash bags", "box", 1, 2, 9.5), ("Gloves", "box", 6, 3, 8)]):
            for j, v in enumerate([p, u, s, ro, c]):
                sup.cell(row=FIRST + i, column=j + 1, value=v)
            sup.cell(row=FIRST + i, column=8, value="CleanCo Wholesale")
    else:
        inc_rows = [("Services", "Client", "Design project"), ("Products", "Online shop", "Product sales"), ("Commissions", "Agency", "Referral commission"), ("Affiliate income", "Affiliate network", "Monthly payout")]
        exp_items = [("Software and subscriptions", "Design software", 25, 55), ("Advertising and marketing", "Social media ads", 40, 120), ("Office supplies", "Office store", 15, 60),
                     ("Phone and internet", "Internet provider", 70, 70), ("Rent or workspace", "Coworking space", 250, 250), ("Contract labor", "Freelance assistant", 300, 700), ("Equipment", "Computer and tools", 30, 400), ("Supplies and materials", "Craft supplier", 40, 160),
                     ("Bank and payment fees", "Payment processor", 12, 35), ("Shipping and postage", "Post office", 20, 70), ("Meals (business)", "Cafe", 15, 45)]
    inc = wb["Income Log"]
    r = FIRST
    clients_names = ["Harper & Co", "Blue Fern Bakery", "J. Alvarez", "Northside Gym", "K. Brooks", "Willow Florist"]
    for m in range(1, 13):
        k = 1 if cleaning else rnd.randint(3, 6)
        for _ in range(k):
            cat, src, desc = rnd.choice(inc_rows)
            if not cleaning and cat == "Services":
                src = rnd.choice(clients_names)
            amt = round(rnd.uniform(20, 60), 2) if cleaning else round(rnd.uniform(150, 900), 2)
            for j, v in enumerate([d(m, rnd.randint(1, 28)), src, desc, cat, rnd.choice(["Bank transfer", "PayPal", "Stripe", "Card"]), amt]):
                inc.cell(row=r, column=j + 1, value=v)
            r += 1
    ex = wb["Expense Log"]
    r = FIRST
    for m in range(1, 13):
        for cat, vend, lo, hi in exp_items:
            if rnd.random() < 0.85:
                for j, v in enumerate([d(m, rnd.randint(1, 28)), vend, cat.capitalize(), cat, rnd.choice(["Card", "Bank transfer"]), round(rnd.uniform(lo, hi), 2), "Yes" if rnd.random() < 0.9 else "No"]):
                    ex.cell(row=r, column=j + 1, value=v)
                r += 1
    mi = wb["Mileage Log"]
    r = FIRST
    for m in range(1, 13):
        for _ in range(rnd.randint(2, 4)):
            to = rnd.choice(["Client office", "Supplier", "Post office", "Bank"]) if not cleaning else rnd.choice(["Johnson family", "Green Dental Office", "CleanCo Wholesale", "Patel residence"])
            for j, v in enumerate([d(m, rnd.randint(1, 28)), "Home office", to, "Client visit" if not cleaning else "Job", round(rnd.uniform(4, 32), 1)]):
                mi.cell(row=r, column=j + 1, value=v)
            r += 1
    iv = wb["Invoice Tracker"]
    for i in range(14):
        m = 1 + i % 11 if i < 11 else 9 + i - 10
        issue = d(m, 5 + i % 3)
        due = issue + dt.timedelta(days=30)
        paid = issue + dt.timedelta(days=rnd.randint(5, 28)) if i < 11 else None
        for j, v in enumerate([f"INV-{1001 + i}", rnd.choice(clients_names) if not cleaning else rnd.choice(["Green Dental Office", "Brightside Realty"]), issue, due, round(rnd.uniform(300, 1800), 2) if not cleaning else 720, paid]):
            iv.cell(row=FIRST + i, column=j + 1, value=v)


# ---------------------------------------------------------------- ESKÜVŐ
def wedding(example):
    wb = Workbook()
    start_here(wb, "All-in-One Wedding Planner Spreadsheet", [
        "WELCOME:",
        "Congratulations! This workbook keeps your whole wedding in one place: budget, guests, seating, vendors, payments and the day itself. The Dashboard updates by itself as you fill in the other tabs.",
        "",
        "STEP 1. SETTINGS:",
        "Type your names, wedding date, total budget and currency symbol. The countdown starts right away.",
        "",
        "STEP 2. FILL IN AS YOU GO:",
        "Budget Tracker: estimated vs. actual cost for each category, with paid and still due.",
        "Guest List: one line per guest. RSVP, meal, table number, gift and thank-you note.",
        "Seating Plan: counts guests per table from the Guest List and warns you when a table is too full.",
        "12-Month Checklist: mark tasks Done. Vendors: contacts, contracts and deposits. Payment Schedule: every payment with its due date.",
        "Wedding Day Timeline: the day hour by hour, so everyone knows where to be.",
        "",
        "TIPS:",
        "Google Sheets: use File > Make a copy from the link in your PDF, then Share it with your partner or planner so you can plan together.",
        "Excel: open the .xlsx file from the ZIP. Dates are shown as e.g. Jun 12, 2027 so they read the same in every country.",
        "The Example file shows sample entries. Start your own plan in the Blank file.",
    ])
    ws = wb["Start Here"]
    ws["B26"] = "Planning aid only. Always check contracts and payment terms with your vendors."
    st = wb.create_sheet("Settings")
    title(st, "Settings", "Fill these in first.")
    for i, (k, v) in enumerate([("Couple's names", "Emma & James" if example else None), ("Wedding date", dt.date(2027, 6, 12) if example else None),
                                ("Total budget", 30000 if example else None), ("Currency symbol", "$"), ("Seats per table", 8)]):
        st.cell(row=4 + i, column=1, value=k).font = Font(bold=True)
        st.cell(row=4 + i, column=2, value=v)
    style_range(st, 4, 8, 2, 2, "in")
    st["B5"].number_format = DATEF
    st["B6"].number_format = MONEY
    st["A11"] = "Budget categories"
    st["A11"].font = Font(bold=True, color="FFFFFF")
    st["A11"].fill = PatternFill("solid", fgColor=BRAND)
    cats = ["Venue", "Catering", "Drinks", "Photography", "Videography", "Attire", "Hair and makeup", "Flowers", "Music / DJ",
            "Officiant", "Rings", "Invitations and stationery", "Decor", "Cake", "Transport", "Favors and gifts", "Wedding party gifts",
            "Honeymoon", "Other", ""]
    for i, c in enumerate(cats):
        st.cell(row=12 + i, column=1, value=c or None)
    style_range(st, 12, 31, 1, 1, "in")
    st.column_dimensions["A"].width = 30
    st.column_dimensions["B"].width = 22
    protect(st)

    bt = wb.create_sheet("Budget Tracker")
    title(bt, "Budget Tracker", "Estimated vs. actual. Paid and Due fill the Dashboard.")
    header(bt, 4, ["Category", "Item", "Estimated", "Actual", "Paid so far", "Still due", "Difference", "Notes"], [24, 28, 13, 13, 13, 13, 13, 30])
    style_range(bt, FIRST, FIRST + 99, 1, 5, "in", MONEY)
    style_range(bt, FIRST, FIRST + 99, 8, 8, "in")
    style_range(bt, FIRST, FIRST + 99, 6, 7, "calc", MONEY)
    for r in range(FIRST, FIRST + 100):
        bt.cell(row=r, column=1).number_format = "General"
        bt.cell(row=r, column=2).number_format = "General"
        bt.cell(row=r, column=6, value=f'=IF(AND(D{r}="",C{r}=""),"",IF(D{r}="",C{r},D{r})-E{r})')
        bt.cell(row=r, column=7, value=f'=IF(OR(C{r}="",D{r}=""),"",C{r}-D{r})')
    bt.conditional_formatting.add(f"G{FIRST}:G{FIRST + 99}", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="B03A2E", bold=True)))
    dv_list(bt, "=Settings!$A$12:$A$31", f"A{FIRST}:A{FIRST + 99}")
    bt["J4"] = "By category"
    bt["J4"].font = Font(bold=True, color=BRAND)
    bt["J5"], bt["K5"], bt["L5"] = "Category", "Estimated", "Actual"
    for i in range(20):
        r = 6 + i
        bt.cell(row=r, column=10, value=f'=IF(Settings!A{12 + i}="","",Settings!A{12 + i})')
        bt.cell(row=r, column=11, value=f'=IF(J{r}="","",SUMIFS($C$5:$C$104,$A$5:$A$104,J{r}))').number_format = MONEY
        bt.cell(row=r, column=12, value=f'=IF(J{r}="","",SUMIFS($D$5:$D$104,$A$5:$A$104,J{r}))').number_format = MONEY
    style_range(bt, 6, 25, 10, 12, "calc")
    for r in range(6, 26):
        bt.cell(row=r, column=11).number_format = MONEY
        bt.cell(row=r, column=12).number_format = MONEY
    bt.column_dimensions["J"].width = 24
    bt.column_dimensions["K"].width = 13
    bt.column_dimensions["L"].width = 13
    bt.freeze_panes = "A5"
    protect(bt)

    gl = wb.create_sheet("Guest List")
    title(gl, "Guest List", "One line per guest. The table number feeds the Seating Plan.")
    header(gl, 4, ["Guest name", "Side", "Group", "Plus one?", "Invitation sent?", "RSVP", "Meal", "Dietary notes", "Table #", "Gift", "Thank-you sent?", "Address"],
           [24, 10, 14, 9, 11, 11, 12, 20, 8, 20, 11, 30])
    style_range(gl, FIRST, FIRST + 299, 1, 12, "in")
    dv_list(gl, '"Partner 1,Partner 2,Both"', f"B{FIRST}:B{FIRST + 299}")
    dv_list(gl, '"Family,Friends,Work,Other"', f"C{FIRST}:C{FIRST + 299}")
    for c in "DEK":
        dv_list(gl, '"Yes,No"', f"{c}{FIRST}:{c}{FIRST + 299}")
    dv_list(gl, '"Attending,Declined,Waiting"', f"F{FIRST}:F{FIRST + 299}")
    dv_list(gl, '"Meat,Fish,Vegetarian,Vegan,Kids,Other"', f"G{FIRST}:G{FIRST + 299}")
    gl.conditional_formatting.add(f"F{FIRST}:F{FIRST + 299}", CellIsRule(operator="equal", formula=['"Attending"'], fill=PatternFill("solid", fgColor="D5F5E3")))
    gl.conditional_formatting.add(f"F{FIRST}:F{FIRST + 299}", CellIsRule(operator="equal", formula=['"Declined"'], fill=PatternFill("solid", fgColor="FADBD8")))
    gl.freeze_panes = "B5"
    gl.auto_filter.ref = f"A4:L{FIRST + 299}"
    protect(gl)

    sp = wb.create_sheet("Seating Plan")
    title(sp, "Seating Plan", "Guests per table come from the Guest List (attending guests + plus ones).")
    header(sp, 4, ["Table #", "Table name (optional)", "Guests", "Plus ones", "Total seated", "Seats", "Status"], [9, 26, 10, 10, 12, 9, 14])
    G = f"'Guest List'!$I$5:$I${FIRST + 299}"
    R = f"'Guest List'!$F$5:$F${FIRST + 299}"
    P = f"'Guest List'!$D$5:$D${FIRST + 299}"
    for i in range(30):
        r = FIRST + i
        sp.cell(row=r, column=1, value=i + 1)
        sp.cell(row=r, column=3, value=f'=COUNTIFS({G},A{r},{R},"<>Declined")')
        sp.cell(row=r, column=4, value=f'=COUNTIFS({G},A{r},{R},"<>Declined",{P},"Yes")')
        sp.cell(row=r, column=5, value=f"=C{r}+D{r}")
        sp.cell(row=r, column=6, value="=Settings!$B$8")
        sp.cell(row=r, column=7, value=f'=IF(E{r}=0,"",IF(E{r}>F{r},"Too full",IF(E{r}=F{r},"Full","Space left")))')
    style_range(sp, FIRST, FIRST + 29, 1, 2, "in")
    style_range(sp, FIRST, FIRST + 29, 3, 7, "calc")
    sp.conditional_formatting.add(f"G{FIRST}:G{FIRST + 29}", CellIsRule(operator="equal", formula=['"Too full"'], font=Font(bold=True, color="B03A2E"), fill=PatternFill("solid", fgColor="FADBD8")))
    sp["I4"] = "Attending, no table yet"
    sp["I4"].font = Font(bold=True)
    sp["I5"] = f"=COUNTIFS('Guest List'!$A$5:$A${FIRST + 299},\"<>\",{G},\"\",{R},\"Attending\")"
    sp["I5"].font = Font(size=14, bold=True, color=BRAND)
    sp.column_dimensions["I"].width = 24
    protect(sp)

    ck = wb.create_sheet("12-Month Checklist")
    title(ck, "12-Month Checklist", "Mark each task Done. Progress shows on the Dashboard.")
    header(ck, 4, ["When", "Task", "Who", "Done?", "Notes"], [22, 52, 14, 9, 30])
    tasks = [("12+ months before", t) for t in ["Set your total budget", "Draft the guest list", "Choose a date and season", "Book the venue", "Hire a planner (optional)"]] + \
            [("10-12 months before", t) for t in ["Book photographer", "Book caterer", "Choose wedding party", "Start dress / suit shopping", "Book band or DJ"]] + \
            [("8-10 months before", t) for t in ["Send save-the-dates", "Book officiant", "Book florist", "Plan honeymoon", "Book videographer"]] + \
            [("6-8 months before", t) for t in ["Order invitations", "Book hair and makeup", "Order cake", "Book transport", "Reserve rentals"]] + \
            [("4-6 months before", t) for t in ["Buy rings", "Plan the ceremony", "Book rehearsal dinner venue", "Choose favors", "Wedding party attire"]] + \
            [("2-4 months before", t) for t in ["Mail invitations", "Final dress fittings", "Write vows", "Plan the menu tasting", "Apply for marriage license (check local rules)"]] + \
            [("1 month before", t) for t in ["Track RSVPs", "Finalize seating plan", "Confirm all vendors", "Make the day-of timeline", "Pay final balances"]] + \
            [("Final week", t) for t in ["Give final headcount", "Pack for honeymoon", "Prepare vendor tips", "Rehearsal", "Rest and enjoy"]] + \
            [("After the wedding", t) for t in ["Send thank-you notes", "Return rentals", "Change name documents (if you choose)", "Review vendors", "Preserve dress and flowers"]]
    for i, (w, t) in enumerate(tasks):
        ck.cell(row=FIRST + i, column=1, value=w)
        ck.cell(row=FIRST + i, column=2, value=t)
    nck = 80
    style_range(ck, FIRST, FIRST + nck - 1, 1, 5, "in")
    dv_list(ck, '"Done,In progress,Not started"', f"D{FIRST}:D{FIRST + nck - 1}")
    ck.conditional_formatting.add(f"A{FIRST}:E{FIRST + nck - 1}", FormulaRule(formula=[f'$D{FIRST}="Done"'], font=Font(color="7F8C8D", strike=True)))
    ck.freeze_panes = "A5"
    protect(ck)

    vd = wb.create_sheet("Vendors")
    title(vd, "Vendors", "Contacts, contracts and deposits in one place.")
    header(vd, 4, ["Category", "Vendor", "Contact person", "Phone", "Email", "Contract signed?", "Total cost", "Deposit paid", "Balance", "Final payment due", "Notes"],
           [20, 24, 18, 14, 24, 11, 12, 12, 12, 15, 26])
    style_range(vd, FIRST, FIRST + 59, 1, 8, "in")
    style_range(vd, FIRST, FIRST + 59, 10, 11, "in")
    style_range(vd, FIRST, FIRST + 59, 9, 9, "calc", MONEY)
    for r in range(FIRST, FIRST + 60):
        vd.cell(row=r, column=7).number_format = MONEY
        vd.cell(row=r, column=8).number_format = MONEY
        vd.cell(row=r, column=10).number_format = DATEF
        vd.cell(row=r, column=9, value=f'=IF(G{r}="","",G{r}-H{r})')
    dv_list(vd, "=Settings!$A$12:$A$31", f"A{FIRST}:A{FIRST + 59}")
    dv_list(vd, '"Yes,No"', f"F{FIRST}:F{FIRST + 59}")
    vd.freeze_panes = "C5"
    protect(vd)

    ps = wb.create_sheet("Payment Schedule")
    title(ps, "Payment Schedule", "Every payment with its due date. Status updates by itself.")
    header(ps, 4, ["Vendor", "What for", "Amount", "Due date", "Paid?", "Status", "Days until due"], [24, 28, 12, 15, 9, 12, 13])
    style_range(ps, FIRST, FIRST + 79, 1, 5, "in")
    style_range(ps, FIRST, FIRST + 79, 6, 7, "calc")
    for r in range(FIRST, FIRST + 80):
        ps.cell(row=r, column=3).number_format = MONEY
        ps.cell(row=r, column=4).number_format = DATEF
        ps.cell(row=r, column=6, value=f'=IF(C{r}="","",IF(E{r}="Yes","Paid",IF(D{r}="","No date",IF(D{r}<TODAY(),"Overdue",IF(D{r}-TODAY()<=14,"Due soon","Upcoming")))))')
        ps.cell(row=r, column=7, value=f'=IF(OR(F{r}="Paid",D{r}=""),"",D{r}-TODAY())')
    dv_list(ps, '"Yes,No"', f"E{FIRST}:E{FIRST + 79}")
    ps.conditional_formatting.add(f"F{FIRST}:F{FIRST + 79}", CellIsRule(operator="equal", formula=['"Overdue"'], font=Font(bold=True, color="B03A2E"), fill=PatternFill("solid", fgColor="FADBD8")))
    ps.conditional_formatting.add(f"F{FIRST}:F{FIRST + 79}", CellIsRule(operator="equal", formula=['"Due soon"'], fill=PatternFill("solid", fgColor="FCF3CF")))
    ps.conditional_formatting.add(f"F{FIRST}:F{FIRST + 79}", CellIsRule(operator="equal", formula=['"Paid"'], font=Font(color="1E8449"), fill=PatternFill("solid", fgColor="D5F5E3")))
    ps.freeze_panes = "A5"
    protect(ps)

    tl = wb.create_sheet("Wedding Day Timeline")
    title(tl, "Wedding Day Timeline", "The day hour by hour. Share it with your wedding party and vendors.")
    header(tl, 4, ["Time", "What happens", "Who", "Where", "Notes"], [10, 36, 22, 20, 30])
    style_range(tl, FIRST, FIRST + 49, 1, 5, "in")
    for r in range(FIRST, FIRST + 50):
        tl.cell(row=r, column=1).number_format = "h:mm AM/PM"
    protect(tl)

    db = wb.create_sheet("Dashboard")
    title(db, "Dashboard", None)
    db["A2"] = '=IF(Settings!B4="","Your wedding",Settings!B4)&IF(Settings!B5="",""," · "&TEXT(Settings!B5,"mmmm d, yyyy"))'
    db["A2"].font = Font(size=12, color="5F6B6D")
    for c in "ABCDEFGHIJKL":
        db.column_dimensions[c].width = 14
    kpi(db, "A4", "DAYS TO GO", '=IF(Settings!B5="","",MAX(0,Settings!B5-TODAY()))', "0")
    kpi(db, "C4", "TOTAL BUDGET", "=Settings!B6")
    kpi(db, "E4", "SPENT (ACTUAL)", f"=SUM('Budget Tracker'!D5:D104)")
    kpi(db, "G4", "LEFT TO SPEND", "=C5-E5")
    kpi(db, "I4", "PAID SO FAR", f"=SUM('Budget Tracker'!E5:E104)")
    kpi(db, "K4", "STILL DUE", f"=SUM('Budget Tracker'!F5:F104)")
    kpi(db, "A7", "GUESTS INVITED", f"=COUNTA('Guest List'!A5:A{FIRST + 299})", "0")
    kpi(db, "C7", "ATTENDING (WITH +1)", f"=COUNTIF('Guest List'!F5:F{FIRST + 299},\"Attending\")+COUNTIFS('Guest List'!F5:F{FIRST + 299},\"Attending\",'Guest List'!D5:D{FIRST + 299},\"Yes\")", "0")
    kpi(db, "E7", "DECLINED", f"=COUNTIF('Guest List'!F5:F{FIRST + 299},\"Declined\")", "0")
    kpi(db, "G7", "WAITING FOR RSVP", f"=COUNTA('Guest List'!A5:A{FIRST + 299})-COUNTIF('Guest List'!F5:F{FIRST + 299},\"Attending\")-COUNTIF('Guest List'!F5:F{FIRST + 299},\"Declined\")", "0")
    kpi(db, "I7", "CHECKLIST DONE", f"=IFERROR(COUNTIF('12-Month Checklist'!D5:D84,\"Done\")/COUNTA('12-Month Checklist'!B5:B84),0)", "0%")
    kpi(db, "K7", "PAYMENTS OVERDUE", f"=COUNTIF('Payment Schedule'!F5:F84,\"Overdue\")", "0")
    kpi(db, "A10", "THANK-YOUS TO WRITE", f"=COUNTIFS('Guest List'!J5:J{FIRST + 299},\"<>\",'Guest List'!K5:K{FIRST + 299},\"<>Yes\")", "0")
    kpi(db, "C10", "TABLES TOO FULL", "=COUNTIF('Seating Plan'!G5:G34,\"Too full\")", "0")
    kpi(db, "E10", "NO TABLE YET", "='Seating Plan'!I5", "0")
    db["A13"] = "Budget by category: estimated vs. actual"
    db["A13"].font = Font(bold=True, color=BRAND)
    ch = BarChart()
    ch.type = "bar"
    ch.title = "Estimated vs. actual"
    ch.add_data(Reference(bt, min_col=11, max_col=12, min_row=5, max_row=25), titles_from_data=True)
    ch.set_categories(Reference(bt, min_col=10, min_row=6, max_row=25))
    ch.height, ch.width = 11, 30
    ch.series[0].graphicalProperties.solidFill = SERIES2
    ch.series[1].graphicalProperties.solidFill = BRAND
    db.add_chart(ch, "A14")
    protect(db)

    order = ["Start Here", "Settings", "Dashboard", "Budget Tracker", "Guest List", "Seating Plan", "12-Month Checklist",
             "Vendors", "Payment Schedule", "Wedding Day Timeline"]
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = BRAND if ws.title in ("Start Here", "Dashboard") else (ACCENT if ws.title == "Settings" else TAB)
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
    if example:
        fill_wedding(wb)
    return wb


def fill_wedding(wb):
    rnd = random.Random(11)
    bt = wb["Budget Tracker"]
    rows = [("Venue", "Barn venue + ceremony", 6000, 6200, 3000), ("Catering", "Dinner for 110", 7000, 6850, 2000), ("Drinks", "Bar package", 1800, 1950, 500),
            ("Photography", "Full day", 2800, 2800, 1000), ("Attire", "Dress + alterations", 1800, 1650, 1650), ("Attire", "Suit", 600, 540, 540),
            ("Hair and makeup", "Bride + 3", 650, 700, 200), ("Flowers", "Bouquets + tables", 1500, 1380, 400), ("Music / DJ", "DJ 6 hours", 1200, 1100, 300),
            ("Officiant", "Ceremony", 400, 400, 400), ("Rings", "Two bands", 1200, 1060, 1060), ("Invitations and stationery", "Printed suite", 450, 395, 395),
            ("Cake", "3 tiers", 500, 0, 0), ("Decor", "Lights and candles", 600, 0, 0), ("Transport", "Shuttle", 450, 0, 0)]
    for i, (c, it, e, a, p) in enumerate(rows):
        for j, v in enumerate([c, it, e, a or None, p]):
            bt.cell(row=FIRST + i, column=j + 1, value=v)
    gl = wb["Guest List"]
    first = ["Olivia", "Liam", "Ava", "Noah", "Mia", "Ethan", "Sophia", "Lucas", "Grace", "Henry", "Chloe", "Jack", "Ella", "Leo", "Lily", "Owen", "Zoe", "Ben", "Ruby", "Sam"]
    last = ["Smith", "Brown", "Taylor", "Wilson", "Davis", "Clark", "Lewis", "Walker", "Hall", "Young"]
    names = [f"{a} {b}" for a in first for b in last]
    rnd.shuffle(names)
    for i in range(48):
        rs = rnd.choices(["Attending", "Declined", "Waiting"], [0.7, 0.1, 0.2])[0]
        table = (i % 8) + 1 if rs == "Attending" and i < 44 else None
        gift = rnd.choice(["Toaster", "Gift card", "Vase", "Cash", None, None]) if rs == "Attending" else None
        vals = [names[i], rnd.choice(["Partner 1", "Partner 2"]), rnd.choice(["Family", "Friends", "Work"]),
                "Yes" if rnd.random() < 0.25 else "No", "Yes", rs, rnd.choice(["Meat", "Fish", "Vegetarian"]) if rs == "Attending" else None,
                None, table, gift, ("Yes" if gift and rnd.random() < 0.5 else ("No" if gift else None)), None]
        for j, v in enumerate(vals):
            gl.cell(row=FIRST + i, column=j + 1, value=v)
    sp = wb["Seating Plan"]
    for i, n in enumerate(["Family table", "College friends", "Work friends", "Cousins", "Neighbors", "Old friends", "Partner 2 family", "Partner 1 family"]):
        sp.cell(row=FIRST + i, column=2, value=n)
    ck = wb["12-Month Checklist"]
    for i in range(18):
        ck.cell(row=FIRST + i, column=4, value="Done")
    ck.cell(row=FIRST + 18, column=4, value="In progress")
    vd = wb["Vendors"]
    for i, (c, n, tot, dep, due) in enumerate([("Venue", "Willow Creek Barn", 6200, 3000, dt.date(2027, 5, 12)), ("Catering", "Fresh Table Catering", 6850, 2000, dt.date(2027, 5, 29)),
                                               ("Photography", "Golden Hour Photo", 2800, 1000, dt.date(2027, 6, 1)), ("Flowers", "Bloom & Stem", 1380, 400, dt.date(2027, 5, 29)),
                                               ("Music / DJ", "DJ Sam", 1100, 300, dt.date(2027, 6, 5))]):
        for j, v in enumerate([c, n, "Contact", "555-0100", "hello@example.com", "Yes", tot, dep, None, due]):
            vd.cell(row=FIRST + i, column=j + 1, value=v)
    ps = wb["Payment Schedule"]
    for i, (v, w, a, d, p) in enumerate([("Willow Creek Barn", "Deposit", 3000, dt.date(2026, 3, 1), "Yes"), ("Fresh Table Catering", "Deposit", 2000, dt.date(2026, 6, 1), "Yes"),
                                         ("Golden Hour Photo", "Retainer", 1000, dt.date(2026, 7, 15), "Yes"), ("Bloom & Stem", "Deposit", 400, dt.date(2026, 11, 1), "Yes"),
                                         ("DJ Sam", "Deposit", 300, dt.date(2026, 12, 20), "No"), ("Willow Creek Barn", "Final balance", 3200, dt.date(2027, 5, 12), "No"),
                                         ("Fresh Table Catering", "Final balance", 4850, dt.date(2027, 5, 29), "No"), ("Golden Hour Photo", "Final balance", 1800, dt.date(2027, 6, 1), "No")]):
        for j, val in enumerate([v, w, a, d, p]):
            ps.cell(row=FIRST + i, column=j + 1, value=val)
    tl = wb["Wedding Day Timeline"]
    for i, (h, m, e, who, wh) in enumerate([(9, 0, "Hair and makeup starts", "Bride + bridesmaids", "Hotel suite"), (12, 30, "Photographer arrives", "Golden Hour Photo", "Hotel suite"),
                                            (14, 0, "First look photos", "Couple", "Garden"), (15, 30, "Guests arrive", "Ushers", "Barn"), (16, 0, "Ceremony", "Officiant", "Barn lawn"),
                                            (16, 45, "Cocktail hour", "Catering", "Terrace"), (18, 0, "Dinner and toasts", "Best man, maid of honor", "Barn"),
                                            (19, 30, "First dance + cake", "DJ Sam", "Barn"), (22, 30, "Sparkler send-off", "Everyone", "Driveway")]):
        tl.cell(row=FIRST + i, column=1, value=dt.time(h, m))
        for j, v in enumerate([e, who, wh]):
            tl.cell(row=FIRST + i, column=2 + j, value=v)


PRODUCTS = {
    "small-business-bookkeeping-spreadsheet": ("Small-Business-Bookkeeping", lambda ex: bookkeeping(False, ex)),
    "cleaning-business-bookkeeping-spreadsheet": ("Cleaning-Business-Bookkeeping", lambda ex: bookkeeping(True, ex)),
    "wedding-planner-spreadsheet": ("Wedding-Planner", wedding),
}

if __name__ == "__main__":
    for slug, (fname, fn) in PRODUCTS.items():
        out = ROOT / "termekek" / slug / "files"
        out.mkdir(parents=True, exist_ok=True)
        set_theme(slug)
        for ex, tag in ((True, "Example"), (False, "Blank")):
            wb = fn(ex)
            p = out / f"{fname}-{tag}.xlsx"
            wb.save(p)
            print(p.relative_to(ROOT), len(wb.worksheets), "tabs")
