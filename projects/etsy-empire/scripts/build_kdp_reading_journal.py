#!/usr/bin/env python3
"""KDP: Reading Journal / Book Lover's Log – OSSZEFUZES.md #5 (T2 trend). Fekete-fehér, 8.5x11, fehér háttér, ~104 oldal.
Tartalom: célok, 52 könyves év-áttekintő (gerincek kiszínezéshez), 12 havi napló, TBR + kívánságlista, sorozatkövető,
kölcsönadott könyvek, kedvenc idézetek, 70 könyvértékelő oldal, év végi összegzés. Dátum nélküli (örökzöld).
  python3 scripts/build_kdp_reading_journal.py → kdp/reading-journal/interior.pdf + meta.json
  borító: python3 scripts/make_rj_cover_art.py + kdp_cover.py (lásd KDP_FELTOLTES.md)"""
import json
import kdp_books as K

SLUG = "reading-journal"
TITLE = "Reading Journal"
SUB = "A Book Lover's Log to Track, Rate and Remember 70 Books – Reading Tracker, TBR Lists, Reviews and Favorite Quotes"
N_REVIEWS = 70

CSS = """
.hd{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #111;padding-bottom:.06in;margin-bottom:.16in}
.hd b{font-size:22pt;font-weight:800}.hd span{font-size:11pt;color:#444}
.lbl{font-size:10.5pt;font-weight:700;letter-spacing:.04em;text-transform:uppercase;margin:.1in 0 .03in}
.ln{border-bottom:1px solid #9a9a9a;height:.32in}
.f{display:flex;gap:.25in}.f>div{flex:1}
.fl{border-bottom:1px solid #9a9a9a;height:.3in;font-size:10.5pt;display:flex;align-items:flex-end;padding-bottom:2px}
.tb td,.tb th{font-size:10pt;height:.33in;padding:2px 5px}
.stars{font-size:20pt;letter-spacing:.12em}
.chk{font-size:11pt;line-height:1.7}
.sp{display:grid;grid-template-columns:repeat(13,1fr);gap:.08in;margin-top:.1in}
.sp div{border:1.5px solid #111;border-radius:4px 4px 2px 2px;height:1.45in;position:relative}
.sp div span{position:absolute;bottom:3px;left:0;right:0;text-align:center;font-size:8pt;color:#555}
.body{font-size:13pt;line-height:1.55}
"""


def lines(n):
    return "".join("<div class='ln'></div>" for _ in range(n))


def table(heads, widths, rows):
    th = "".join(f"<th style='width:{w}'>{h}</th>" for h, w in zip(heads, widths))
    tr = "".join("<tr>" + "".join("<td></td>" for _ in heads) + "</tr>" for _ in range(rows))
    return f"<table class='tb'><tr>{th}</tr>{tr}</table>"


def review(n):
    return (f"<div class='page'><div class='hd'><b>Book {n}</b><span>Started: ________ · Finished: ________</span></div>"
            "<div class='fl'>Title:</div><div class='fl'>Author:</div>"
            "<div class='f'><div><div class='fl'>Genre:</div></div><div><div class='fl'>Pages:</div></div></div>"
            "<div class='lbl' style='margin-top:.14in'>Format</div><div class='chk'>☐ Paperback &nbsp; ☐ Hardcover &nbsp; ☐ E-book &nbsp; ☐ Audiobook &nbsp; ☐ Library &nbsp; ☐ Borrowed</div>"
            "<div class='f'><div><div class='lbl'>My rating</div><div class='stars'>☆ ☆ ☆ ☆ ☆</div></div>"
            "<div><div class='lbl'>It made me feel</div><div class='chk'>☐ happy ☐ moved ☐ tense ☐ inspired ☐ bored</div></div></div>"
            "<div class='lbl'>What it was about (in my own words)</div>" + lines(4) +
            "<div class='lbl'>What I loved</div>" + lines(3) +
            "<div class='lbl'>What I didn't love</div>" + lines(2) +
            "<div class='lbl'>Favorite quote or moment</div>" + lines(2) +
            "<div class='f'><div><div class='lbl'>Would I reread it?</div><div class='chk'>☐ Yes ☐ Maybe ☐ No</div></div>"
            "<div><div class='lbl'>Recommend to</div><div class='ln'></div></div></div>"
            f"{K.foot(str(n))}</div>")


