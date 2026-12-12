#!/usr/bin/env python3
"""Két printable (termekotletek B4 + B2), 2026-11-29:
  family-new-year-goals: újévi célok és vision board gyerekeknek és családnak (12 oldal)
  budget-planner-2027: 2027-es családi költségvetés-tervező (havi + éves, adósság, megtakarítás, ünnepi keret; 20 oldal)
  python3 scripts/build_newyear_and_budget.py [goals|budget]"""
import sys
from pathlib import Path
from common import page_head, icon, footer

ROOT = Path(__file__).resolve().parent.parent / "termekek"


def html(name, css, pages, lang="en"):
    return f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{name}</title><link rel="stylesheet" href="../../assets/base.css"><style>{css}</style></head><body>{"".join(pages)}</body></html>'


COMMON = """.ln{ border-bottom:1.5px solid var(--line); height:.32in; } .box{ border:2px solid var(--line); border-radius:12px; padding:9px 12px; background:#fff; margin-bottom:9px; } .box h3{ margin:0 0 3px; color:var(--sage); font-size:11.5pt; }
.two{ display:grid; grid-template-columns:1fr 1fr; gap:10px; } .cv{ background:linear-gradient(180deg,var(--cream),var(--tint)); align-items:center; justify-content:center; text-align:center; }
.cv h1{ font-size:40pt; color:var(--sage); margin:10px 0 6px; line-height:1.05; } .cv .tg{ font-size:13pt; color:var(--dark); max-width:5.6in; line-height:1.4; }
.cv .pill{ margin-top:18px; background:var(--dark); color:#fff; border-radius:30px; padding:10px 22px; font-weight:600; font-size:11pt; }
table.t{ width:100%; border-collapse:collapse; font-size:9.6pt; } table.t th{ background:var(--tint); color:var(--dark); } table.t td, table.t th{ border:1.2px solid var(--line); height:.29in; padding:2px 6px; text-align:left; }"""
L = lambda n: "".join('<div class="ln"></div>' for _ in range(n))
tbl = lambda heads, n, rows=None: "<table class='t'><tr>" + "".join(f"<th>{h}</th>" for h in heads) + "</tr>" + "".join("<tr>" + "".join(f"<td>{(rows[i] if rows and i < len(rows) and j == 0 else '')}</td>" for j in range(len(heads))) + "</tr>" for i in range(n)) + "</table>"


