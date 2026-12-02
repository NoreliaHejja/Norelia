#!/usr/bin/env python3
"""Vicces állatfejes poháralátét-szett (SAJÁT terv, Nóra 2026-12-01; az Etsy-referencia csak irány): macska, maci, kutya, béka.
Kör alap spirálban 6→48 (≈11 cm, közepes pamut, 4 mm), ráhorgolt fülek/pofa/szemek, hímzett arc. Szemszám-kapu: rows().
  python3 scripts/build_animal_coasters.py → horgolas/mintak/animal-face-coasters/pattern.json"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_plush_patterns import rows, R, flat

M = Path(__file__).resolve().parent.parent / "horgolas" / "mintak"


def lab(i, j=None):
    return (f"Row {i}" if j is None else f"Rows {i}–{j}", f"Reihe {i}" if j is None else f"Reihen {i}–{j}")


def row(i, en, de, count, prev=None):
    r = {"label_en": lab(i)[0], "label_de": lab(i)[1], "en": en, "de": de, "count": count}
    if prev is not None: r["prev"], r["change"] = prev, count - prev
    return r


def coasters():
    base = [(*R(1), "mr", 6, "", ""), (*R(2), "incall", 0, "", ""), (*R(3), "inc", 1, "", ""), (*R(4), "inc", 2, "", ""),
            (*R(5), "inc", 3, "", ""), (*R(6), "inc", 4, "", ""), (*R(7), "inc", 5, "", ""), (*R(8), "inc", 6, "", ""),
            (*R(9), "even", 0, "Sl st into the next st and fasten off with a long tail for sewing.", "1 Km in die nächste M, langen Faden zum Annähen lassen.")]
    cat_ear = [row(1, "Ch 8. Sc in the 2nd ch from the hook and in each ch across. Turn.", "8 Lm. 1 fM in die 2. Lm ab Nadel und in jede weitere Lm. Wenden.", 7),
               row(2, "Ch 1. Sc2tog, sc in the next 3 sts, sc2tog. Turn.", "1 Lm. 2 M zusammen abmaschen, 1 fM in die nächsten 3 M, 2 M zusammen abmaschen. Wenden.", 5, 7),
               row(3, "Ch 1. Sc2tog, sc in the next st, sc2tog. Turn.", "1 Lm. 2 M zusammen abmaschen, 1 fM in die nächste M, 2 M zusammen abmaschen. Wenden.", 3, 5),
               row(4, "Ch 1. Sc3tog. Fasten off with a long tail.", "1 Lm. 3 M zusammen abmaschen. Langen Faden lassen.", 1, 3)]
    bear_ear = rows([(*R(1), "mr", 6, "", ""), (*R(2), "incall", 0, "", ""), (*R(3), "even", 0, "", "")]) + \
        [flat("Close", "Schließen", 6, "Fold flat and work 6 sc through both layers. Fasten off with a long tail.", "Flach legen und 6 fM durch beide Lagen häkeln. Langen Faden lassen.")]
    muzzle = rows([(*R(1), "mr", 6, "", ""), (*R(2), "incall", 0, "", ""),
                   (*R(3), "even", 0, "Sl st into the next st and fasten off with a long tail.", "1 Km in die nächste M, langen Faden lassen.")])
    dog_ear = rows([(*R(1), "mr", 6, "", ""), (*R(2), "inc", 1, "", ""), (*R(3, 6), "even", 0, "(4 rounds)", "(4 Runden)")]) + \
        [flat("Close", "Schließen", 4, "Fold flat and work 4 sc through both layers. Fasten off with a long tail.", "Flach legen und 4 fM durch beide Lagen häkeln. Langen Faden lassen.")]
    frog_eye = rows([(*R(1), "mr", 6, "Use white.", "In Weiß."), (*R(2), "incall", 0, "", ""),
                     (*R(3), "cc", ("green", "Grün"), "Sl st into the next st and fasten off with a long tail.", "1 Km in die nächste M, langen Faden lassen.")])
    return {
        "slug": "animal-face-coasters", "statusz": "kesz", "langs": ["en", "de"],
        "name_en": "Funny Animal Face Coasters – Crochet Pattern", "name_de": "Lustige Tiergesicht-Untersetzer – Häkelanleitung",
        "tagline_en": "Four cheerful coasters in one pattern: cat, bear, dog and frog. A simple round base with ears, muzzles and embroidered faces. About 45 minutes each.",
        "tagline_de": "Vier fröhliche Untersetzer in einer Anleitung: Katze, Bär, Hund und Frosch. Ein einfacher runder Untersetzer mit Ohren, Schnauzen und aufgestickten Gesichtern. Ca. 45 Minuten pro Stück.",
        "level_en": "2/6 – Easy", "level_de": "2/6 – Leicht",
        "size_en": "approx. 11 cm (4.3 in) across, without ears, with worsted cotton and a 4 mm hook", "size_de": "ca. 11 cm Durchmesser ohne Ohren, mit mittelstarkem Baumwollgarn und Häkelnadel 4 mm",
        "hook": "4 mm (US G/6)", "gauge_en": "Not critical. Work tightly so the coaster lies flat.", "gauge_de": "Nicht entscheidend. Fest häkeln, damit der Untersetzer flach liegt.",
        "materials": [
            {"text_en": "Worsted cotton yarn, about 20 g per coaster: grey or orange (cat), light brown (bear), cream (dog), green (frog); small amounts of white, cream, brown and pink", "text_de": "Mittelstarkes Baumwollgarn, ca. 20 g pro Untersetzer: grau oder orange (Katze), hellbraun (Bär), creme (Hund), grün (Frosch); Reste in Weiß, Creme, Braun und Rosa"},
            {"text_en": "Black yarn or embroidery thread for the faces, 4 mm hook, tapestry needle, stitch marker", "text_de": "Schwarzes Garn oder Stickgarn für die Gesichter, Häkelnadel 4 mm, Wollnadel, Maschenmarkierer"}],
        "abbr": ["ch", "sl st", "sc", "inc", "sc2tog", "sc3tog", "MR", "st"],
        "notes": [
            {"text_en": "The base is worked in a continuous spiral: mark the first stitch of each round. The ears of the cat are worked flat in rows.", "text_de": "Der Untersetzer wird in Spiralrunden gehäkelt: die erste Masche jeder Runde markieren. Die Katzenohren werden in Reihen gehäkelt."},
            {"text_en": "Coasters are for cups, not for babies: embroider the eyes, no safety eyes or buttons.", "text_de": "Untersetzer sind für Tassen, nicht für Babys: Augen aufsticken, keine Sicherheitsaugen oder Knöpfe."}],
        "sections": [
            {"title_en": "Coaster base (make 4, one in each animal colour)", "title_de": "Untersetzer (4x, je eine Tierfarbe)", "rows": rows(base)},
            {"title_en": "Cat ear (cat colour, make 2)", "title_de": "Katzenohr (Katzenfarbe, 2x)", "rows": cat_ear},
            {"title_en": "Bear ear (light brown, make 2)", "title_de": "Bärenohr (hellbraun, 2x)", "rows": bear_ear},
            {"title_en": "Muzzle (cream, make 1 for the bear and 1 for the dog)", "title_de": "Schnauze (creme, je 1x für Bär und Hund)", "rows": muzzle},
            {"title_en": "Dog ear (brown, make 2)", "title_de": "Hundeohr (braun, 2x)", "rows": dog_ear},
            {"title_en": "Frog eye (white, then green, make 2)", "title_de": "Froschauge (weiß, dann grün, 2x)", "rows": frog_eye}],
        "finishing": [
            {"text_en": "Cat: sew the ears to the edge of the base, about 10 sts apart, so they stand up. Embroider two eyes, a small pink nose, a W-shaped mouth and three whiskers on each side.", "text_de": "Katze: die Ohren mit ca. 10 M Abstand an den Rand nähen, sodass sie hochstehen. Zwei Augen, eine kleine rosa Nase, einen W-förmigen Mund und je drei Schnurrhaare aufsticken."},
            {"text_en": "Bear: sew the ears flat to the edge, about 12 sts apart. Sew the muzzle a little below the centre and embroider a nose and mouth on it, then two eyes above.", "text_de": "Bär: die Ohren flach mit ca. 12 M Abstand an den Rand nähen. Die Schnauze etwas unterhalb der Mitte annähen, Nase und Mund aufsticken, darüber zwei Augen."},
            {"text_en": "Dog: sew the flat top of each ear to the edge, about 14 sts apart, so the ears hang down the sides. Sew on the muzzle, embroider a nose, a mouth and two eyes. Optional: a pink tongue in 3 straight stitches.", "text_de": "Hund: die flache Oberkante der Ohren mit ca. 14 M Abstand an den Rand nähen, sodass sie seitlich herunterhängen. Schnauze annähen, Nase, Mund und zwei Augen aufsticken. Optional: eine rosa Zunge aus 3 Spannstichen."},
            {"text_en": "Frog: sew the eyes onto the top edge so they stick up, about 8 sts apart. Embroider a black pupil in each eye and a wide smile across the base. Optional: two pink cheeks.", "text_de": "Frosch: die Augen mit ca. 8 M Abstand oben an den Rand nähen, sodass sie herausstehen. In jedes Auge eine schwarze Pupille sticken und ein breites Lächeln quer über den Untersetzer. Optional: zwei rosa Wangen."},
            {"text_en": "Weave in all ends. Steam lightly or press under a towel so the coasters lie flat. Happy hooking!", "text_de": "Alle Fäden vernähen. Leicht dämpfen oder unter einem Handtuch pressen, damit die Untersetzer flach liegen. Viel Spaß beim Häkeln!"}],
        "figures": [{"fn": "circle_chart", "args": {"counts": [6, 12, 18, 24, 30, 36, 42, 48]}, "cap_hu": "Alap 1–8. kör", "cap_en": "Base rounds 1–8 (6 increases per round)", "cap_de": "Untersetzer Runde 1–8 (6 Zunahmen pro Runde)"}],
        "legend": ["sc", "inc", "mr"]}


if __name__ == "__main__":
    p = coasters(); d = M / p["slug"]; d.mkdir(parents=True, exist_ok=True)
    (d / "pattern.json").write_text(json.dumps(p, indent=1, ensure_ascii=False), encoding="utf-8")
    print("wrote", p["slug"], [(s["title_en"].split(" (")[0], [r["count"] for r in s["rows"]]) for s in p["sections"]])
