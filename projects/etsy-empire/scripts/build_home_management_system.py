#!/usr/bin/env python3
"""Family Home Management System (dátum nélküli, örökzöld) → termekek/family-home-management-system/*.html
ÚJ IRÁNY (Nóra, 2026-12-02): csak eszköz-oldalak (tervező, lista, követőlap) – nincs recept, nincs útmutató."""
from pathlib import Path
from common import page_head, icon, footer, cover

SLUG = "family-home-management-system"
NAME = "Family Home Management System"
OUT = Path(__file__).resolve().parent.parent / "termekek" / SLUG

CSS = """
.tbl{ width:100%; border-collapse:collapse; table-layout:fixed; font-size:8.6pt; }
.tbl th{ background:var(--tint); color:var(--dark); font-weight:600; font-size:8pt; padding:5px 4px; border:1px solid var(--line); text-align:left; }
.tbl td{ border:1px solid var(--line); height:var(--rh,.3in); padding:2px 5px; vertical-align:top; color:var(--dark); }
.tbl td.c, .tbl th.c{ text-align:center; vertical-align:middle; }
.tbl tr:nth-child(even) td{ background:#fcfaf6; }
.cal{ display:grid; grid-template-columns:repeat(7,1fr); border-top:1px solid var(--line); border-left:1px solid var(--line); flex:1; }
.cal div{ border-right:1px solid var(--line); border-bottom:1px solid var(--line); min-height:.95in; padding:3px 5px; font-size:7.5pt; color:var(--sage); }
.cal .h{ min-height:0; background:var(--tint); color:var(--dark); font-weight:600; text-align:center; padding:5px 0; font-size:8.5pt; }
.yr{ display:grid; grid-template-columns:repeat(3,1fr); gap:9px; flex:1; }
.yr .m{ border:1px solid var(--line); border-radius:12px; padding:7px 10px; background:#fff; }
.yr .m:nth-child(odd){ background:var(--cream); }
.yr .m b{ font-size:8pt; letter-spacing:.12em; text-transform:uppercase; color:var(--sage); }
.yr .m .wline{ height:.22in; }
.wk{ display:grid; grid-template-columns:repeat(4,1fr); gap:8px; flex:1; }
.wk .d{ border:1px solid var(--line); border-radius:12px; padding:6px 9px; background:#fff; }
.wk .d b{ font-size:8.5pt; color:var(--dark); display:block; margin-bottom:2px; }
.wk .d .wline{ height:.2in; }
.zones{ display:grid; grid-template-columns:1fr 1fr; gap:10px; }
.zone{ border:1px solid var(--line); border-radius:14px; padding:8px 12px; background:#fff; }
.zone:nth-child(4n+2),.zone:nth-child(4n+3){ background:var(--cream); }
.zone h3{ margin:0 0 3px; font-size:9.8pt; color:var(--dark); display:flex; gap:6px; align-items:center; }
.zone .ck{ font-size:8.6pt; padding:3.5px 0; }
.therm{ display:grid; grid-template-columns:repeat(3,1fr); gap:12px; }
.therm .g{ border:1px solid var(--line); border-radius:14px; padding:10px; text-align:center; background:#fff; }
.therm .bar{ display:grid; grid-template-rows:repeat(10,1fr); height:2.6in; width:.55in; margin:8px auto; border:1.5px solid var(--sage); border-radius:14px; overflow:hidden; }
.therm .bar span{ border-bottom:1px solid var(--line); font-size:6.5pt; color:var(--sage); text-align:left; padding-left:3px; }
.star{ display:inline-block; width:16px; height:16px; }
.mini2{ font-size:8.5pt; color:var(--sage); }
"""

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def P(eyebrow, title, ic, body, foot):
    return f'<div class="page">{page_head(eyebrow, title, ic)}{body}{footer(NAME, foot)}</div>'


def lines(n, h=".26in"):
    return "".join(f'<div class="wline" style="height:{h}"></div>' for _ in range(n))


def table(headers, n, widths=None, rh=".3in", center_from=None):
    th = "".join(f'<th{" class=c" if center_from is not None and i >= center_from else ""}'
                 f'{f" style=width:{widths[i]}" if widths and widths[i] else ""}>{h}</th>' for i, h in enumerate(headers))
    tr = "".join("<tr>" + "".join(f'<td{" class=c" if center_from is not None and i >= center_from else ""}></td>' for i in range(len(headers))) + "</tr>" for _ in range(n))
    return f'<table class="tbl" style="--rh:{rh}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def checks(items, n_blank=0):
    return "".join(f'<div class="ck"><span class="chk"></span>{x}</div>' for x in items) + \
        "".join('<div class="ck"><span class="chk"></span><span class="wline" style="flex:1;height:12px;margin:0"></span></div>' for _ in range(n_blank))


