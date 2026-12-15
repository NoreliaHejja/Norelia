#!/usr/bin/env python3
"""Valentine's Day Kids Classroom Cards (termekotletek B5, 2026-11-30): 24 színes kártya (4/oldal) + 8 kiszínezhető + osztálylista.
  python3 scripts/build_valentine_class_cards.py → termekek/valentine-classroom-cards/"""
from pathlib import Path
from common import page_head, icon, footer

SLUG, NAME = "valentine-classroom-cards", "Valentine Classroom Cards"
OUT = Path(__file__).resolve().parent.parent / "termekek" / SLUG
MSG = ["You make our class brighter!", "So glad you're my friend!", "You're one of a kind!", "Thanks for being so kind!",
       "You make me smile!", "Friends make school fun!", "You're a great helper!", "Have a sweet Valentine's Day!",
       "You rock!", "Happy heart day, friend!", "You're super cool!", "Being your classmate is the best!",
       "You're a star!", "Thanks for sharing with me!", "You light up the room!", "Let's be friends forever!",
       "You're awesome, Valentine!", "You make every day better!", "Kind hearts are the best hearts!", "You're my favorite buddy!",
       "Thanks for playing with me!", "You're BEE-autiful inside and out!", "Sending you a big hug!", "You're so much fun!"]
COL = ["#e8486b", "#f39ab2", "#c63a5e", "#ff7a59", "#b05cc4", "#e8486b"]
ICONS = ["heart", "star", "heart", "heart", "star", "heart"]
CSS = """:root{ --dark:#5b2333; --sage:#e8486b; --tint:#fdebf0; --line:#f4c7d3; --accent:#f39ab2; --warm:#fff5f7; --warmline:#f7d6df; --cream:#fffafb; }
.cv{ background:linear-gradient(180deg,#fff7f9,#fde3ea); align-items:center; justify-content:center; text-align:center; }
.cv h1{ font-size:42pt; color:var(--sage); margin:10px 0 6px; line-height:1.05; } .cv .tg{ font-size:13pt; color:var(--dark); max-width:5.6in; line-height:1.4; }
.cv .pill{ margin-top:18px; background:var(--dark); color:#fff; border-radius:30px; padding:10px 22px; font-weight:600; font-size:11pt; }
.grid{ display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr; gap:0; flex:1; margin-bottom:.1in; border:1.5px dashed #d9a2b2; }
.card{ border:1.5px dashed #d9a2b2; padding:16px 18px; display:flex; flex-direction:column; justify-content:space-between; text-align:center; }
.card .msg{ font-size:17pt; font-weight:800; line-height:1.2; margin-top:6px; } .card .ic{ margin:4px auto; }
.card .tf{ text-align:left; font-size:11pt; color:#555; } .card .tf div{ border-bottom:1.5px solid #e5bcc8; height:.3in; margin-bottom:4px; }
.bw .msg{ color:#222 !important; } table.cl{ width:100%; border-collapse:collapse; font-size:10.5pt; } table.cl td{ border:1.2px solid var(--line); height:.25in; padding:2px 8px; }
table.cl td.c{ width:.45in; text-align:center; }"""


def card(i, msg, bw=False):
    c = "#222" if bw else COL[i % len(COL)]
    ic = icon(ICONS[i % len(ICONS)], 70, "none" if bw else c, 1.0) if not bw else icon(ICONS[i % len(ICONS)], 70, "#ffffff", 1.0)
    return f'<div class="card"><div class="ic">{ic}</div><div class="msg" style="color:{c}">{msg}</div><div class="tf">To:<div></div>From:<div></div></div></div>'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pg = [f'<div class="page cv"><div>{icon("heart",110,"#e8486b",1.2)}</div><div class="eyebrow">Printable · Classroom · Ages 3–10</div>'
          f'<h1>Valentine<br>Classroom Cards</h1><div class="tg">24 kind, ready-to-sign Valentine cards for the whole class, 8 color-your-own cards and a class list so nobody is forgotten.</div>'
          f'<div class="pill">11 pages · US Letter + A4</div></div>']
    pg.append(f"""<div class="page">{page_head("For grown-ups", "How to use these cards", "book")}
<div class="step"><div class="num">1</div><div><b>Print and cut</b><p>Print on card stock if you can. Four cards per page, cut along the dashed lines.</p></div></div>
<div class="step"><div class="num">2</div><div><b>Write the names</b><p>Use the class list page: tick each name when its card is ready, so every child gets one.</p></div></div>
<div class="step"><div class="num">3</div><div><b>Add a treat (optional)</b><p>Tape on a sticker, pencil or small treat, following your school's rules.</p></div></div>
<div class="step"><div class="num">4</div><div><b>Color your own</b><p>The black-and-white cards are for kids who love to color: a calm activity before the party.</p></div></div>
{footer(NAME, "How to use")}</div>""")
    for p in range(6):
        cards = "".join(card(p * 4 + k, MSG[p * 4 + k]) for k in range(4))
        pg.append(f'<div class="page">{page_head("Cut along the dashed lines", f"Valentine cards {p * 4 + 1}–{p * 4 + 4}", "heart")}<div class="grid">{cards}</div>{footer(NAME, "Cards")}</div>')
    for p in range(2):
        cards = "".join(card(k, MSG[[0, 2, 4, 8, 12, 16, 19, 23][p * 4 + k]], bw=True) for k in range(4))
        pg.append(f'<div class="page bw">{page_head("Color your own", f"Coloring cards {p * 4 + 1}–{p * 4 + 4}", "star")}<div class="grid">{cards}</div>{footer(NAME, "Coloring cards")}</div>')
    rows = "".join(f"<tr><td class='c'>{i}</td><td></td><td class='c'>☐</td></tr>" for i in range(1, 31))
    pg.append(f'<div class="page">{page_head("Nobody forgotten", "Class list", "check")}<table class="cl"><tr><td class="c"><b>#</b></td><td><b>Name</b></td><td class="c"><b>✓</b></td></tr>{rows}</table>{footer(NAME, "For personal and classroom use only · © AureliaVenn")}</div>')
    html = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{NAME}</title><link rel="stylesheet" href="../../assets/base.css"><style>{CSS}</style></head><body>{"".join(pg)}</body></html>'
    (OUT / f"{SLUG}.html").write_text(html, encoding="utf-8"); print("wrote", len(pg), "pages")


if __name__ == "__main__":
    main()
