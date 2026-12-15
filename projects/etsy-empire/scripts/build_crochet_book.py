#!/usr/bin/env python3
"""Horgolásminták összefűzése KDP-könyvvé (Nóra, 2026-12-03). 8.5x11, standard színes belív.
  python3 scripts/build_crochet_book.py [en|de]
Kimenet: kdp/crochet-pattern-book[-de]/interior.pdf + meta.json. Borító: scripts/kdp_cover.py.
Minden minta előtt fotóoldal (AI-illusztráció jelöléssel), előzék, tartalomjegyzék, rövidítések; oldalszámok."""
import io, json, subprocess, sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

ROOT = Path(__file__).resolve().parent.parent
M = ROOT / "horgolas" / "mintak"
LANG = (sys.argv[1] if len(sys.argv) > 1 else "en").lower()
SLUG = "crochet-pattern-book" + ("-de" if LANG == "de" else "")
OUT = ROOT / "kdp" / SLUG
sys.path.insert(0, str(ROOT / "scripts"))
from build_crochet_pattern import ABBR

T = {
 "en": dict(title="Easy Crochet Patterns", sub="18 Beginner-Friendly Projects: Cozy Amigurumi, Coasters, Baskets and Holiday Ornaments",
            sections=[("Amigurumi friends", ["amigurumi-labda", "amigurumi-csibe", "amigurumi-turtle", "plush-teddy-bear", "plush-bunny-dress"]),
                      ("Home & kitchen", ["kerek-poharalatet", "animal-face-coasters", "felpalcas-mosogatorongy", "nagymama-negyzet", "granny-square-basket", "kerek-kosar-fulekkel"]),
                      ("Holidays & gifts", ["crochet-heart-applique", "crochet-snowflake-ornament", "flat-christmas-tree-ornament", "mini-christmas-stocking", "gingerbread-man-ornament", "mini-door-wreath"]),
                      ("To wear", ["chunky-beanie"])],
            contents="Contents", before="Before you start", abbr="Abbreviations (US terms)", photo="AI-generated illustration of the finished piece, based on the pattern's scale sketch.",
            level="Level", size="Size",
            intro=["Every pattern in this book is written round by round (or row by row) with the stitch count at the end of each line, so you can check your work as you go.",
                   "The patterns use US crochet terms. The table below lists each abbreviation, what it means, and the UK term.",
                   "Charts: an X is a single crochet, a red mark is an increase, a blue mark is a decrease, and the dotted circle is the magic ring.",
                   "Gauge: for amigurumi, crochet tightly so the stuffing does not show. For coasters, baskets and the beanie, check the gauge given in the pattern.",
                   "Safety: for toys for babies and young children, embroider the eyes instead of using safety eyes, and sew all parts on securely."],
            copy=["© 2026 AureliaVenn. All rights reserved.",
                  "You may sell finished items you make from these patterns in small quantities. Please do not copy, share or resell the patterns themselves.",
                  "About this book: the patterns are our own designs. The written instructions were drafted with the help of AI tools, and every stitch count was checked row by row by us, with an independent stitch-count check. Not every pattern has been made by a test crocheter yet. The photos are AI-generated illustrations of the finished pieces, based on each pattern's scale sketch; your finished piece may look slightly different."]),
 "de": dict(title="Einfache Häkelanleitungen", sub="18 anfängerfreundliche Projekte: Amigurumi, Untersetzer, Körbe und Festtagsdeko",
            sections=[("Amigurumi-Freunde", ["amigurumi-labda", "amigurumi-csibe", "amigurumi-turtle", "plush-teddy-bear", "plush-bunny-dress"]),
                      ("Haus & Küche", ["kerek-poharalatet", "animal-face-coasters", "felpalcas-mosogatorongy", "nagymama-negyzet", "granny-square-basket", "kerek-kosar-fulekkel"]),
                      ("Feste & Geschenke", ["crochet-heart-applique", "crochet-snowflake-ornament", "flat-christmas-tree-ornament", "mini-christmas-stocking", "gingerbread-man-ornament", "mini-door-wreath"]),
                      ("Zum Anziehen", ["chunky-beanie"])],
            contents="Inhalt", before="Bevor du anfängst", abbr="Abkürzungen", photo="KI-generierte Illustration des fertigen Stücks, nach der maßstabsgetreuen Skizze der Anleitung.",
            level="Schwierigkeit", size="Größe",
            intro=["Jede Anleitung ist Runde für Runde (oder Reihe für Reihe) geschrieben, mit der Maschenzahl am Ende jeder Zeile, damit du deine Arbeit laufend prüfen kannst.",
                   "Die Anleitungen verwenden die üblichen deutschen Abkürzungen (Tabelle unten).",
                   "Häkelschrift: ein X ist eine feste Masche, rot markiert eine Zunahme, blau eine Abnahme, der gepunktete Kreis ist der Fadenring.",
                   "Maschenprobe: Amigurumi fest häkeln, damit die Füllung nicht durchscheint. Bei Untersetzern, Körben und der Mütze die angegebene Maschenprobe prüfen.",
                   "Sicherheit: Bei Spielzeug für Babys und Kleinkinder die Augen aufsticken statt Sicherheitsaugen zu verwenden und alle Teile gut annähen."],
            copy=["© 2026 AureliaVenn. Alle Rechte vorbehalten.",
                  "Fertige Stücke aus diesen Anleitungen darfst du in kleinen Mengen verkaufen. Die Anleitungen selbst bitte nicht kopieren, weitergeben oder verkaufen.",
                  "Über dieses Buch: Die Anleitungen sind unsere eigenen Entwürfe. Die Texte wurden mit Hilfe von KI-Werkzeugen erstellt, jede Maschenzahl haben wir Reihe für Reihe geprüft, zusätzlich mit einer unabhängigen Maschenzahl-Prüfung. Noch nicht jede Anleitung wurde von einer Testhäklerin nachgearbeitet. Die Fotos sind KI-generierte Illustrationen der fertigen Stücke nach der maßstabsgetreuen Skizze; dein Stück kann leicht abweichen."]),
}[LANG]

