#!/usr/bin/env python3
"""Undated ADHD-friendly Digital Planner (GoodNotes / Notability), kattintható PDF – ÚJ IRÁNY 2026-12-02, sor #2.
Csak eszköz-oldalak (tervező, követőlap), nincs útmutató/tanács. Dátum nélküli → örökzöld.
  python3 scripts/build_adhd_digital_planner.py
  PDF_W=7.5in PDF_H=10in node scripts/render_pdf.js termekek/adhd-digital-planner-undated/adhd-digital-planner-undated.html"""
from pathlib import Path
import build_digital_planner_2027 as base

SLUG = "adhd-digital-planner-undated"
OUT = Path(__file__).resolve().parent.parent / "termekek" / SLUG
COL = base.COL
DAYS = base.DAYS
CSS = base.CSS + """
.tabs a{font-size:7pt}
.chk{display:inline-block;width:11px;height:11px;border:1.4px solid #b8afa5;border-radius:3px;margin-right:6px;vertical-align:-1px}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:.1in}
.tb{width:100%;border-collapse:collapse;font-size:8pt}.tb td{border:1px solid #e9e2d8;height:.3in;padding:2px 5px}
.tb td.h{background:#f4efe8;font-weight:700;font-size:7.5pt;color:#6b635b;height:.24in}
.idx a{display:block;padding:.1in .14in;border-radius:10px;color:#fff;font-weight:800;font-size:11pt;margin-bottom:.06in}
.tb.s td{height:.205in;padding:0 4px}
.energy span{display:inline-block;width:.32in;height:.32in;border:1.4px solid #d9d0c4;border-radius:50%;margin-right:4px;text-align:center;line-height:.3in;font-size:8pt;color:#a39a90}
"""
TOOLS = [("braindump", "Brain dump"), ("breakdown", "Task breakdown"), ("menu", "Dopamine menu"), ("routines", "Routines"),
         ("habits", "Habit tracker"), ("mood", "Mood & energy"), ("care", "Meds, water & sleep"), ("wins", "Wins & rewards"), ("money", "Money check-in")]


def tabs(on=None):
    t = [f'<a href="#index" style="background:#4a4540" class="{"on" if on=="index" else ""}">INDEX</a>']
    for i in range(12):
        t.append(f'<a href="#m{i+1}" style="background:{COL[i]}" class="{"on" if on==i+1 else ""}">M{i+1}</a>')
    t.append(f'<a href="#daily" style="background:#6b635b" class="{"on" if on=="daily" else ""}">DAILY</a>')
    t.append(f'<a href="#tools" style="background:#4a4540" class="{"on" if on=="tools" else ""}">TOOLS</a>')
    t.append(f'<a href="#notes" style="background:#8a8178" class="{"on" if on=="notes" else ""}">NOTES</a>')
    return '<div class="tabs">' + "".join(t) + "</div>"


def page(body, on=None, pid=None):
    return f'<div class="page"{f" id={chr(34)}{pid}{chr(34)}" if pid else ""}><div class="main">{body}</div>{tabs(on)}</div>'


ln = lambda n: '<div class="ln"></div>' * n
box = lambda lbl, n, extra="": f'<div class="box" {extra}><div class="lbl">{lbl}</div>{ln(n)}</div>'
chk = lambda n: "".join('<div class="ln" style="display:flex;align-items:center"><span class="chk"></span></div>' for _ in range(n))


