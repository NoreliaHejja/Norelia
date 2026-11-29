#!/usr/bin/env python3
"""Calm Parent Reset Planner – nyomtatható kísérő az „I Didn't Mean to Yell” könyvhöz (Gentle Life Guides, Etsy-csatorna, 2026-11-29).
Saját munkalapok (nem a könyv szövege → KDP Select rendben). → termekek/calm-parent-reset-planner/"""
from pathlib import Path
from common import page_head, icon, footer
from build_mental_load_planner import CSS as BASE

SLUG = "calm-parent-reset-planner"
NAME = "Calm Parent Reset Planner"
OUT = Path(__file__).resolve().parent.parent / "termekek" / SLUG
CSS = BASE.replace("--dark:#4a3b52; --sage:#b0607a; --tint:#f9eef2; --line:#ecd3dc;", "--dark:#2f4858; --sage:#3f7f8c; --tint:#e9f3f4; --line:#cfe2e5;").replace(
    "#fdf9fa,#f3eaf1", "#f7fbfb,#e6f1f2") + """
.cards{ display:grid; grid-template-columns:1fr 1fr; gap:14px; flex:1; margin-bottom:.12in; } .cards div{ border:2px dashed var(--sage); border-radius:14px; padding:16px; display:flex; align-items:center; justify-content:center; text-align:center; font-size:15pt; color:var(--dark); font-weight:600; line-height:1.35; }
.grid30{ display:grid; grid-template-columns:repeat(6,1fr); gap:6px; } .grid30 div{ border:1.5px solid var(--line); border-radius:8px; height:.78in; padding:3px 6px; font-size:9pt; color:#888; }"""

