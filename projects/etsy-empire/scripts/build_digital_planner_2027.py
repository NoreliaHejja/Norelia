#!/usr/bin/env python3
"""2027 Digital Family Planner (GoodNotes / Notability), kattintható PDF (Nóra jóváhagyta 2026-12-01).
Álló iPad-formátum (3:4, 7.5x10 in), jobb oldali hónap-fülek minden oldalon, év → hónap → hét linkek, hétfői kezdés.
  python3 scripts/build_digital_planner_2027.py → termekek/digital-planner-2027/digital-planner-2027.html
  PDF_W=7.5in PDF_H=10in node scripts/render_pdf.js termekek/digital-planner-2027/digital-planner-2027.html"""
import calendar, datetime as dt
from pathlib import Path

SLUG = "digital-planner-2027"
OUT = Path(__file__).resolve().parent.parent / "termekek" / SLUG
Y = 2027
MON = list(calendar.month_name)[1:]
COL = ["#7C9A92", "#C98B8B", "#8FA7C4", "#9DB58A", "#C9A96E", "#B58DB0",
       "#6FA3A0", "#D39A6A", "#A3906F", "#C77D5E", "#8E8BB8", "#B5584A"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

CSS = """@page{size:7.5in 10in;margin:0}*{box-sizing:border-box}
html,body{margin:0;padding:0;font-family:'Inter','DejaVu Sans',sans-serif;color:#33302c;background:#fff}
a{color:inherit;text-decoration:none}
.page{width:7.5in;height:10in;position:relative;overflow:hidden;page-break-after:always;background:#fbf8f3}
.page:last-child{page-break-after:auto}
.main{position:absolute;left:.35in;top:.35in;right:.75in;bottom:.35in;display:flex;flex-direction:column}
.tabs{position:absolute;right:0;top:.35in;bottom:.35in;width:.5in;display:flex;flex-direction:column;gap:3px}
.tabs a{flex:1;display:flex;align-items:center;justify-content:center;border-radius:8px 0 0 8px;font-size:7.5pt;font-weight:700;color:#fff;writing-mode:vertical-rl;transform:rotate(180deg);letter-spacing:.04em}
.tabs a.on{margin-left:-6px}
h1{font-size:30pt;margin:0;font-weight:800;letter-spacing:-.01em}
h2{font-size:20pt;margin:0 0 .08in;font-weight:800}
.eb{font-size:8pt;letter-spacing:.14em;text-transform:uppercase;font-weight:700;margin-bottom:2px}
.box{background:#fff;border:1.2px solid #e4ddd2;border-radius:10px;padding:.1in .12in}
.lbl{font-size:8pt;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:#8a8178;margin-bottom:3px}
.ln{border-bottom:1px solid #e9e2d8;height:.27in}
.cal{display:grid;grid-template-columns:.42in repeat(7,1fr);gap:3px;flex:1}
.cal .hd{font-size:8pt;font-weight:700;text-align:center;color:#8a8178;padding:2px 0}
.cal .d{background:#fff;border:1px solid #e9e2d8;border-radius:6px;font-size:9pt;font-weight:700;padding:3px 5px}
.cal .x{background:transparent;border:none}
.cal .wk{display:flex;align-items:center;justify-content:center;border-radius:6px;font-size:7pt;font-weight:700;color:#fff;writing-mode:vertical-rl;transform:rotate(180deg)}
.yr{display:grid;grid-template-columns:repeat(3,1fr);gap:.1in;flex:1}
.mini{background:#fff;border:1.2px solid #e4ddd2;border-radius:10px;padding:.07in}
.mini b{display:block;font-size:10pt;margin-bottom:3px}
.mini table{width:100%;border-collapse:collapse}.mini td{font-size:6.5pt;text-align:center;padding:1px 0}
.wkgrid{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);gap:.08in;flex:1}
.day .t{font-size:9.5pt;font-weight:800;display:flex;justify-content:space-between}
.btn{display:inline-block;font-size:8pt;font-weight:700;padding:3px 9px;border-radius:20px;color:#fff;margin-right:4px}
.dots{flex:1;background-image:radial-gradient(#d9d0c4 1px,transparent 1px);background-size:.2in .2in;border-radius:10px;border:1.2px solid #e4ddd2;background-color:#fff}
.ht{width:100%;border-collapse:collapse;font-size:7pt}.ht td{border:1px solid #e9e2d8;height:.22in;text-align:center}.ht td.n{text-align:left;width:1.4in;padding-left:4px}
"""


def tabs(on=None):
    t = [f'<a href="#year" style="background:#4a4540" class="{"on" if on=="year" else ""}">2027</a>']
    for i, m in enumerate(MON):
        t.append(f'<a href="#m{i+1}" style="background:{COL[i]}" class="{"on" if on==i+1 else ""}">{m[:3].upper()}</a>')
    t.append(f'<a href="#notes" style="background:#4a4540" class="{"on" if on=="notes" else ""}">NOTES</a>')
    return '<div class="tabs">' + "".join(t) + "</div>"


def page(body, on=None, pid=None):
    return f'<div class="page"{f" id={chr(34)}{pid}{chr(34)}" if pid else ""}><div class="main">{body}</div>{tabs(on)}</div>'


def weeks():
    d = dt.date(Y, 1, 1); d -= dt.timedelta(days=d.weekday()); out = []
    while d <= dt.date(Y, 12, 31):
        out.append(d); d += dt.timedelta(days=7)
    return out


WEEKS = weeks()


def week_of(day):
    return (day - WEEKS[0]).days // 7 + 1


def main():
    OUT.mkdir(parents=True, exist_ok=True); P = []
    # cover
    P.append(f'<div class="page" id="cover" style="background:linear-gradient(160deg,#f3ece2,#e8efe9)"><div class="main" style="align-items:center;justify-content:center;text-align:center">'
             f'<div class="eb" style="color:#7C9A92">Digital planner · GoodNotes · Notability</div><h1 style="font-size:46pt">2027</h1><h1>Family Planner</h1>'
             f'<p style="font-size:11pt;color:#6b635b;max-width:4.6in;line-height:1.5">Year, months and 53 weeks, all linked. Tap a tab to jump anywhere.</p>'
             f'<a href="#start" class="btn" style="background:#7C9A92;font-size:11pt;padding:8px 22px;margin-top:.2in">Start here</a>'
             f'<div class="box" style="width:4in;margin-top:.5in;text-align:left"><div class="lbl">This planner belongs to</div><div class="ln"></div></div></div>{tabs()}</div>')
    # how to
    P.append(page('<div class="eb" style="color:#7C9A92">Start here</div><h2>How to use your digital planner</h2>'
                  '<div class="box" style="font-size:10pt;line-height:1.55"><b>1. Import</b> the PDF into GoodNotes, Notability, Noteshelf or any PDF annotation app (iPad or Android tablet).<br>'
                  '<b>2. Tap</b> the colored tabs on the right to jump to a month, the year view or your notes.<br>'
                  '<b>3. On a month page,</b> tap any date or the week strip to open that week.<br>'
                  '<b>4. On a week page,</b> tap the month button to go back.<br>'
                  '<b>5. Write</b> with your pencil. Links work in reading/view mode or with the hand/pointer tool.<br>'
                  '<b>Tip:</b> duplicate the notes page as often as you like.</div>'
                  '<div style="margin-top:.2in" class="box"><div class="lbl">Our family this year</div>' + '<div class="ln"></div>' * 6 + '</div>'
                  '<div style="margin-top:.15in" class="box"><div class="lbl">Important numbers</div>' + '<div class="ln"></div>' * 6 + '</div>', pid="start"))
    # year
    minis = []
    for i in range(12):
        rows = "".join("<tr>" + "".join(f'<td><a href="#w{week_of(dt.date(Y,i+1,d))}">{d}</a></td>' if d else "<td></td>" for d in wk) + "</tr>"
                       for wk in calendar.Calendar(0).monthdayscalendar(Y, i + 1))
        minis.append(f'<a href="#m{i+1}" class="mini" style="display:block;border-top:4px solid {COL[i]}"><b style="color:{COL[i]}">{MON[i]}</b>'
                     f'<table><tr>{"".join(f"<td><b>{x[0]}</b></td>" for x in DAYS)}</tr>{rows}</table></a>')
    P.append(page(f'<div class="eb" style="color:#4a4540">Year at a glance</div><h2>2027</h2><div class="yr">{"".join(minis)}</div>', "year", "year"))
    # goals + birthdays
    areas = ["Family", "Home", "Money", "Health", "Fun & travel", "Just for me"]
    P.append(page('<div class="eb" style="color:#C98B8B">Big picture</div><h2>Family goals for 2027</h2><div style="display:grid;grid-template-columns:1fr 1fr;gap:.1in;flex:1">'
                  + "".join(f'<div class="box"><div class="lbl">{a}</div>' + '<div class="ln"></div>' * 6 + "</div>" for a in areas) + "</div>", "year"))
    P.append(page('<div class="eb" style="color:#C9A96E">Never forget</div><h2>Birthdays & important dates</h2><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:.08in;flex:1">'
                  + "".join(f'<a href="#m{i+1}" class="box" style="display:block;border-top:4px solid {COL[i]}"><div class="lbl" style="color:{COL[i]}">{MON[i]}</div>' + '<div class="ln"></div>' * 5 + "</a>" for i in range(12)) + "</div>", "year"))
    # months
    for i in range(12):
        m, c = i + 1, COL[i]
        cells = [f'<div class="hd"></div>'] + [f'<div class="hd">{d}</div>' for d in DAYS]
        for wk in calendar.Calendar(0).monthdatescalendar(Y, m):
            w = week_of(wk[0]) if wk[0] >= WEEKS[0] else 1
            cells.append(f'<a href="#w{w}" class="wk" style="background:{c}">WEEK {w}</a>')
            for d in wk:
                cells.append(f'<a href="#w{week_of(d)}" class="d">{d.day}</a>' if d.month == m else '<div class="d x"></div>')
        P.append(page(f'<div class="eb" style="color:{c}">Month {m:02d} · tap a date to open its week</div><h2 style="color:{c}">{MON[i]} 2027</h2>'
                      f'<div class="cal">{"".join(cells)}</div>'
                      f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:.1in;margin-top:.1in"><div class="box"><div class="lbl">Top 3 this month</div>' + '<div class="ln"></div>' * 3 + '</div>'
                      '<div class="box"><div class="lbl">Appointments & school</div>' + '<div class="ln"></div>' * 3 + '</div></div>', m, f"m{m}"))
        habits = "".join(f'<tr><td class="n"></td>{"".join("<td></td>" for _ in range(calendar.monthrange(Y, m)[1]))}</tr>' for _ in range(8))
        head = "".join(f"<td><b>{d}</b></td>" for d in range(1, calendar.monthrange(Y, m)[1] + 1))
        P.append(page(f'<div class="eb" style="color:{c}">{MON[i]} · plans & habits</div><h2>{MON[i]} plans</h2>'
                      f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:.1in">'
                      + "".join(f'<div class="box"><div class="lbl">{t}</div>' + '<div class="ln"></div>' * 5 + '</div>' for t in ["Family plans", "Meals to try", "Kids & school", "Budget notes"])
                      + f'</div><div class="box" style="margin-top:.1in"><div class="lbl">Habit tracker</div><table class="ht"><tr><td class="n"><b>Habit</b></td>{head}</tr>{habits}</table></div>'
                      f'<div class="dots" style="margin-top:.1in"></div>', m))
    # weeks
    for n, start in enumerate(WEEKS, 1):
        mid = start + dt.timedelta(days=3); m = mid.month if mid.year == Y else (1 if mid.year > Y - 1 and mid.month == 1 else 1)
        c = COL[m - 1]; end = start + dt.timedelta(days=6)
        rng = f'{start.strftime("%b %-d")} – {end.strftime("%b %-d")}'
        prev = f'<a class="btn" style="background:#b8afa5" href="#w{n-1}">‹ Week {n-1}</a>' if n > 1 else ""
        nxt = f'<a class="btn" style="background:#b8afa5" href="#w{n+1}">Week {n+1} ›</a>' if n < len(WEEKS) else ""
        days = "".join(f'<div class="box day"><div class="t"><span>{DAYS[k]}</span><a href="#m{(start+dt.timedelta(days=k)).month if (start+dt.timedelta(days=k)).year==Y else 1}" style="color:{c}">{(start+dt.timedelta(days=k)).day}</a></div>' + '<div class="ln"></div>' * 3 + '</div>' for k in range(7))
        P.append(page(f'<div style="display:flex;justify-content:space-between;align-items:flex-end"><div><div class="eb" style="color:{c}">Week {n} · {rng}</div><h2>Week {n}</h2></div>'
                      f'<div><a class="btn" style="background:{c}" href="#m{m}">{MON[m-1]}</a>{prev}{nxt}</div></div>'
                      f'<div class="wkgrid">{days}<div class="box"><div class="lbl">Top 3 · to-do · meals</div>' + '<div class="ln"></div>' * 3 + '</div></div>', m, f"w{n}"))
    # notes
    for k in range(8):
        P.append(page(f'<div class="eb" style="color:#4a4540">Notes</div><h2>Notes</h2><div class="dots"></div>', "notes", "notes" if k == 0 else None))
    P.append(page('<div class="sub" style="margin-top:auto;font-size:8pt;color:#8a8178">© 2026 AureliaVenn. For personal use only. Designed by our small shop, AureliaVenn, with the help of AI tools. Please do not share or resell this file.</div>'))
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
    (OUT / f"{SLUG}.html").write_text(html, encoding="utf-8"); print("pages", len(P), "weeks", len(WEEKS))


if __name__ == "__main__":
    main()