def goals():
    slug, name = "family-new-year-goals", "Family New Year Goals and Vision Board"
    css = ":root{ --dark:#2c3e64; --sage:#e0703a; --tint:#fdf0e6; --line:#f0d6c4; --accent:#e8b33a; --warm:#eef2fa; --warmline:#d5dcee; --cream:#fffaf4; }" + COMMON + """
.vb{ display:grid; grid-template-columns:repeat(3,1fr); grid-template-rows:repeat(3,1fr); gap:10px; flex:1; margin-bottom:.12in; } .vb div{ border:2px dashed var(--line); border-radius:12px; display:flex; align-items:flex-end; justify-content:center; padding:6px; font-size:9.5pt; color:#aaa; }
.vb div.c{ background:var(--tint); border-style:solid; align-items:center; font-size:16pt; color:var(--sage); font-weight:700; }
.stars{ display:grid; grid-template-columns:repeat(4,1fr); gap:8px; } .stars div{ border:2px solid var(--line); border-radius:10px; height:.8in; padding:4px 6px; font-size:9pt; color:#999; }"""
    pg = [f'<div class="page cv"><div>{icon("star",110,"#e8b33a",1.2)}</div><div class="eyebrow">Printable · Kids and families · Any year</div><h1>Our New Year<br>Goals</h1>'
          f'<div class="tg">Look back, dream big and pick a few doable goals together: a family vision board, kid-friendly goal pages and a 12-month star tracker.</div><div class="pill">11 pages · US Letter + A4</div></div>']
    pg.append(f"""<div class="page">{page_head("For grown-ups", "How to use this set", "book")}
<div class="step"><div class="num">1</div><div><b>Look back first</b><p>Start with the "My year" pages: kids love remembering the best moments. It makes the goals feel like a next step, not a test.</p></div></div>
<div class="step"><div class="num">2</div><div><b>Small and doable</b><p>One family goal and one or two personal goals each. "Read 10 minutes before bed" works better than "read more".</p></div></div>
<div class="step"><div class="num">3</div><div><b>Make it visible</b><p>Fill the vision board with drawings or magazine cut-outs and hang it where everyone sees it. Color a star each month you kept going.</p></div></div>
{footer(name, "How to use")}</div>""")
    for who in ("kids", "grown-ups"):
        pg.append(f"""<div class="page">{page_head("Looking back", f"My year ({who})", "heart")}
<div class="two"><div class="box"><h3>Best moment of the year</h3>{L(3)}</div><div class="box"><h3>Something I learned</h3>{L(3)}</div>
<div class="box"><h3>Something I'm proud of</h3>{L(3)}</div><div class="box"><h3>Something that was hard</h3>{L(3)}</div></div>
<div class="box"><h3>Draw your favorite memory</h3><div style="height:2.4in"></div></div>{footer(name, "Looking back")}</div>""")
    pg.append(f'<div class="page">{page_head("Dream big", "Our family vision board", "star")}<div class="vb"><div>places</div><div>fun</div><div>learning</div><div>kindness</div><div class="c">OUR<br>YEAR</div><div>health</div><div>home</div><div>friends</div><div>surprise!</div></div>{footer(name, "Vision board")}</div>')
    pg.append(f"""<div class="page">{page_head("Together", "Our family goal", "heart")}
<div class="box"><h3>This year, as a family, we want to…</h3>{L(2)}</div><div class="box"><h3>Why it matters to us</h3>{L(2)}</div>
<div class="box"><h3>Small steps we will take</h3>{L(4)}</div><div class="box"><h3>How we will celebrate</h3>{L(2)}</div>{footer(name, "Family goal")}</div>""")
    for k in range(1, 4):
        pg.append(f"""<div class="page">{page_head("My goal", f"Goal card {k}", "star")}
<div class="box"><h3>My name</h3>{L(1)}</div><div class="box"><h3>My goal (draw or write)</h3><div style="height:1.4in"></div>{L(1)}</div>
<div class="box"><h3>3 small steps</h3>{L(3)}</div><div class="box"><h3>Who can help me</h3>{L(1)}</div><div class="box"><h3>I will know I did it when…</h3>{L(1)}</div>{footer(name, "Goal card")}</div>""")
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    stars = "".join(f"<div>{m}<br>☆ ☆ ☆</div>" for m in months)
    pg.append(f'<div class="page">{page_head("Keep going", "12-month star tracker", "check")}<p class="subtitle">Color a star each month you worked on your goals. Three stars = a special family treat!</p><div class="stars">{stars}</div>'
              f'<div class="box" style="margin-top:12px"><h3>Our treat ideas</h3>{L(3)}</div>{footer(name, "Tracker")}</div>')
    pg.append(f"""<div class="page">{page_head("End of the year", "We did it!", "heart")}
<div class="box"><h3>Goals we reached</h3>{L(3)}</div><div class="box"><h3>What we learned trying</h3>{L(3)}</div><div class="box"><h3>Next year we want to…</h3>{L(3)}</div>
{footer(name, "For personal use only · © AureliaVenn")}</div>""")
    return slug, html(name, css, pg)


