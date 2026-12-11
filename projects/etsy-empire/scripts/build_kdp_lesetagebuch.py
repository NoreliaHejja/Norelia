#!/usr/bin/env python3
"""KDP: Lesetagebuch (a Reading Journal német változata) – OSSZEFUZES.md #5 DE. Fekete-fehér, 8.5x11, fehér háttér, ~104 oldal.
Tartalom: célok, 52 könyves év-áttekintő (gerincek kiszínezéshez), 12 havi napló, TBR + kívánságlista, sorozatkövető,
kölcsönadott könyvek, kedvenc idézetek, 70 könyvértékelő oldal, év végi összegzés. Dátum nélküli (örökzöld).
  python3 scripts/build_kdp_lesetagebuch.py → kdp/lesetagebuch/interior.pdf + meta.json
  borító: python3 scripts/make_rj_cover_art.py (lesetagebuch) + kdp_cover.py (lásd KDP_FELTOLTES.md)"""
import json
import kdp_books as K

SLUG = "lesetagebuch"
TITLE = "Mein Lesetagebuch"
SUB = "Für Bücherliebhaber: 70 Bücher festhalten, bewerten und nie vergessen – mit Lese-Tracker, Wunschlisten, Rezensionen und Lieblingszitaten"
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
    return (f"<div class='page'><div class='hd'><b>Buch {n}</b><span>Begonnen: ________ · Beendet: ________</span></div>"
            "<div class='fl'>Titel:</div><div class='fl'>Autor/in:</div>"
            "<div class='f'><div><div class='fl'>Genre:</div></div><div><div class='fl'>Seiten:</div></div></div>"
            "<div class='lbl' style='margin-top:.14in'>Format</div><div class='chk'>☐ Taschenbuch &nbsp; ☐ Gebunden &nbsp; ☐ E-Book &nbsp; ☐ Hörbuch &nbsp; ☐ Bücherei &nbsp; ☐ Geliehen</div>"
            "<div class='f'><div><div class='lbl'>Meine Bewertung</div><div class='stars'>☆ ☆ ☆ ☆ ☆</div></div>"
            "<div><div class='lbl'>Ich war …</div><div class='chk'>☐ froh ☐ berührt ☐ gespannt ☐ inspiriert ☐ gelangweilt</div></div></div>"
            "<div class='lbl'>Worum es geht (in meinen Worten)</div>" + lines(4) +
            "<div class='lbl'>Was mir gefallen hat</div>" + lines(3) +
            "<div class='lbl'>Was mir nicht gefallen hat</div>" + lines(2) +
            "<div class='lbl'>Lieblingszitat oder -moment</div>" + lines(2) +
            "<div class='f'><div><div class='lbl'>Nochmal lesen?</div><div class='chk'>☐ Ja ☐ Vielleicht ☐ Nein</div></div>"
            "<div><div class='lbl'>Empfehlen an</div><div class='ln'></div></div></div>"
            f"{K.foot(str(n))}</div>")


