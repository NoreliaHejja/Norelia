#!/usr/bin/env python3
"""100 Days of Kindness Challenge (100th Day of School, febr.) – Kindness-minta szerinti szezonális kit, 3,99–5,99 €.
  python3 scripts/build_100_days_kindness.py → termekek/100-days-of-kindness/*.html"""
from pathlib import Path
from common import page_head, footer, cover, icon

SLUG = "100-days-of-kindness"
NAME = "100 Days of Kindness"
OUT = Path(__file__).resolve().parent.parent / "termekek" / SLUG
CSS = """
.hund{display:grid;grid-template-columns:repeat(10,1fr);gap:5px;flex:1}
.hund div{border:1.5px solid var(--line);border-radius:10px;display:flex;align-items:center;justify-content:center;font-weight:700;color:var(--sage);font-size:11pt;background:#fff}
.hund div:nth-child(10n+1),.hund div:nth-child(10n+5){background:var(--cream)}
.cards{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(5,1fr);gap:8px;flex:1}
.kc{border:1.6px dashed var(--line);border-radius:14px;padding:10px 14px;display:flex;gap:12px;align-items:center;background:#fff}
.kc .n{flex:0 0 auto;width:.5in;height:.5in;border-radius:50%;background:var(--tint);display:flex;align-items:center;justify-content:center;font-weight:800;color:var(--dark);font-size:12pt}
.kc p{margin:0;font-size:10.5pt;line-height:1.35;color:var(--dark)}
.cert{border:3px double var(--accent);border-radius:22px;flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:.4in}
.cert h1{font-size:30pt;margin:.1in 0}
"""
ACTS = [
 "Say good morning to someone new", "Hold the door open", "Share a toy or a snack", "Give a high five", "Help clean up without being asked",
 "Draw a picture for a friend", "Say thank you to a teacher", "Invite someone to play", "Use kind words all day", "Pick up 5 pieces of litter",
 "Make a card for a grandparent", "Help someone carry something", "Give 3 compliments", "Let someone go first in line", "Read a book to someone younger",
 "Water a plant", "Feed the birds", "Say sorry and mean it", "Tell a joke to make someone smile", "Help set the table",
 "Write a thank-you note", "Share your crayons", "Sit with someone new at lunch", "Make your bed", "Help a sibling with a chore",
 "Give someone a hug (if they want one)", "Learn a new friend's favorite color", "Smile at 10 people", "Say something kind about yourself", "Tidy your classroom spot",
 "Thank the bus driver", "Help your teacher pass out papers", "Draw a happy picture for a neighbor", "Put away your shoes and coat", "Listen without interrupting",
 "Cheer someone on", "Leave a kind note in a library book", "Help cook dinner", "Pick a flower picture for mom or dad", "Call or video-chat a relative",
 "Share your favorite story", "Say please and thank you all day", "Help a friend who feels sad", "Give away a toy you no longer use", "Clean up after a game",
 "Make a bookmark for someone", "Thank the lunch helpers", "Teach someone a game", "Be patient while waiting", "Tell someone why they are special",
 "Help fold the laundry", "Draw a rainbow for your class", "Ask someone how their day was", "Clean up a mess you didn't make", "Share your snack",
 "Make someone laugh", "Feed or walk a pet", "Write a kind note for the mailbox", "Help a younger child", "Give your seat to someone",
 "Say hi to the school helpers", "Hold hands to cross safely", "Help plan a family game night", "Let a friend choose the game", "Make a get-well card",
 "Pick up toys in the living room", "Tell a family member a happy memory", "Put a sticker on someone's day (ask first!)", "Help wash the dishes", "Learn to say hello in a new language",
 "Draw a picture for the doctor or nurse", "Thank a community helper", "Be a good sport", "Share a book with a friend", "Make a friendship bracelet",
 "Say something nice to a sibling", "Help bring in the groceries", "Use your inside voice", "Tidy the toy shelf", "Give someone a compliment card",
 "Help water the garden", "Wave to a neighbor", "Help a friend find something", "Write your teacher a thank-you", "Hug your pet gently",
 "Make a kind poster for the class", "Help prepare a snack", "Turn off lights you don't need", "Cheer for your team", "Say 'you can do it!'",
 "Give a happy note to your family", "Help tidy the car", "Ask someone to join your game", "Share a smile with a stranger (with a grown-up)", "Thank your family for dinner",
 "Help a classmate with a puzzle", "Tell a friend you are glad they are here", "Draw a 'thank you' for the custodian", "Plan one kind surprise", "Celebrate 100 kind days together!",
]
assert len(ACTS) == 100