CSS = """@page{size:8.5in 11in;margin:0}body{margin:0;font-family:Inter,'DejaVu Sans',sans-serif;color:#3b2a20}
.pg{width:8.5in;height:11in;box-sizing:border-box;padding:.85in .8in;page-break-after:always;position:relative;overflow:hidden}
h1{font-size:34pt;color:#b8322a;margin:0 0 .15in}h2{font-size:20pt;color:#b8322a;margin:0 0 .2in}
.sub{font-size:14pt;color:#6b3f22;line-height:1.4}.small{font-size:9.5pt;line-height:1.55;color:#555;margin:.12in 0}
.toc div{display:flex;justify-content:space-between;border-bottom:1px dotted #ccc;padding:5px 0;font-size:10.5pt}
.toc .sec{font-weight:700;color:#b8322a;border:0;margin-top:10px;font-size:11pt}
table{border-collapse:collapse;width:100%;font-size:9.5pt}td,th{border:1px solid #e3d6cc;padding:4px 6px;text-align:left}th{background:#fbefe9}
p{font-size:10.5pt;line-height:1.55}.photo{width:100%;height:7.6in;object-fit:cover;border-radius:14px}
.cap{font-size:8.5pt;color:#888;margin-top:6px}.ph h2{margin-top:.15in}.meta{font-size:10pt;color:#6b3f22}
.div{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}.div h1{font-size:40pt}"""


def name(slug):
    p = json.loads((M / slug / "pattern.json").read_text())
    return p, p[f"name_{LANG}"].split(" – ")[0]


def photo(slug):
    k = M / slug / "kepek"
    for n in ["00-photo-1.jpg", "00-photo-flat.jpg", "00-photo-2.jpg"]:
        if (k / n).exists(): return k / n