MOMENTS = ["Getting out the door in the morning", "Bedtime that drags on", "Siblings fighting", "Turning off screens", "Leaving the park or a friend's house", "Homework", "Dinner time", "When I'm already exhausted"]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    L = lambda n: "".join('<div class="ln"></div>' for _ in range(n))
    pg = [f'<div class="page cv"><div>{icon("heart",110,"#3f7f8c",1.2)}</div><div class="eyebrow">Printable planner · For moms and dads</div>'
          f'<h1>Calm Parent<br>Reset Planner</h1><div class="tg">Notice your triggers, plan your pause, repair after a hard moment and track 30 calmer days. Worksheets for yelling less, one day at a time.</div>'
          f'<div class="pill">10 pages · US Letter + A4</div></div>']
    pg.append(f"""<div class="page">{page_head("Start here", "How to use your planner", "book")}
<p class="subtitle">Yelling usually happens when we are tired, rushed and out of ideas, not because we love our kids less. This planner helps you see your patterns and have a plan ready before the next hard moment.</p>
<div class="step"><div class="num">1</div><div><b>Watch for one week</b><p>Use the trigger tracker. No judging, just writing down when it happens and what was going on.</p></div></div>
<div class="step"><div class="num">2</div><div><b>Make your pause plan</b><p>Write down your early warning signs and three things you will do instead. Cut out the pause cards and put them where you need them.</p></div></div>
<div class="step"><div class="num">3</div><div><b>Repair every time</b><p>You will still lose it sometimes. The repair page gives you simple words to reconnect with your child afterwards.</p></div></div>
<div class="step"><div class="num">4</div><div><b>Track 30 days</b><p>Mark calm days and repair days. Progress, not perfection.</p></div></div>
{footer(NAME, "Start here")}</div>""")
    rows = "".join("<tr><td></td><td></td><td></td><td></td></tr>" for _ in range(14))
    pg.append(f'<div class="page">{page_head("Week 1", "Trigger tracker", "check")}<p class="subtitle">Write it down soon after. Patterns show up after a few days.</p>'
              f'<table class="inv"><tr><th>Day / time</th><th>What happened</th><th>How I felt (body, mood)</th><th>What I needed</th></tr>{rows}</table>{footer(NAME, "Tracker")}</div>')
    pg.append(f"""<div class="page">{page_head("Before it happens", "My pause plan", "star")}
<div class="two"><div class="box"><h3>My early warning signs</h3><div class="mini">Hot face, tight jaw, fast talking…</div>{L(4)}</div><div class="box"><h3>My hardest times of day</h3>{L(5)}</div></div>
<div class="box"><h3>When I notice the signs, I will…</h3><div class="tick"><span></span><em>1.</em></div>{L(1)}<div class="tick"><span></span><em>2.</em></div>{L(1)}<div class="tick"><span></span><em>3.</em></div>{L(1)}</div>
<div class="box"><h3>Things that fill me up (so I start the day less empty)</h3>{L(3)}</div>{footer(NAME, "Pause plan")}</div>""")
    pg.append(f'<div class="page">{page_head("Cut out", "Pause cards", "heart")}<p class="subtitle">Cut along the dashed lines. Put one on the fridge, one by the front door, one in your phone case.</p>'
              '<div class="cards"><div>I\'m getting too upset.<br>I\'m taking three slow breaths.</div><div>Lower voice.<br>Get down to eye level.</div>'
              '<div>This is a hard moment,<br>not a bad child.</div><div>I can pause now<br>and come back in two minutes.</div>'
              f'<div>What does my child need<br>right now?</div><div>Calm is something<br>I can practice.</div></div>{footer(NAME, "Pause cards")}</div>')
    pg.append(f"""<div class="page">{page_head("After a hard moment", "Repair page", "heart")}
<div class="box"><h3>Simple repair steps</h3><div class="mini">1. Calm yourself first. 2. Go to your child. 3. Name what you did. 4. Say sorry without "but". 5. Say what you will try next time. 6. Reconnect: a hug, a story, a snack together.</div></div>
<div class="box"><h3>Words you can use</h3><div class="say">"I yelled at you before. That wasn't okay, and it wasn't your fault."</div>
<div class="say">"I was frustrated, and I didn't handle it well. I'm sorry."</div><div class="say">"Next time I'll take a breath before I talk. Can we start again?"</div></div>
<div class="box"><h3>My own repair words</h3>{L(3)}</div><div class="box"><h3>What helped us reconnect</h3>{L(2)}</div>{footer(NAME, "Repair")}</div>""")
    rows = "".join(f"<tr><td>{m}</td><td></td><td></td></tr>" for m in MOMENTS)
    pg.append(f'<div class="page">{page_head("Plan ahead", "My hard moments plan", "calendar")}<p class="subtitle">For each moment: what usually goes wrong, and one small change you will try this week.</p>'
              f'<table class="inv"><tr><th>Hard moment</th><th>What usually happens</th><th>One thing I will try</th></tr>{rows}</table>{footer(NAME, "Hard moments")}</div>')
    days = "".join(f"<div>Day {d}<br>☐ calm &nbsp;☐ repaired</div>" for d in range(1, 31))
    pg.append(f'<div class="page">{page_head("One day at a time", "30-day calm tracker", "check")}<p class="subtitle">Tick "calm" for a day without yelling, "repaired" when you yelled and made it right. Both count.</p>'
              f'<div class="grid30">{days}</div>{footer(NAME, "30 days")}</div>')
    pg.append(f"""<div class="page">{page_head("Every Sunday", "Weekly check-in", "check")}
<div class="two"><div class="box"><h3>Calm moments I'm proud of</h3>{L(4)}</div><div class="box"><h3>Hard moments this week</h3>{L(4)}</div></div>
<div class="box"><h3>What helped most</h3>{L(2)}</div><div class="box"><h3>One thing I'll change next week</h3>{L(2)}</div><div class="box"><h3>Kind words to myself</h3>{L(2)}</div>{footer(NAME, "Check-in")}</div>""")
    pg.append(f"""<div class="page">{page_head("Keep going", "You are not a bad parent", "heart")}
<div class="box"><h3>Looking back after 30 days</h3>{L(4)}</div><div class="box"><h3>What my child noticed</h3>{L(3)}</div>
<div class="card warm"><h3>Please note</h3><div class="mini">This planner is a self-help tool, not therapy or medical advice. If you feel you might hurt your child or yourself, get help now: US 988 (call or text) or Childhelp 1-800-422-4453; UK Samaritans 116 123; in an emergency call your local emergency number.</div></div>
<div class="card warm" style="margin-bottom:.15in"><h3>Want the whole story?</h3><div class="mini">This planner is a companion to <b>I Didn't Mean to Yell</b> by Clara Whitfield (Gentle Life Guides), a gentle guide for parents who lose their temper and want to do better. Available on Amazon.</div></div>
{footer(NAME, "For personal use only · © AureliaVenn")}</div>""")
    html = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{NAME}</title><link rel="stylesheet" href="../../assets/base.css"><style>{CSS}</style></head><body>{"".join(pg)}</body></html>'
    (OUT / f"{SLUG}.html").write_text(html, encoding="utf-8")
    print("wrote", len(pg), "pages")


if __name__ == "__main__":
    main()