def P(eyebrow, title, ic, body, foot):
    return f'<div class="page">{page_head(eyebrow, title, ic)}{body}{footer(NAME, foot)}</div>'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pg = [cover(NAME, "A kindness challenge for the 100th Day of School: 100 little kind acts, a color-in tracker and a certificate. No prep, 5 minutes a day.",
                "100th Day of School printable kit", "17 pages · US Letter + A4 · Ages 4–9 · Classroom & home", "heart")]
    pg.append(P("Start here", "How it works", "book",
                '<p class="subtitle">Print the cards and the tracker. Each day, pick one card, do the kind act, and color one number on the 100 chart. On day 100, celebrate with the certificate.</p>'
                + "".join(f'<div class="step"><div class="num">{i+1}</div><div><b>{t}</b><p>{d}</p></div></div>' for i, (t, d) in enumerate([
                    ("Cut the cards", "10 cards per page. Keep them in a jar, envelope or pocket chart."),
                    ("Pick one a day", "Kids pick a card in the morning. Swap any card that doesn't fit your day."),
                    ("Color the tracker", "Color one number for every kind act. Count on to 100 together."),
                    ("Celebrate day 100", "Fill in the certificate for each child or for the whole class."),
                    ("Use the blank cards", "Add your own kind acts, or let the kids invent them.")]))
                + '<div class="card warm" style="margin-top:auto"><h3>Classroom or home</h3><div class="mini">Start 100 school days before the big day, or run it as a 100-day family challenge any time of year.</div></div>', "How it works"))
    pg.append(P("Track it", "Our 100 Kind Acts", "star",
                '<div class="row" style="margin-bottom:8px"><div class="col"><span class="lbl">Name or class</span><div class="wline" style="height:.26in"></div></div></div>'
                + '<div class="hund">' + "".join(f"<div>{n}</div>" for n in range(1, 101)) + "</div>", "100 chart"))
    for k in range(10):
        cs = "".join(f'<div class="kc"><div class="n">{k*10+i+1}</div><p>{ACTS[k*10+i]}</p></div>' for i in range(10))
        pg.append(P(f"Cards {k*10+1}–{k*10+10}", "Kindness Cards", "heart", f'<div class="cards">{cs}</div>', f"Cards {k*10+1}–{k*10+10}"))
    blank = "".join('<div class="kc"><div class="n">★</div><p style="flex:1;border-bottom:1px solid var(--line);height:.3in"></p></div>' for _ in range(10))
    pg.append(P("Make your own", "Blank Kindness Cards", "heart", f'<div class="cards">{blank}</div>', "Blank cards"))
    pg.append(P("Class goal", "We Are 100 Days Kind!", "star",
                '<p class="subtitle">Hang it on the wall and add a sticker or a kid\'s name for every 10 kind acts.</p>'
                + '<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:10px;flex:1">' + "".join(f'<div class="card" style="display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:20pt;font-weight:800;color:var(--sage)">{n}<div class="wline" style="width:80%;height:.4in"></div></div>' for n in range(10, 101, 10)) + "</div>", "Class goal poster"))
    pg.append(P("My kindness", "My Favorite Kind Act", "heart",
                '<div class="card" style="flex:1;display:flex;align-items:center;justify-content:center;color:var(--sage)">Draw it here</div>'
                + '<div class="card warm" style="margin-top:12px"><span class="lbl">I helped / I was kind when…</span><div class="wline"></div><div class="wline"></div></div>', "Draw & write"))
    pg.append(f'<div class="page"><div class="cert">{icon("star", 70)}<div class="eyebrow">Certificate</div><h1>100 Days of Kindness</h1>'
              '<p style="font-size:13pt">This certificate is proudly given to</p><div class="wline" style="width:70%;height:.5in"></div>'
              '<p style="font-size:12pt;margin-top:.2in">for 100 kind acts that made our world a little brighter.</p>'
              '<div class="row" style="width:80%;margin-top:.4in"><div class="col"><div class="wline"></div><span class="lbl">Date</span></div><div class="col"><div class="wline"></div><span class="lbl">Signed</span></div></div></div>'
              f'{footer(NAME, "For personal & classroom use · © AureliaVenn")}</div>')
    html = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{NAME}</title><link rel="stylesheet" href="../../assets/base.css"><style>{CSS}</style></head><body>{"".join(pg)}</body></html>'
    (OUT / f"{SLUG}.html").write_text(html, encoding="utf-8"); print("pages", len(pg))


if __name__ == "__main__":
    main()