def field(label, h=".26in"):
    return f'<div class="col"><span class="lbl">{label}</span><div class="wline" style="height:{h}"></div></div>'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pg = [cover(NAME, "One binder for the whole household: schedules, routines, chores, cleaning, meals, money and the important stuff – undated, so you can start any day of the year.",
                "Undated printable home binder", "28 pages · US Letter + A4 · Print as often as you need", "check")]

    toc = [("Family & schedule", "Family info · Year at a glance · Monthly calendar · Weekly plan · Daily plan · Activities schedule"),
           ("Kids & chores", "Morning & evening routine · Kids' chore chart · Who does what · Reward tracker"),
           ("Cleaning", "Daily & weekly zones · Monthly & seasonal checklist"),
           ("Meals", "Weekly meal plan · Grocery list by aisle · Pantry & freezer inventory"),
           ("Money", "Monthly budget · Bills tracker · Expense log · Savings goals"),
           ("Important records", "Birthdays & dates · Appointments & health log · Home maintenance · Babysitter sheet · Habit tracker · Brain dump · Notes")]
    pg.append(P("Start here", "What's inside", "book",
                '<p class="subtitle">Print the pages you need, as often as you need them. Hole-punch them into a binder with tabs for each section, or slip the weekly pages into sheet protectors and use a dry-erase marker.</p>'
                + "".join(f'<div class="step"><div class="num">{i+1}</div><div><b>{t}</b><p>{d}</p></div></div>' for i, (t, d) in enumerate(toc))
                + '<div class="card warm" style="margin-top:auto"><h3>Undated on purpose</h3><div class="mini">No dates to go out of date: write in the month and week yourself and start whenever you are ready.</div></div>',
                "What's inside"))

    pg.append(P("Family", "Family Information", "hug",
                table(["Name", "Birthday", "Phone", "School / work", "Allergies / notes"], 6, rh=".52in")
                + '<h3 style="margin:14px 0 6px">Emergency contacts</h3>'
                + table(["Who", "Relationship", "Phone", "Address / notes"], 5, rh=".5in")
                + '<h3 style="margin:14px 0 6px">Important numbers</h3>'
                + table(["Doctor / pediatrician", "Dentist", "School office", "Vet", "Insurance"], 2, rh=".6in"),
                "Family information"))

    ms = "".join(f'<div class="m"><b>{m}</b>{lines(4, ".2in")}</div>' for m in MONTHS)
    pg.append(P("The big picture", "Year at a Glance", "calendar",
                '<div class="row" style="margin-bottom:8px">' + field("Year") + field("Our word for this year") + '</div>'
                + f'<div class="yr">{ms}</div>', "Year at a glance"))

    cal = "".join(f'<div class="h">{d}</div>' for d in DAYS) + "<div></div>" * 35
    pg.append(P("Every month", "Monthly Calendar", "calendar",
                '<div class="row" style="margin-bottom:8px">' + field("Month") + field("Year") + field("This month's focus") + '</div>'
                + f'<div class="cal">{cal}</div>', "Monthly calendar"))

    wk = "".join(f'<div class="d"><b>{d}</b>{lines(6, ".2in")}</div>' for d in DAYS) + f'<div class="d" style="background:var(--warm)"><b>Top 3 this week</b>{checks([], 3)}<b style="margin-top:6px">Don\'t forget</b>{lines(2, ".2in")}</div>'
    pg.append(P("Every week", "Weekly Family Plan", "calendar",
                '<div class="row" style="margin-bottom:8px">' + field("Week of") + field("Busy days") + '</div>' + f'<div class="wk">{wk}</div>', "Weekly plan"))

    hours = "".join(f'<tr><td class="c" style="width:.6in;color:var(--sage)">{h}</td><td></td></tr>' for h in ["6 am", "7", "8", "9", "10", "11", "12 pm", "1", "2", "3", "4", "5", "6", "7", "8", "9"])
    pg.append(P("Every day", "Daily Plan", "sun",
                '<div class="row" style="margin-bottom:8px">' + field("Date") + field("Today's priority") + '</div>'
                + '<div class="row"><div class="col" style="flex:1.4">'
                + f'<table class="tbl" style="--rh:.29in"><thead><tr><th class="c" style="width:.6in">Time</th><th>Schedule</th></tr></thead><tbody>{hours}</tbody></table></div>'
                + f'<div class="col"><div class="card"><h3>To do</h3>{checks([], 8)}</div><div class="card warm" style="margin-top:10px"><h3>Meals</h3>'
                + "".join(f'<span class="lbl">{x}</span><div class="wline" style="height:.24in"></div>' for x in ["Breakfast", "Lunch", "Dinner"])
                + '</div><div class="card" style="margin-top:10px"><h3>Notes</h3>' + lines(3, ".22in") + '</div></div></div>', "Daily plan"))

    pg.append(P("Who goes where", "Family Activities Schedule", "child",
                '<p class="subtitle">School, sports, lessons and pick-ups for everyone in one place.</p>'
                + table(["Who"] + DAYS, 8, widths=[".95in"] + [""] * 7, rh=".98in"), "Activities schedule"))

    def routine(title, items):
        rows = "".join(f'<tr><td>{x}</td>' + '<td class="c"><span class="chk"></span></td>' * 7 + "</tr>" for x in items)
        rows += ("<tr><td></td>" + '<td class="c"><span class="chk"></span></td>' * 7 + "</tr>") * 2
        head = "".join(f'<th class="c">{d}</th>' for d in DAYS)
        return f'<h3 style="margin:8px 0 5px">{title}</h3><table class="tbl" style="--rh:.43in"><thead><tr><th style="width:2.1in">Step</th>{head}</tr></thead><tbody>{rows}</tbody></table>'
    pg.append(P("Kids", "Morning & Evening Routine", "sun",
                '<div class="row" style="margin-bottom:6px">' + field("Name") + field("Week of") + '</div>'
                + routine("Morning", ["Get dressed", "Breakfast", "Brush teeth", "Hair & face", "Shoes & backpack"])
                + routine("Evening", ["Tidy toys", "Bath or wash", "Pajamas", "Brush teeth", "Story time"]), "Routine chart"))

    rows = "".join("<tr><td></td>" + '<td class="c" style="font-size:13pt;color:var(--line)">☆</td>' * 7 + '<td></td></tr>' for _ in range(9))
    head = "".join(f'<th class="c">{d}</th>' for d in DAYS)
    pg.append(P("Kids", "Kids' Chore Chart", "star",
                '<div class="row" style="margin-bottom:8px">' + field("Name") + field("Week of") + '</div>'
                + f'<table class="tbl" style="--rh:.66in"><thead><tr><th style="width:2in">Chore</th>{head}<th style="width:.7in" class="c">Stars</th></tr></thead><tbody>{rows}</tbody></table>'
                + '<div class="row" style="margin-top:12px"><div class="card col"><span class="lbl">Goal: stars this week</span><div class="wline"></div></div>'
                + '<div class="card warm col"><span class="lbl">Reward when we reach it</span><div class="wline"></div></div></div>', "Kids' chore chart"))

    pg.append(P("Share the load", "Who Does What", "hug",
                '<p class="subtitle">Write every recurring household job down, agree who owns it and how often it happens. Review it together once a month.</p>'
                + table(["Task", "Owner", "How often", "Backup", "Notes"], 16, widths=["2.1in", "1in", "1in", ".9in", ""], rh=".42in"), "Who does what"))

    rw = "".join(f'<div class="g"><b>{t}</b><div class="mini2">Goal: ____ points</div><div class="bar">' + "".join(f"<span>{v}</span>" for v in range(100, 0, -10)) + '</div><div class="mini2">Reward: ____________</div></div>' for t in ["Name", "Name", "Name"])
    pg.append(P("Kids", "Reward Tracker", "star",
                '<p class="subtitle">Color in a section for every finished chore or routine. Write each child\'s name and reward on top.</p>' + f'<div class="therm">{rw}</div>', "Reward tracker"))

    Z1 = [("bowl", "Kitchen", ["Dishes & counters", "Wipe table", "Sweep floor", "Empty trash"]), ("bath", "Bathroom", ["Wipe sink", "Fresh towels", "Quick toilet wipe"]),
          ("bed", "Bedrooms", ["Make beds", "Clothes in hamper", "10-minute tidy"]), ("window", "Living areas", ["Reset cushions", "Toys away", "Surfaces clear"])]
    Z2 = [("bowl", "Kitchen", ["Clean appliances", "Wipe fridge shelves", "Mop floor"]), ("bath", "Bathroom", ["Scrub shower & tub", "Clean mirror", "Wash bath mats"]),
          ("bed", "Bedrooms", ["Change sheets", "Dust surfaces", "Vacuum floors"]), ("window", "Whole home", ["Laundry day", "Vacuum all rooms", "Take out recycling"])]
    z = lambda Z: "".join(f'<div class="zone"><h3>{icon(i,15)}{t}</h3>{checks(xs, 3)}</div>' for i, t, xs in Z)
    pg.append(P("Cleaning", "Daily & Weekly Cleaning", "check",
                '<h3 style="margin:0 0 6px">Every day (15 minutes)</h3>' + f'<div class="zones">{z(Z1)}</div>'
                + '<h3 style="margin:12px 0 6px">Once a week</h3>' + f'<div class="zones">{z(Z2)}</div>', "Daily & weekly cleaning"))
    Z3 = [("calendar", "Monthly", ["Wipe baseboards", "Clean light switches", "Wash bins", "Vacuum sofa", "Clean microwave & oven", "Declutter one drawer"]),
          ("leaf", "Spring", ["Wash windows", "Clean outdoor area", "Swap wardrobes"]), ("sun", "Summer", ["Clean fans & vents", "Wash curtains", "Check smoke alarms"]),
          ("leaf", "Autumn", ["Clean gutters", "Check heating", "Swap wardrobes"]), ("star", "Winter", ["Deep-clean fridge", "Declutter toys", "Check emergency kit"])]
    pg.append(P("Cleaning", "Monthly & Seasonal Checklist", "check", f'<div class="zones">{z(Z3)}</div>', "Monthly & seasonal"))

    rows = "".join(f"<tr><td>{d}</td><td></td><td></td><td></td><td></td></tr>" for d in DAYS)
    pg.append(P("Meals", "Weekly Meal Plan", "calendar",
                '<div class="row" style="margin-bottom:8px">' + field("Week of") + field("Busy nights") + '</div>'
                + f'<table class="tbl" style="--rh:.92in"><thead><tr><th style="width:.7in">Day</th><th>Breakfast</th><th>Lunch</th><th>Dinner</th><th>Snack</th></tr></thead><tbody>{rows}</tbody></table>', "Weekly meal plan"))
    AIS = [("leaf", "Fruit & veggies", 8), ("fridge", "Dairy & eggs", 6), ("spoon", "Meat, fish & protein", 6), ("cart", "Pantry & grains", 7),
           ("star", "Freezer", 5), ("child", "Kids & lunchbox", 5), ("check", "Home & cleaning", 5), ("book", "Other", 5)]
    pg.append(P("Meals", "Grocery List by Aisle", "cart",
                '<div class="zones">' + "".join(f'<div class="zone"><h3>{icon(i,15)}{t}</h3>{checks([], n)}</div>' for i, t, n in AIS) + '</div>', "Grocery list"))
    pg.append(P("Meals", "Pantry & Freezer Inventory", "fridge",
                '<div class="row"><div class="col">' + table(["Pantry item", "Qty", "Best by"], 22, widths=["", ".5in", ".8in"], rh=".29in") + '</div>'
                + '<div class="col">' + table(["Freezer item", "Qty", "Frozen on"], 22, widths=["", ".5in", ".8in"], rh=".29in") + '</div></div>', "Pantry & freezer"))

    inc = table(["Income", "Expected", "Actual"], 4, rh=".3in")
    exp = table(["Expense", "Budget", "Actual", "Difference"], 14, widths=["", ".8in", ".8in", ".9in"], rh=".29in")
    pg.append(P("Money", "Monthly Budget", "calendar",
                '<div class="row" style="margin-bottom:8px">' + field("Month") + field("Savings goal this month") + '</div>' + inc + '<div style="height:10px"></div>' + exp
                + '<div class="row" style="margin-top:10px"><div class="card col"><span class="lbl">Total income</span><div class="wline"></div></div><div class="card col"><span class="lbl">Total expenses</span><div class="wline"></div></div><div class="card warm col"><span class="lbl">Left over</span><div class="wline"></div></div></div>', "Monthly budget"))
    mh = "".join(f'<th class="c">{m[:3]}</th>' for m in MONTHS)
    rows = "".join("<tr><td></td><td></td><td></td>" + '<td class="c"><span class="chk"></span></td>' * 12 + "</tr>" for _ in range(16))
    pg.append(P("Money", "Bills Tracker", "check",
                '<p class="subtitle">Tick each month when the bill is paid.</p>'
                + f'<table class="tbl" style="--rh:.36in;font-size:7.6pt"><thead><tr><th style="width:1.35in">Bill</th><th style="width:.5in">Due</th><th style="width:.6in">Amount</th>{mh}</tr></thead><tbody>{rows}</tbody></table>', "Bills tracker"))
    pg.append(P("Money", "Expense Log", "cart",
                '<div class="row" style="margin-bottom:8px">' + field("Month") + field("Spending limit") + '</div>'
                + table(["Date", "What", "Category", "Amount", "Running total"], 22, widths=[".7in", "", "1.2in", ".8in", "1in"], rh=".3in"), "Expense log"))
    sv = "".join(f'<div class="g"><b>Saving for</b><div class="wline"></div><div class="mini2">Goal: ________</div><div class="bar">' + "".join(f"<span>{v}%</span>" for v in range(100, 0, -10)) + '</div><div class="mini2">Reached on: ________</div></div>' for _ in range(3))
    pg.append(P("Money", "Savings Goals", "star", '<p class="subtitle">Color in every 10% you save.</p>' + f'<div class="therm">{sv}</div>', "Savings goals"))

    bd = "".join(f'<div class="m"><b>{m}</b>{lines(4, ".2in")}</div>' for m in MONTHS)
    pg.append(P("Records", "Birthdays & Important Dates", "heart", f'<div class="yr">{bd}</div>', "Birthdays & dates"))
    pg.append(P("Records", "Appointments & Health Log", "heart",
                table(["Date", "Who", "Doctor / reason", "Notes / medicine", "Next visit"], 18, widths=[".7in", ".9in", "1.7in", "", ".9in"], rh=".44in"), "Appointments & health"))
    pg.append(P("Records", "Home Maintenance Log", "window",
                table(["Date", "What was done", "Who / company", "Cost", "Next due"], 18, widths=[".7in", "", "1.5in", ".7in", ".9in"], rh=".44in"), "Home maintenance"))
    pg.append(P("Records", "Babysitter & Caregiver Sheet", "child",
                '<div class="row">' + field("Parents' names") + field("Phone numbers") + '</div><div class="row">' + field("Address") + field("Wi-Fi") + '</div>'
                + table(["Child", "Age", "Bedtime", "Allergies / medicine", "Comfort items"], 4, rh=".62in")
                + '<div class="row" style="margin-top:12px"><div class="card col"><h3>House rules</h3>' + lines(10, ".26in") + '</div>'
                + '<div class="card warm col"><h3>Emergency contacts</h3>' + lines(10, ".26in") + '</div></div>', "Babysitter sheet"))
    dh = "".join(f'<th class="c" style="font-size:6.5pt;padding:3px 0">{d}</th>' for d in range(1, 32))
    rows = "".join("<tr><td></td>" + "<td></td>" * 31 + "</tr>" for _ in range(12))
    pg.append(P("Habits", "Family Habit Tracker", "check",
                '<div class="row" style="margin-bottom:8px">' + field("Month") + field("Our family goal") + '</div>'
                + f'<table class="tbl" style="--rh:.42in"><thead><tr><th style="width:1.5in">Habit</th>{dh}</tr></thead><tbody>{rows}</tbody></table>', "Habit tracker"))
    pg.append(P("Clear your head", "Brain Dump & To-Do", "book",
                '<div class="row"><div class="card col"><h3>Everything on my mind</h3>' + lines(14, ".27in") + '</div>'
                + f'<div class="col"><div class="card"><h3>Must do</h3>{checks([], 6)}</div><div class="card warm" style="margin-top:10px"><h3>Can wait / delegate</h3>{checks([], 6)}</div></div></div>', "Brain dump"))
    pg.append(P("Notes", "Notes", "book", lines(24, ".33in"), "For personal use only · © AureliaVenn"))

    html = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{NAME}</title><link rel="stylesheet" href="../../assets/base.css"><style>{CSS}</style></head><body>{"".join(pg)}</body></html>'
    (OUT / f"{SLUG}.html").write_text(html, encoding="utf-8")
    print("wrote", OUT / f"{SLUG}.html", len(pg), "pages")


if __name__ == "__main__":
    main()