def render(html, pdf):
    h = OUT / "_tmp.html"; h.write_text(html, encoding="utf-8")
    js = f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{h}');await p.pdf({{path:'{pdf}',width:'8.5in',height:'11in',printBackground:true}});await b.close()}})()"
    subprocess.run(["node", "-e", js], check=True); h.unlink()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pat = lambda s: M / s / f"{s}-{LANG.upper()}.pdf"
    # 1) oldalszámok kiszámítása: előzék = cím, copyright, tartalom, bevezető+rövidítések = 4 oldal
    front_n = 4; page = front_n + 1; toc = []
    for sec, slugs in T["sections"]:
        toc.append((sec, None, page)); page += 1          # szakaszelválasztó
        for s in slugs:
            toc.append((name(s)[1], s, page)); page += 1 + len(PdfReader(pat(s)).pages)   # fotóoldal + minta
    total = page - 1
    abbr_keys = ["ch", "sl st", "sc", "hdc", "dc", "tr", "inc", "sc2tog", "sc3tog", "MR", "st", "BLO", "FLO"]
    if LANG == "en":
        rows = "".join(f"<tr><td><b>{ABBR[k][0]}</b></td><td>{ABBR[k][4]}</td><td>{ABBR[k][1]}</td></tr>" for k in abbr_keys)
        abbr = f"<table><tr><th>US</th><th>Meaning</th><th>UK</th></tr>{rows}</table>"
    else:
        rows = "".join(f"<tr><td><b>{ABBR[k][2]}</b></td><td>{ABBR[k][5]}</td></tr>" for k in abbr_keys)
        abbr = f"<table><tr><th>Abk.</th><th>Bedeutung</th></tr>{rows}</table>"
    tocrows = "".join(f'<div class="sec"><span>{t}</span><span>{p}</span></div>' if s is None else f'<div><span>{t}</span><span>{p}</span></div>' for t, s, p in toc)
    front = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="pg div"><h1>{T['title']}</h1><div class="sub">{T['sub']}</div></div>
<div class="pg" style="display:flex;flex-direction:column;justify-content:flex-end">{''.join(f'<p class="small">{c}</p>' for c in T['copy'])}</div>
<div class="pg"><h2>{T['contents']}</h2><div class="toc">{tocrows}</div></div>
<div class="pg"><h2>{T['before']}</h2>{''.join(f'<p>{x}</p>' for x in T['intro'])}<h2 style="font-size:14pt;margin-top:.2in">{T['abbr']}</h2>{abbr}</div>
</body></html>"""
    render(front, OUT / "_front.pdf")
    # 2) szakaszelválasztók + fotóoldalak
    parts = []
    for sec, slugs in T["sections"]:
        parts.append(f'<div class="pg div"><h1>{sec}</h1></div>')
        for s in slugs:
            p, nm = name(s)
            parts.append(f'<div class="pg ph"><img class="photo" src="file://{photo(s)}"><div class="cap">{T["photo"]}</div><h2>{nm}</h2>'
                         f'<div class="meta">{T["level"]}: {p.get(f"level_{LANG}", "")} · {T["size"]}: {p.get(f"size_{LANG}", "")}</div></div>')
    render(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(parts)}</body></html>', OUT / "_parts.pdf")
    fr, pr = PdfReader(OUT / "_front.pdf"), PdfReader(OUT / "_parts.pdf")
    w = PdfWriter()
    for pg in fr.pages: w.add_page(pg)
    i = 0
    for sec, slugs in T["sections"]:
        w.add_page(pr.pages[i]); i += 1
        for s in slugs:
            w.add_page(pr.pages[i]); i += 1
            for pg in PdfReader(pat(s)).pages: w.add_page(pg)
    if len(w.pages) % 2: # páros oldalszám a végén
        w.add_blank_page(612, 792)
    # 3) oldalszámok (külső sarok, a lap aljától 0,4 in)
    for n, pg in enumerate(w.pages, start=1):
        if n <= front_n: continue
        buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(612, 792)); c.setFont("Helvetica", 8.5); c.setFillColor(HexColor("#8a7a70"))
        x = 612 - 0.55 * 72 if n % 2 else 0.55 * 72
        c.drawCentredString(x, 0.4 * 72, str(n)); c.save(); buf.seek(0)
        pg.merge_page(PdfReader(buf).pages[0])
    w.write(OUT / "interior.pdf")
    for x in ["_front.pdf", "_parts.pdf"]: (OUT / x).unlink()
    n = len(PdfReader(OUT / "interior.pdf").pages)
    assert n == total or n == total + 1, (n, total)
    (OUT / "meta.json").write_text(json.dumps({"pages": n, "trim": "8.5x11", "interior": "standard color", "paper_in_per_page": 0.002347, "lang": LANG}, indent=1))
    print("OK", OUT / "interior.pdf", n, "oldal")


if __name__ == "__main__":
    main()