def main():
    OUT.mkdir(parents=True, exist_ok=True); P = []
    P.append(f'<div class="page" id="cover" style="background:linear-gradient(160deg,#f3ece2,#e6eef0)"><div class="main" style="align-items:center;justify-content:center;text-align:center">'
             f'<div class="eb" style="color:#7C9A92">Undated digital planner · GoodNotes · Notability</div><h1 style="font-size:40pt">Focus</h1><h1>Planner</h1>'
             f'<p style="font-size:11pt;color:#6b635b;max-width:4.6in;line-height:1.5">ADHD-friendly: one page at a time, big boxes, no dates to fall behind on. Start any day.</p>'
             f'<a href="#index" class="btn" style="background:#7C9A92;font-size:11pt;padding:8px 22px;margin-top:.2in">Open</a>'
             f'<div class="box" style="width:4in;margin-top:.5in;text-align:left"><div class="lbl">This planner belongs to</div><div class="ln"></div></div></div>{tabs()}</div>')
    mlinks = "".join(f'<a href="#m{i+1}" style="background:{COL[i]};display:inline-block;width:23%;margin-right:2%;text-align:center">Month {i+1}</a>' for i in range(12))
    tlinks = "".join(f'<a href="#{k}" style="background:#6b635b">{v}</a>' for k, v in TOOLS)
    P.append(page('<div class="eb" style="color:#7C9A92">Tap anywhere</div><h2>Index</h2>'
                  '<div class="box" style="font-size:9.5pt;line-height:1.5;margin-bottom:.1in">Import the PDF into GoodNotes, Notability or any PDF annotation app. Tap the tabs on the right or the buttons below. Links work in read mode or with the pointer tool. Write the month name yourself – the planner never goes out of date.</div>'
                  f'<div class="idx">{mlinks}</div><div class="row2" style="margin-top:.06in"><div class="idx">'
                  '<a href="#daily" style="background:#4a4540">Daily focus pages</a><a href="#notes" style="background:#8a8178">Notes</a></div>'
                  f'<div class="idx">{tlinks}</div></div>', "index", "index"))
    # hónapok + hetek
    for i in range(12):
        m, c = i + 1, COL[i]
        cells = ['<div class="hd"></div>'] + [f'<div class="hd">{d}</div>' for d in DAYS]
        for w in range(1, 6):
            cells.append(f'<a href="#m{m}w{w}" class="wk" style="background:{c}">WEEK {w}</a>')
            cells += ['<div class="d"></div>'] * 7
        P.append(page(f'<div style="display:flex;justify-content:space-between;align-items:flex-end"><div><div class="eb" style="color:{c}">Month {m} · write the month, tap a week</div>'
                      f'<h2 style="color:{c}">Month: ____________</h2></div></div><div class="cal">{"".join(cells)}</div>'
                      f'<div class="row2" style="margin-top:.1in">{box("This month, only 3 things matter", 3)}{box("Appointments & deadlines", 3)}</div>', m, f"m{m}"))
        for w in range(1, 6):
            days = "".join(f'<div class="box day"><div class="t"><span>{DAYS[k]}</span><span style="color:{c}">___</span></div>{chk(3)}</div>' for k in range(7))
            nav = (f'<a class="btn" style="background:{c}" href="#m{m}">Month {m}</a>'
                   + (f'<a class="btn" style="background:#b8afa5" href="#m{m}w{w-1}">‹ W{w-1}</a>' if w > 1 else "")
                   + (f'<a class="btn" style="background:#b8afa5" href="#m{m}w{w+1}">W{w+1} ›</a>' if w < 5 else ""))
            P.append(page(f'<div style="display:flex;justify-content:space-between;align-items:flex-end"><div><div class="eb" style="color:{c}">Month {m} · week {w}</div><h2>Week of ________</h2></div><div>{nav}</div></div>'
                          f'<div class="wkgrid">{days}<div class="box"><div class="lbl">This week\'s one big thing</div>{ln(1)}<div class="lbl" style="margin-top:4px">Reward when done</div>{ln(1)}</div></div>', m, f"m{m}w{w}"))
    # napi fókusz oldalak
    hours = "".join(f'<tr><td class="h" style="width:.55in">{h}</td><td></td></tr>' for h in ["Morning", "", "", "Midday", "", "", "Afternoon", "", "", "Evening", ""])
    for k in range(14):
        P.append(page('<div style="display:flex;justify-content:space-between;align-items:flex-end"><div><div class="eb" style="color:#6b635b">Daily focus</div><h2>Date: __________</h2></div>'
                      f'<div class="energy"><span>1</span><span>2</span><span>3</span><span>4</span><span>5</span><div class="lbl" style="margin-top:3px">Energy today</div></div></div>'
                      f'<div class="row2"><div class="box"><div class="lbl">Today, just these 3</div>{chk(3)}</div><div class="box"><div class="lbl">If I have energy left</div>{chk(3)}</div></div>'
                      f'<div class="row2" style="margin-top:.1in;flex:1"><div class="box"><div class="lbl">Time blocks</div><table class="tb">{hours}</table></div>'
                      f'<div style="display:flex;flex-direction:column;gap:.1in">{box("Don\'t forget", 4)}{box("Meals", 3)}'
                      '<div class="box"><div class="lbl">Water</div><div style="font-size:15pt;color:#b8afa5;letter-spacing:.06in">○○○○○○○○</div></div>'
                      f'{box("One small win today", 2)}</div></div>', "daily", "daily" if k == 0 else None))
    # eszközök
    P.append(page('<div class="eb" style="color:#4a4540">Tools</div><h2>Tools</h2><div class="idx">' + tlinks + '</div>', "tools", "tools"))
    P.append(page('<div class="eb" style="color:#4a4540">Tools</div><h2>Brain dump</h2><div class="row2" style="flex:1">'
                  f'<div class="box" style="display:flex;flex-direction:column"><div class="lbl">Everything in my head</div><div class="dots"></div></div>'
                  f'<div style="display:flex;flex-direction:column;gap:.1in">{box("Do today", 5)}{box("This week", 5)}{box("Someday / let go", 5)}</div></div>', "tools", "braindump"))
    steps = "".join(f'<tr><td class="h" style="width:.3in">{n}</td><td></td><td style="width:.8in"></td><td style="width:.35in"></td></tr>' for n in range(1, 11))
    P.append(page('<div class="eb" style="color:#4a4540">Tools</div><h2>Task breakdown</h2>'
                  + "".join(f'<div class="box" style="margin-bottom:.1in"><div class="lbl">Big task</div>{ln(1)}<table class="tb"><tr><td class="h">#</td><td class="h">Tiny step</td><td class="h">Minutes</td><td class="h">Done</td></tr>{steps}</table></div>' for _ in range(2)),
                  "tools", "breakdown"))
    P.append(page('<div class="eb" style="color:#4a4540">Tools</div><h2>Dopamine menu</h2><div class="row2" style="flex:1">'
                  + "".join(box(t, 7) for t in ["Starters (5 minutes)", "Mains (30 minutes +)", "Sides (while I work)", "Desserts (enjoy, with a timer)", "Specials (once in a while)", "Off the menu today"]) + '</div>', "tools", "menu"))
    P.append(page('<div class="eb" style="color:#4a4540">Tools</div><h2>Routines</h2><div class="row2" style="flex:1">'
                  + "".join(f'<div class="box"><div class="lbl">{t}</div>{chk(9)}</div>' for t in ["Morning", "Evening", "Leaving the house", "Reset (15 minutes)"]) + '</div>', "tools", "routines"))
    head = "".join(f"<td><b>{d}</b></td>" for d in range(1, 32))
    rows = "".join(f'<tr><td class="n"></td>{"<td></td>" * 31}</tr>' for _ in range(14))
    P.append(page(f'<div class="eb" style="color:#4a4540">Tools</div><h2>Habit tracker · month: _______</h2><div class="box" style="flex:1"><table class="ht"><tr><td class="n"><b>Habit</b></td>{head}</tr>{rows}</table></div>'
                  f'{box("Habits I am dropping on purpose", 2, "style=margin-top:.1in")}', "tools", "habits"))
    mood = "".join(f'<tr><td class="h" style="width:.4in">{d}</td><td></td><td></td><td></td><td></td></tr>' for d in range(1, 32))
    P.append(page('<div class="eb" style="color:#4a4540">Tools</div><h2>Mood & energy · month: _______</h2>'
                  f'<table class="tb s" style="font-size:7pt"><tr><td class="h">Day</td><td class="h">Mood (1–5)</td><td class="h">Energy (1–5)</td><td class="h">Sleep (h)</td><td class="h">Note</td></tr>{mood}</table>', "tools", "mood"))
    care = "".join(f'<tr><td class="h" style="width:.4in">{d}</td><td></td><td></td><td></td><td></td><td></td></tr>' for d in range(1, 32))
    P.append(page('<div class="eb" style="color:#4a4540">Tools</div><h2>Meds, water & sleep · month: _______</h2>'
                  f'<table class="tb s" style="font-size:7pt"><tr><td class="h">Day</td><td class="h">Morning meds</td><td class="h">Evening meds</td><td class="h">Water</td><td class="h">Bedtime</td><td class="h">Wake up</td></tr>{care}</table>'
                  '<div style="font-size:7pt;color:#8a8178;margin-top:4px">A tracking page only, not medical advice.</div>', "tools", "care"))
    P.append(page('<div class="eb" style="color:#4a4540">Tools</div><h2>Wins & rewards</h2><div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:.1in;flex:1">'
                  f'<div class="box"><div class="lbl">Wins (big and small)</div>{ln(26)}</div><div style="display:flex;flex-direction:column;gap:.1in">{box("Rewards I am working towards", 6)}'
                  '<div class="box" style="flex:1"><div class="lbl">Color a star for every win</div><div style="font-size:20pt;color:#d9d0c4;letter-spacing:.08in;line-height:1.5;word-break:break-all">☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆☆</div></div></div></div>', "tools", "wins"))
    P.append(page('<div class="eb" style="color:#4a4540">Tools</div><h2>Money check-in · month: _______</h2><div class="row2">'
                  + box("Money in", 7) + box("Bills due (and paid?)", 7) + box("Spending I want to watch", 7) + box("Subscriptions to cancel", 7) + '</div>'
                  f'{box("Saving for", 6, "style=margin-top:.1in")}', "tools", "money"))
    for k in range(8):
        P.append(page('<div class="eb" style="color:#8a8178">Notes</div><h2>Notes</h2><div class="dots"></div>', "notes", "notes" if k == 0 else None))
    P.append(page('<div style="margin-top:auto;font-size:8pt;color:#8a8178">© 2026 AureliaVenn. For personal use only. Every page selected and checked by the shop owner. Designed by our small shop, AureliaVenn, with the help of AI tools. A planning tool, not medical advice. Please do not share or resell this file.</div>'))
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
    (OUT / f"{SLUG}.html").write_text(html, encoding="utf-8"); print("pages", len(P))


if __name__ == "__main__":
    main()
