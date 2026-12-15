#!/usr/bin/env python3
"""Két szezonális printable (2026-12-02, napi ritmus: keresett téma):
 1) New Year's Eve Countdown Bags for Kids – 12 óránkénti tasak-címke + tevékenység-kártya, szülői útmutató, „noon year's eve”.
 2) Valentine Lunch Box Notes – 30 kedves uzsonnás cetli (24 színes + 6 üres), 6/oldal.
  python3 scripts/build_nye_and_lunchbox.py → termekek/nye-countdown-bags/, termekek/valentine-lunch-box-notes/"""
from pathlib import Path
from common import page_head, icon, footer

ROOT = Path(__file__).resolve().parent.parent / "termekek"
BASE = '<link rel="stylesheet" href="../../assets/base.css">'

NYE = [("5:00", "Make a party hat", "Decorate paper hats with stickers and glitter glue."),
       ("6:00", "Pizza picnic", "Eat dinner on a blanket on the living room floor."),
       ("7:00", "Dance party", "Everyone picks one song. No sitting allowed!"),
       ("8:00", "Glow stick hunt", "Turn off the lights and find the hidden glow sticks."),
       ("9:00", "Memory jar", "Write or draw your best moment of the year."),
       ("10:00", "Wishes for next year", "Fill in a wish card and seal it for next December."),
       ("11:00", "Board game battle", "Grown-ups versus kids. Losers make popcorn."),
       ("1:00", "Bubble wrap stomp", "Stomp on bubble wrap to make your own fireworks."),
       ("2:00", "Family interview", "Ask each other the 5 questions on the card."),
       ("3:00", "Bake a treat", "Decorate cookies or cupcakes for the big night."),
       ("4:00", "Cozy pajama story", "Pajamas on, one favorite story together."),
       ("Last", "The big countdown", "Count down from 10 and pop the balloons. Happy New Year!")]
COLORS = ["#2b3a67", "#c9a227", "#7b4fa0", "#d4566b", "#1f7a8c", "#2b3a67"]