def main():
    K.CSS += CSS
    pages = [
        "<div class='page center'><h1 style='font-size:44pt'>Reading Journal</h1>"
        "<p class='sub' style='font-size:15pt;max-width:5.6in'>A book lover's log to track, rate and remember 70 books</p>"
        "<div class='box' style='width:5in;margin-top:.5in;font-size:14pt'><b>This journal belongs to:</b><div class='line'></div>"
        "<b style='display:block;margin-top:.2in'>Started on:</b><div class='line'></div></div></div>",
        "<div class='page'><h2>How to use this journal</h2><div class='body'>"
        "<p>This journal has no dates, so you can start any month of any year.</p>"
        "<p><b>Reading goals</b>: set your goals for the year and check back halfway through.<br>"
        "<b>52 books at a glance</b>: color in one spine for every book you finish.<br>"
        "<b>Monthly log</b>: one page per month for everything you read, with pages and ratings.<br>"
        "<b>TBR and wish lists</b>: never forget a recommendation again.<br>"
        "<b>Series tracker and loaned books</b>: know which volume comes next and who has your copy.<br>"
        "<b>Favorite quotes</b>: the lines you want to keep.<br>"
        "<b>70 book pages</b>: rate, review and remember each book in a few minutes.<br>"
        "<b>Year in review</b>: your best books, your stats and your goals for next year.</p>"
        "<p>Write as much or as little as you like. There is no wrong way to keep a reading journal.</p></div>"
        "<div style='margin-top:auto' class='sub'>Copyright © 2026 AureliaVenn. All rights reserved. Designed by our small shop, AureliaVenn, with the help of AI tools. "
        "No part of this book may be reproduced for resale.</div></div>",
        "<div class='page'><h2>My reading goals</h2>"
        + "".join(f"<div class='lbl'>{q}</div>{lines(n)}" for q, n in [
            ("Number of books I want to read this year", 1), ("Genres I want to try", 2), ("Authors on my must-read list", 2),
            ("Classics or big books I finally want to finish", 2), ("Reading habits I want to build (time, place, routine)", 3),
            ("Halfway check-in: how am I doing?", 3), ("End of year: did I make it?", 2)]) + "</div>",
        "<div class='page'><h2>52 books at a glance</h2><p class='sub' style='font-size:12pt'>Color in a spine and write the title along it for every book you finish.</p>"
        + "".join("<div class='sp'>" + "".join(f"<div><span>{r * 13 + c + 1}</span></div>" for c in range(13)) + "</div>" for r in range(4)) + "</div>",
    ]
    for m in range(1, 13):
        pages.append(f"<div class='page'><div class='hd'><b>Monthly log</b><span>Month: ______________ · Year: ________</span></div>"
                     + table(["Title", "Author", "Pages", "Rating", "Done"], ["38%", "28%", "11%", "13%", "10%"], 18)
                     + "<div class='lbl' style='margin-top:.18in'>Book of the month</div><div class='ln'></div>"
                     + "<div class='lbl'>Total pages this month</div><div class='ln' style='width:2in'></div></div>")
    for i in range(1, 5):
        pages.append(f"<div class='page'><div class='hd'><b>To be read</b><span>TBR list {i} of 4</span></div>"
                     + table(["☐", "Title", "Author", "Recommended by"], ["6%", "44%", "26%", "24%"], 24) + "</div>")
    for i in range(1, 3):
        pages.append(f"<div class='page'><div class='hd'><b>Book wish list</b><span>{i} of 2</span></div>"
                     + table(["Title", "Author", "Price", "Got it"], ["50%", "28%", "11%", "11%"], 24) + "</div>")
    for i in range(1, 3):
        pages.append(f"<div class='page'><div class='hd'><b>Series tracker</b><span>{i} of 2</span></div>"
                     + table(["Series", "Author", "Books in series", "Read so far", "Next up"], ["26%", "20%", "14%", "20%", "20%"], 22) + "</div>")
    pages.append("<div class='page'><div class='hd'><b>Loaned and borrowed books</b><span>Who has my copy?</span></div>"
                 + table(["Title", "Lent to / borrowed from", "Date", "Returned"], ["40%", "34%", "13%", "13%"], 24) + "</div>")
    for i in range(1, 4):
        pages.append(f"<div class='page'><div class='hd'><b>Favorite quotes</b><span>{i} of 3</span></div>"
                     + "".join(f"<div style='margin-bottom:.1in'>{lines(3)}<div style='text-align:right;font-size:10pt;color:#555'>— book &amp; page: ____________________</div></div>" for _ in range(5)) + "</div>")
    for n in range(1, N_REVIEWS + 1):
        pages.append(review(n))
    pages.append("<div class='page'><h2>My year in books</h2>"
                 + "<div class='f'>" + "".join(f"<div><div class='lbl'>{q}</div><div class='ln'></div></div>" for q in ["Books read", "Pages read", "Favorite genre"]) + "</div>"
                 + "".join(f"<div class='lbl'>{q}</div>{lines(n)}" for q, n in [
                     ("My top 5 books of the year", 5), ("The book that surprised me most", 1), ("The book I didn't finish (and why)", 2),
                     ("New favorite author", 1), ("Best quote of the year", 2), ("Reading goals for next year", 3)]) + "</div>")
    pages.append("<div class='page'><h2>Notes</h2>" + lines(24) + "</div>")
    K.paros_vege(pages)
    out = K.KDP / SLUG / "tmp" / "interior.html"; K.html(pages, out)
    np = K.render(out, K.KDP / SLUG / "interior.pdf")
    meta = {"slug": SLUG, "pages": np, "title": TITLE, "sub": SUB, "price": "8.99", "color": "#3E4A6B",
            "cover_sub": "track, rate and remember 70 books"}
    (K.KDP / SLUG / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print("reviews", N_REVIEWS, "pages", np)


if __name__ == "__main__":
    main()
