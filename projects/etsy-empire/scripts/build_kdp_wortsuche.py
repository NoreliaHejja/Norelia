#!/usr/bin/env python3
"""KDP (DE): Wortsuchrätsel in Großdruck für Erwachsene – a Large Print Word Search német változata. – 100 rejtvény, 13×13 rács, 12 szó, nagy betű; irány: jobbra, lefelé, átlósan lefelé
(soha visszafelé). Fekete-fehér, 8.5x11, fehér háttér, megoldások 6/oldal. OSSZEFUZES.md #1 (T1 trend).
  python3 scripts/build_kdp_wortsuche.py  → kdp/wortsuche-grossdruck/interior.pdf + meta.json
  utána: python3 scripts/make_ws_cover_art.py + kdp_cover.py (lásd KDP_FELTOLTES.md)"""
import json, random
from pathlib import Path
import kdp_books as K

SLUG = "wortsuche-grossdruck"; N = 13
TITLE = "Wortsuchrätsel in Großdruck für Erwachsene"
DIRS = [(0, 1), (1, 0), (1, 1)]
THEMES = (Path(__file__).resolve().parent / "ws_de_themes.txt").read_text(encoding="utf-8").splitlines()
TR = lambda w: w.replace("Ä", "AE").replace("Ö", "OE").replace("Ü", "UE").replace("ß", "SS")


def make(words, seed):
    rnd = random.Random(seed)
    for _ in range(800):
        g = [[None] * N for _ in range(N)]; pos = set(); ok = True
        for w in sorted(words, key=len, reverse=True):
            for _ in range(400):
                dr, dc = rnd.choice(DIRS)
                r = rnd.randrange(N - dr * (len(w) - 1)); c = rnd.randrange(N - dc * (len(w) - 1))
                cells = [(r + dr * i, c + dc * i) for i in range(len(w))]
                if all(g[a][b] in (None, w[i]) for i, (a, b) in enumerate(cells)):
                    for i, (a, b) in enumerate(cells): g[a][b] = w[i]; pos.add((a, b))
                    break
            else:
                ok = False; break
        if ok:
            for a in range(N):
                for b in range(N):
                    if g[a][b] is None: g[a][b] = rnd.choice("ABCDEFGHIKLMNOPRSTUWZ")
            return g, pos
    raise SystemExit("nem fér el: " + " ".join(words))


def count(g, w):
    """Hányszor szerepel a szó a rácsban az engedélyezett irányokban (egyértelműség-ellenőrzés)."""
    n = 0
    for r in range(N):
        for c in range(N):
            for dr, dc in DIRS:
                if r + dr * (len(w) - 1) < N and c + dc * (len(w) - 1) < N and all(g[r + dr * i][c + dc * i] == ch for i, ch in enumerate(w)):
                    n += 1
    return n


CSS = """
.wsg{border-collapse:collapse;margin:0 auto .2in;border:3px solid #111}
.wsg td{width:.5in;height:.5in;text-align:center;vertical-align:middle;font-size:22pt;font-weight:700;border:none;padding:0;font-family:'DejaVu Sans Mono',monospace}
.wl{columns:3;font-size:15pt;line-height:1.65;font-weight:600}
.hd{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #111;margin-bottom:.22in;padding-bottom:.05in}
.hd .n{font-size:12pt;font-weight:700;letter-spacing:.08em}
.hd h2{margin:0;font-size:24pt}
.ans{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:.16in;flex:1}
.ans .t{font-size:10pt;font-weight:700;margin-bottom:3px}
.mg{border-collapse:collapse;border:1.5px solid #111}
.mg td{width:.22in;height:.2in;text-align:center;vertical-align:middle;font-size:9pt;border:none;padding:0;color:#999;font-family:'DejaVu Sans Mono',monospace}
.mg td.h{background:#d4d4d4;color:#000;font-weight:800}
"""