def budget():
    slug, name = "budget-planner-2027", "2027 Budget Planner"
    css = ":root{ --dark:#23423b; --sage:#2f7a68; --tint:#eaf4f1; --line:#cfe3dd; --accent:#d9a441; --warm:#f4f8f6; --warmline:#d9e6e1; --cream:#fbfdfc; }" + COMMON
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    cats = ["Rent / mortgage", "Utilities", "Groceries", "Transport", "Insurance", "Phone & internet", "Kids & school", "Health", "Subscriptions", "Eating out", "Clothes", "Gifts", "Savings", "Debt payments", "Fun money", "Other"]
    pg = [f'<div class="page cv"><div>{icon("check",110,"#2f7a68",1.2)}</div><div class="eyebrow">Printable planner · Families · 2027</div><h1>2027 Budget<br>Planner</h1>'
          f'<div class="tg">Know where your money goes, month by month: a year overview, 12 monthly budgets, savings and debt trackers, a holiday budget and a no-spend challenge.</div><div class="pill">20 pages · US Letter + A4</div></div>']
    pg.append(f"""<div class="page">{page_head("Start here", "How to use your budget planner", "book")}
<div class="step"><div class="num">1</div><div><b>Set your year</b><p>Write your money goals and fixed bills on the year overview. Fixed bills first, then the rest.</p></div></div>
<div class="step"><div class="num">2</div><div><b>Plan each month</b><p>At the start of the month, write what you expect to earn and plan each category. Give every dollar a job.</p></div></div>
<div class="step"><div class="num">3</div><div><b>Check once a week</b><p>Ten minutes on Sunday: write down what you spent and adjust. Small, regular checks beat a big panic at the end of the month.</p></div></div>
<div class="card warm" style="margin-top:auto;margin-bottom:.15in"><h3>Please note</h3><div class="mini">This planner is an organizing tool, not financial advice.</div></div>{footer(name, "Start here")}</div>""")
    pg.append(f"""<div class="page">{page_head("2027", "My money goals", "star")}
<div class="two"><div class="box"><h3>This year I want to save for</h3>{L(3)}</div><div class="box"><h3>Debts I want to pay off</h3>{L(3)}</div></div>
<div class="box"><h3>Why this matters to me</h3>{L(2)}</div>{tbl(["Fixed bill", "Amount", "Due day", "Autopay?"], 12)}{footer(name, "Goals")}</div>""")
    pg.append(f'<div class="page">{page_head("Year overview", "Income and spending by month", "calendar")}{tbl(["Month", "Income", "Spent", "Saved", "Notes"], 12, months)}{footer(name, "Year overview")}</div>')
    for m in months:
        pg.append(f"""<div class="page">{page_head("Monthly budget", m, "calendar")}<div class="two" style="margin-bottom:8px"><div class="box"><h3>Income this month</h3>{L(2)}</div><div class="box"><h3>Goal this month</h3>{L(2)}</div></div>
{tbl(["Category", "Planned", "Actual", "Difference"], 16, cats)}{footer(name, m)}</div>""")
    pg.append(f'<div class="page">{page_head("Savings", "Savings tracker", "star")}{tbl(["Date", "Goal", "Added", "Total"], 22)}{footer(name, "Savings")}</div>')
    pg.append(f'<div class="page">{page_head("Debt", "Debt payoff tracker", "check")}{tbl(["Debt", "Balance", "Rate", "Min. payment", "Paid off ✓"], 10)}<div style="height:10px"></div>{tbl(["Date", "Debt", "Payment", "New balance"], 10)}{footer(name, "Debt")}</div>')
    pg.append(f'<div class="page">{page_head("Holidays", "Holiday and gift budget", "heart")}{tbl(["Person / event", "Idea", "Budget", "Spent"], 22)}{footer(name, "Holidays")}</div>')
    days = "".join(f'<div style="border:1.5px solid var(--line);border-radius:8px;height:.55in;padding:3px 6px;font-size:9pt;color:#999">{d}</div>' for d in range(1, 31))
    pg.append(f"""<div class="page">{page_head("Challenge", "30-day no-spend challenge", "check")}<p class="subtitle">Cross out each day you only spent on essentials. What you save goes straight to your goal.</p>
<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:6px">{days}</div><div class="box" style="margin-top:10px"><h3>Saved this month</h3>{L(1)}</div>{footer(name, "For personal use only · © AureliaVenn")}</div>""")
    return slug, html(name, css, pg)


if __name__ == "__main__":
    for which in (sys.argv[1:] or ["goals", "budget"]):
        slug, h = {"goals": goals, "budget": budget}[which]()
        (ROOT / slug).mkdir(parents=True, exist_ok=True); (ROOT / slug / f"{slug}.html").write_text(h, encoding="utf-8"); print("wrote", slug)