def nye():
    slug, name = "nye-countdown-bags", "New Year's Eve Countdown Bags"
    out = ROOT / slug; out.mkdir(parents=True, exist_ok=True)
    css = """:root{ --dark:#1d2547; --sage:#c9a227; --tint:#f6f1e1; --line:#e6dcb8; --accent:#c9a227; --warm:#fbf8ee; --warmline:#ece2c0; --cream:#fffdf6; }
.cv{ background:linear-gradient(180deg,#1d2547,#2b3a67); color:#fff; align-items:center; justify-content:center; text-align:center; }
.cv h1{ font-size:40pt; color:#f3d36b; margin:10px 0 6px; line-height:1.05; } .cv .tg{ font-size:13pt; max-width:5.6in; line-height:1.45; color:#e9e6f5; }
.cv .pill{ margin-top:18px; background:#c9a227; color:#1d2547; border-radius:30px; padding:10px 22px; font-weight:700; font-size:11pt; }
.grid{ display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr 1fr; flex:1; margin-bottom:.1in; border:1.5px dashed #c8bd92; }
.tag{ border:1.5px dashed #c8bd92; padding:14px 16px; display:flex; flex-direction:column; justify-content:center; text-align:center; }
.tag .t{ font-size:30pt; font-weight:800; } .tag .s{ font-size:12pt; font-weight:700; margin-top:4px; color:#1d2547; } .tag .d{ font-size:10pt; color:#555; margin-top:6px; line-height:1.35; }
.ln{ border-bottom:1.5px solid #e1d6ae; height:.34in; }"""
    pg = [f'<div class="page cv"><div>{icon("star",100,"#f3d36b",1.2)}</div><div class="eyebrow" style="color:#f3d36b">Printable · Ages 3–10 · Dec 31</div>'
          f'<h1>New Year\'s Eve<br>Countdown Bags</h1><div class="tg">12 hourly surprise bags with a fun family activity each. Perfect for a Noon Year\'s Eve with little ones or a cozy night at home.</div>'
          f'<div class="pill">9 pages · US Letter + A4</div></div>']
    pg.append(f"""<div class="page">{page_head("For grown-ups", "How to set up the countdown", "book")}
<div class="step"><div class="num">1</div><div><b>Print and cut</b><p>Print the bag tags on card stock and cut along the dashed lines. Six tags per page.</p></div></div>
<div class="step"><div class="num">2</div><div><b>Fill 12 bags</b><p>Use paper bags, envelopes or gift bags. Add the small item for each activity: hats, glow sticks, bubble wrap, a game.</p></div></div>
<div class="step"><div class="num">3</div><div><b>Choose your timing</b><p>Write a time on each tag: every hour from 12 noon to midnight, or from 9 a.m. to a "Noon Year's Eve" countdown at 12 noon for younger kids. Swap the order as you like.</p></div></div>
<div class="step"><div class="num">4</div><div><b>Open one bag each hour</b><p>Kids open the bag when the clock hits the time on the tag. The countdown keeps the evening calm and exciting.</p></div></div>
{footer(name, "How to use")}</div>""")
    for p in range(2):
        tags = "".join(f'<div class="tag"><div class="t" style="color:{COLORS[i % 6]}">Bag {i + 1}</div><div class="s">{s}</div><div class="d">{d}</div><div class="d">Open at: ______</div></div>'
                       for i, (t, s, d) in enumerate(NYE[p * 6:p * 6 + 6], p * 6))
        pg.append(f'<div class="page">{page_head("Cut along the dashed lines", f"Bag tags {p * 6 + 1}–{p * 6 + 6}", "star")}<div class="grid">{tags}</div>{footer(name, "Bag tags")}</div>')
    blank = "".join(f'<div class="tag"><div class="t" style="color:{COLORS[i % 6]}">__:__</div><div class="s">My own idea</div><div class="d"><div class="ln"></div><div class="ln"></div></div></div>' for i in range(6))
    pg.append(f'<div class="page">{page_head("Make it yours", "Blank bag tags", "heart")}<div class="grid">{blank}</div>{footer(name, "Blank tags")}</div>')
    q = ["What was your favorite day this year?", "What made you laugh the most?", "What are you proud of?", "What do you want to learn next year?", "Who do you want to say thank you to?"]
    pg.append(f'<div class="page">{page_head("2:00 activity", "Family interview card", "book")}' + "".join(f'<div style="margin-bottom:.16in"><b>{i + 1}. {x}</b><div class="ln"></div><div class="ln"></div></div>' for i, x in enumerate(q)) + f'{footer(name, "Family interview")}</div>')
    wish = "".join(f'<div class="tag" style="justify-content:flex-start;text-align:left"><div class="s">My wish for next year</div><div class="d">Name: ______________</div><div class="ln"></div><div class="ln"></div><div class="ln"></div></div>' for _ in range(6))
    pg.append(f'<div class="page">{page_head("10:00 activity", "Wish cards", "star")}<div class="grid">{wish}</div>{footer(name, "Wish cards")}</div>')
    pg.append(f'<div class="page">{page_head("9:00 activity", "Best moments of the year", "heart")}<div style="display:grid;grid-template-columns:1fr 1fr;gap:.12in;flex:1">' + "".join(f'<div class="box" style="border:1.5px solid #e1d6ae;border-radius:12px;padding:.12in"><b>{m}</b><div class="ln"></div><div class="ln"></div><div class="ln"></div></div>' for m in ["Winter", "Spring", "Summer", "Fall", "Funniest moment", "Biggest adventure"]) + f'</div>{footer(name, "Memory page")}</div>')
    pg.append(f'<div class="page">{page_head("Countdown checklist", "Supplies for the bags", "check")}' + "".join(f'<div style="font-size:12pt;margin:.08in 0">☐ {x}</div>' for x in ["12 paper bags or envelopes", "Paper party hats, stickers, glitter glue", "Pizza and a picnic blanket", "Glow sticks", "A jar, paper and pens", "A favorite board game", "Balloons for the noon countdown", "Bubble wrap", "Cookie or cupcake decorating supplies", "Pajamas and a bedtime story"]) + f'{footer(name, "For personal use only · © AureliaVenn")}</div>')
    html = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{name}</title>{BASE}<style>{css}</style></head><body>{"".join(pg)}</body></html>'
    (out / f"{slug}.html").write_text(html, encoding="utf-8"); print(slug, len(pg), "pages")