def main():
    themes = [(t.split(":")[0].strip(), t.split(":")[1].split()) for t in THEMES if t.strip()]
    disp = {t: ws for t, ws in themes}
    themes = [(t, [TR(w) for w in ws]) for t, ws in themes]
    assert len(themes) == 100, len(themes)
    names = [t for t, _ in themes]; assert len(set(names)) == 100
    for t, ws in themes:
        assert len(ws) == 12 and len(set(ws)) == 12 and all(len(w) <= N and w.isalpha() for w in ws), t
    K.CSS += CSS
    pages = [
        f"<div class='page center'><h1 style='font-size:38pt'>Wortsuchrätsel<br>in Großdruck</h1><p class='sub' style='font-size:15pt'>100 entspannende Rätsel mit großen, gut lesbaren Buchstaben · mit Lösungen</p>"
        "<div class='box' style='width:5in;margin-top:.5in;font-size:14pt'><b>Dieses Buch gehört:</b><div class='line'></div></div></div>",
        "<div class='page'><h2>So wird gespielt</h2><p style='font-size:15pt;line-height:1.6'>Finde jedes Wort aus der Liste im Buchstabengitter. Die Wörter stehen <b>von links nach rechts</b>, <b>von oben nach unten</b> oder <b>schräg nach unten</b>. "
        "Sie stehen nie rückwärts. Kreise jedes gefundene Wort ein und hake es in der Liste ab.</p>"
        "<p style='font-size:15pt;line-height:1.6'><b>Umlaute:</b> Ä, Ö, Ü stehen im Gitter als <b>AE, OE, UE</b>, ß als <b>SS</b> (Möwe = MOEWE).</p>"
        "<div class='box' style='font-size:14pt;line-height:1.55;margin-top:.2in'><b>Tipps</b><br>Beginne mit den längsten Wörtern. Achte auf seltene Buchstaben wie Q, X oder J. "
        "Mach ruhig eine Pause: Mit frischen Augen findest du Wörter schneller. Alle Lösungen stehen hinten im Buch.</div>"
        "<div style='margin-top:auto' class='sub'>Copyright © 2026 AureliaVenn. Alle Rechte vorbehalten. Gestaltet von unserem kleinen Shop AureliaVenn mit Unterstützung von KI-Werkzeugen. "
        "Kein Teil dieses Buches darf zum Weiterverkauf vervielfältigt werden.</div></div>",
    ]
    sol = []
    for i, (theme, words) in enumerate(themes, start=1):
        g, pos = make(words, 1000 + i * 13)
        bad = [w for w in words if count(g, w) != 1]
        k = 0
        while bad:  # minden szó pontosan egyszer szerepeljen
            assert k < 200, (theme, bad)
            k += 1; g, pos = make(words, 1000 + i * 13 + k * 7919); bad = [w for w in words if count(g, w) != 1]
        sol.append((i, theme, g, pos))
        grid = "".join("<tr>" + "".join(f"<td>{ch}</td>" for ch in row) + "</tr>" for row in g)
        wl = "".join(f"<div>☐ {w.capitalize()}</div>" for w in sorted(disp[theme]))
        pages.append(f"<div class='page'><div class='hd'><h2>{theme}</h2><span class='n'>RÄTSEL {i}</span></div><table class='wsg'>{grid}</table><div class='wl'>{wl}</div>{K.foot(f'{i}')}</div>")
    for s in range(0, 100, 6):
        cells = ""
        for i, theme, g, pos in sol[s:s + 6]:
            mg = "".join("<tr>" + "".join(f"<td class='{'h' if (a, b) in pos else ''}'>{g[a][b]}</td>" for b in range(N)) + "</tr>" for a in range(N))
            cells += f"<div><div class='t'>{i}. {theme}</div><table class='mg'>{mg}</table></div>"
        pages.append(f"<div class='page'><div class='hd'><h2>Lösungen</h2><span class='n'>{s + 1}–{min(s + 6, 100)}</span></div><div class='ans'>{cells}</div></div>")
    K.paros_vege(pages)
    out = K.KDP / SLUG / "tmp" / "interior.html"; K.html(pages, out)
    n = K.render(out, K.KDP / SLUG / "interior.pdf")
    meta = {"slug": SLUG, "pages": n, "title": TITLE,
            "sub": "100 entspannende Rätsel mit großen, gut lesbaren Buchstaben für Senioren und Erwachsene – mit Lösungen",
            "price": "8,99", "color": "#2F5D7C", "lang": "de", "cover_sub": "100 entspannende Rätsel · extra große Buchstaben · mit Lösungen"}
    (K.KDP / SLUG / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print("puzzles 100, pages", n)


if __name__ == "__main__":
    main()