def main():
    K.CSS += CSS
    pages = [
        "<div class='page center'><h1 style='font-size:42pt'>Mein Lesetagebuch</h1>"
        "<p class='sub' style='font-size:15pt;max-width:5.6in'>Für Bücherliebhaber: 70 Bücher festhalten, bewerten und nie vergessen</p>"
        "<div class='box' style='width:5in;margin-top:.5in;font-size:14pt'><b>Dieses Lesetagebuch gehört:</b><div class='line'></div>"
        "<b style='display:block;margin-top:.2in'>Begonnen am:</b><div class='line'></div></div></div>",
        "<div class='page'><h2>So nutzt du dein Lesetagebuch</h2><div class='body'>"
        "<p>Das Lesetagebuch ist undatiert: Du kannst in jedem Monat und jedem Jahr anfangen.</p>"
        "<p><b>Leseziele</b>: Lege deine Ziele fürs Jahr fest und prüfe sie zur Jahresmitte.<br>"
        "<b>52 Bücher auf einen Blick</b>: Male für jedes gelesene Buch einen Buchrücken aus.<br>"
        "<b>Monatsübersicht</b>: eine Seite pro Monat mit Seitenzahl und Bewertung.<br>"
        "<b>Lesestapel und Wunschliste</b>: Nie wieder eine Empfehlung vergessen.<br>"
        "<b>Reihen und verliehene Bücher</b>: Welcher Band kommt als Nächstes, und wer hat dein Buch?<br>"
        "<b>Lieblingszitate</b>: Sätze, die du behalten willst.<br>"
        "<b>70 Buchseiten</b>: Jedes Buch in wenigen Minuten bewerten und festhalten.<br>"
        "<b>Jahresrückblick</b>: deine besten Bücher, deine Zahlen und deine Ziele fürs nächste Jahr.</p>"
        "<p>Schreib so viel oder so wenig, wie du magst. Es gibt kein Richtig oder Falsch.</p></div>"
        "<div style='margin-top:auto' class='sub'>Copyright © 2026 AureliaVenn. Alle Rechte vorbehalten. Gestaltet von unserem kleinen Shop AureliaVenn mit Unterstützung von KI-Werkzeugen. "
        "Kein Teil dieses Buches darf zum Weiterverkauf vervielfältigt werden.</div></div>",
        "<div class='page'><h2>Meine Leseziele</h2>"
        + "".join(f"<div class='lbl'>{q}</div>{lines(n)}" for q, n in [
            ("So viele Bücher möchte ich dieses Jahr lesen", 1), ("Genres, die ich ausprobieren will", 2), ("Autorinnen und Autoren auf meiner Liste", 2),
            ("Klassiker oder dicke Bücher, die ich endlich lesen will", 2), ("Lesegewohnheiten, die ich aufbauen will (Zeit, Ort, Ritual)", 3),
            ("Zur Jahresmitte: Wie läuft es?", 3), ("Am Jahresende: Habe ich es geschafft?", 2)]) + "</div>",
        "<div class='page'><h2>52 Bücher auf einen Blick</h2><p class='sub' style='font-size:12pt'>Male für jedes gelesene Buch einen Buchrücken aus und schreib den Titel hinein.</p>"
        + "".join("<div class='sp'>" + "".join(f"<div><span>{r * 13 + c + 1}</span></div>" for c in range(13)) + "</div>" for r in range(4)) + "</div>",
    ]
    for m in range(1, 13):
        pages.append(f"<div class='page'><div class='hd'><b>Monatsübersicht</b><span>Monat: ______________ · Jahr: ________</span></div>"
                     + table(["Titel", "Autor/in", "Seiten", "Bewertung", "Fertig"], ["38%", "28%", "11%", "13%", "10%"], 18)
                     + "<div class='lbl' style='margin-top:.18in'>Buch des Monats</div><div class='ln'></div>"
                     + "<div class='lbl'>Seiten in diesem Monat</div><div class='ln' style='width:2in'></div></div>")
    for i in range(1, 5):
        pages.append(f"<div class='page'><div class='hd'><b>Mein Lesestapel</b><span>Liste {i} von 4</span></div>"
                     + table(["☐", "Titel", "Autor/in", "Empfohlen von"], ["6%", "44%", "26%", "24%"], 24) + "</div>")
    for i in range(1, 3):
        pages.append(f"<div class='page'><div class='hd'><b>Bücher-Wunschliste</b><span>{i} von 2</span></div>"
                     + table(["Titel", "Autor/in", "Preis", "Habe ich"], ["50%", "28%", "11%", "11%"], 24) + "</div>")
    for i in range(1, 3):
        pages.append(f"<div class='page'><div class='hd'><b>Buchreihen</b><span>{i} von 2</span></div>"
                     + table(["Reihe", "Autor/in", "Bände", "Gelesen", "Als Nächstes"], ["26%", "20%", "14%", "20%", "20%"], 22) + "</div>")
    pages.append("<div class='page'><div class='hd'><b>Verliehen und ausgeliehen</b><span>Wer hat mein Buch?</span></div>"
                 + table(["Titel", "Verliehen an / geliehen von", "Datum", "Zurück"], ["40%", "34%", "13%", "13%"], 24) + "</div>")
    for i in range(1, 4):
        pages.append(f"<div class='page'><div class='hd'><b>Lieblingszitate</b><span>{i} von 3</span></div>"
                     + "".join(f"<div style='margin-bottom:.1in'>{lines(3)}<div style='text-align:right;font-size:10pt;color:#555'>— Buch &amp; Seite: ____________________</div></div>" for _ in range(5)) + "</div>")
    for n in range(1, N_REVIEWS + 1):
        pages.append(review(n))
    pages.append("<div class='page'><h2>Mein Lesejahr</h2>"
                 + "<div class='f'>" + "".join(f"<div><div class='lbl'>{q}</div><div class='ln'></div></div>" for q in ["Bücher gelesen", "Seiten gelesen", "Lieblingsgenre"]) + "</div>"
                 + "".join(f"<div class='lbl'>{q}</div>{lines(n)}" for q, n in [
                     ("Meine 5 besten Bücher des Jahres", 5), ("Das Buch, das mich am meisten überrascht hat", 1), ("Das Buch, das ich abgebrochen habe (und warum)", 2),
                     ("Neue Lieblingsautorin / neuer Lieblingsautor", 1), ("Schönstes Zitat des Jahres", 2), ("Leseziele fürs nächste Jahr", 3)]) + "</div>")
    pages.append("<div class='page'><h2>Notizen</h2>" + lines(24) + "</div>")
    K.paros_vege(pages)
    out = K.KDP / SLUG / "tmp" / "interior.html"; K.html(pages, out)
    np = K.render(out, K.KDP / SLUG / "interior.pdf")
    meta = {"slug": SLUG, "pages": np, "title": TITLE, "sub": SUB, "price": "8,99", "color": "#3E4A6B", "lang": "de",
            "cover_sub": "70 Bücher festhalten, bewerten und nie vergessen"}
    (K.KDP / SLUG / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print("reviews", N_REVIEWS, "pages", np)


if __name__ == "__main__":
    main()