NOTES = ["You make my heart happy!", "Have a sweet day!", "I'm so proud of you!", "You are loved!", "Be kind today!", "You've got this!",
         "Love you to the moon and back!", "You make every day brighter!", "Hugs and kisses!", "You are one of a kind!", "Smile, I'm thinking of you!", "You are my sunshine!",
         "Have a berry good day!", "You're the best thing ever!", "I love you more than cookies!", "Share a smile today!", "You are brave and kind!", "XOXO, see you after school!",
         "You make me so happy!", "Happy Valentine's Day!", "You're my favorite!", "Be a good friend today!", "Love you lots!", "You light up my life!"]


def lunchbox():
    slug, name = "valentine-lunch-box-notes", "Valentine Lunch Box Notes"
    out = ROOT / slug; out.mkdir(parents=True, exist_ok=True)
    cols = ["#e8486b", "#f39ab2", "#c63a5e", "#ff7a59", "#b05cc4", "#e8486b"]
    css = """:root{ --dark:#5b2333; --sage:#e8486b; --tint:#fdebf0; --line:#f4c7d3; --accent:#f39ab2; --warm:#fff5f7; --warmline:#f7d6df; --cream:#fffafb; }
.cv{ background:linear-gradient(180deg,#fff7f9,#fde3ea); align-items:center; justify-content:center; text-align:center; }
.cv h1{ font-size:40pt; color:var(--sage); margin:10px 0 6px; line-height:1.05; } .cv .tg{ font-size:13pt; color:var(--dark); max-width:5.6in; line-height:1.4; }
.cv .pill{ margin-top:18px; background:var(--dark); color:#fff; border-radius:30px; padding:10px 22px; font-weight:600; font-size:11pt; }
.grid{ display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr 1fr; flex:1; margin-bottom:.1in; border:1.5px dashed #d9a2b2; }
.n{ border:1.5px dashed #d9a2b2; padding:14px; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
.n .m{ font-size:17pt; font-weight:800; line-height:1.2; margin-top:6px; } .n .f{ font-size:10pt; color:#777; margin-top:8px; }
.ln{ border-bottom:1.5px solid #e5bcc8; height:.3in; width:85%; }"""
    pg = [f'<div class="page cv"><div>{icon("heart",110,"#e8486b",1.2)}</div><div class="eyebrow">Printable · Lunch box · Ages 3–10</div>'
          f'<h1>Valentine<br>Lunch Box Notes</h1><div class="tg">24 sweet notes for February, one for every school day, plus 6 blank notes for your own words. Print, cut and tuck one in the lunch box.</div>'
          f'<div class="pill">7 pages · US Letter + A4</div></div>']
    pg.append(f"""<div class="page">{page_head("For grown-ups", "How to use the notes", "book")}
<div class="step"><div class="num">1</div><div><b>Print and cut</b><p>Print on card stock if you can. Six notes per page, cut along the dashed lines.</p></div></div>
<div class="step"><div class="num">2</div><div><b>One note a day</b><p>Tuck one note into the lunch box or backpack each school day in February, or all week before Valentine's Day.</p></div></div>
<div class="step"><div class="num">3</div><div><b>Add a word or two</b><p>Write your child's name or a tiny drawing in the corner. Non-readers love the hearts and stars.</p></div></div>
{footer(name, "How to use")}</div>""")
    for p in range(4):
        notes = "".join(f'<div class="n">{icon(["heart", "star", "heart"][i % 3], 46, cols[i % 6], 1.0)}<div class="m" style="color:{cols[i % 6]}">{NOTES[i]}</div><div class="f">Love, ______________</div></div>' for i in range(p * 6, p * 6 + 6))
        pg.append(f'<div class="page">{page_head("Cut along the dashed lines", f"Notes {p * 6 + 1}–{p * 6 + 6}", "heart")}<div class="grid">{notes}</div>{footer(name, "Lunch box notes")}</div>')
    blank = "".join(f'<div class="n">{icon("heart", 40, cols[i % 6], 1.0)}<div class="ln"></div><div class="ln"></div><div class="f">Love, ______________</div></div>' for i in range(6))
    pg.append(f'<div class="page">{page_head("Your own words", "Blank notes", "heart")}<div class="grid">{blank}</div>{footer(name, "For personal use only · © AureliaVenn")}</div>')
    html = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{name}</title>{BASE}<style>{css}</style></head><body>{"".join(pg)}</body></html>'
    (out / f"{slug}.html").write_text(html, encoding="utf-8"); print(slug, len(pg), "pages")


if __name__ == "__main__":
    nye(); lunchbox()
