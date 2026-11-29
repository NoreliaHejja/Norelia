#!/usr/bin/env python3
"""Saját plüss amigurumi minták (2026-11-29): maci + nyuszi, zseníliafonal.
Saját tervezés (a referencia-mintákból csak a technikát vettük át: fej-test egyben, lapos zárású végtagok,
színváltásos ruha BLO-körrel; lásd horgolas/TANULSAGOK-referenciak.md). A sorok kompakt leírásból készülnek,
a szemszámot a program számolja, és minden sor prev/change mezőt kap a szemszám-kapuhoz.
  python3 scripts/build_plush_patterns.py → horgolas/mintak/plush-teddy-bear/pattern.json, plush-bunny-dress/pattern.json"""
import json
from pathlib import Path

M = Path(__file__).resolve().parent.parent / "horgolas" / "mintak"


def rows(spec, start=0):
    """spec: (címke_en, címke_de, művelet, paraméterek, megjegyzés_en, megjegyzés_de).
    Műveletek: mr(n) · incall · inc(k) = (k sc, inc) ×-ig · dec(k) = (k sc, sc2tog) · even · decall · blo · cc (színváltás + even)."""
    out, n = [], start
    for lab_en, lab_de, op, k, x_en, x_de in spec:
        prev = n
        if op == "mr":
            n = k; en, de = f"Magic ring, {k} sc into the ring.", f"Fadenring, {k} fM in den Ring."
        elif op == "incall":
            n = 2 * n; en, de = "Inc in each st around.", "In jede M 2 fM."
        elif op == "inc":
            assert n % (k + 1) == 0, (lab_en, n, k); r = n // (k + 1); n = n + r
            en = f"*Sc in the next {k} st{'s' if k > 1 else ''}, inc.* Repeat {r} times."
            de = f"*1 fM in die nächste{'n ' + str(k) if k > 1 else ''} M, 1 Zunahme.* {r}-mal wiederholen."
        elif op == "dec":
            assert n % (k + 2) == 0, (lab_en, n, k); r = n // (k + 2); n = n - r
            en = (f"*Sc in the next {k} st{'s' if k > 1 else ''}, sc2tog.* Repeat {r} times." if k else f"Sc2tog {r} times.")
            de = (f"*1 fM in die nächste{'n ' + str(k) if k > 1 else ''} M, 2 M zusammen abmaschen.* {r}-mal wiederholen." if k else f"{r}-mal 2 M zusammen abmaschen.")
        elif op == "decall":
            n = n // 2; en, de = "Sc2tog around.", "Immer 2 M zusammen abmaschen."
        elif op == "even":
            en, de = "Sc in each st around.", "1 fM in jede M."
        elif op == "blo":
            en, de = "Back loop only: sc in each st around.", "Nur ins hintere Maschenglied: 1 fM in jede M."
        elif op == "cc":
            en, de = f"Change to {k[0]}. Sc in each st around.", f"Zu {k[1]} wechseln. 1 fM in jede M."
        r = {"label_en": lab_en, "label_de": lab_de, "en": (en + (" " + x_en if x_en else "")).strip(), "de": (de + (" " + x_de if x_de else "")).strip(), "count": n}
        if op != "mr": r["prev"], r["change"] = prev, n - prev
        out.append(r)
    return out


def R(i, j=None):
    return (f"Round {i}" if j is None else f"Rounds {i}–{j}", f"Runde {i}" if j is None else f"Runden {i}–{j}")


def flat(lab_en, lab_de, k, en, de):
    """Lapos zárás: a cső laposra hajtva, k fM a két rétegen át."""
    return {"label_en": lab_en, "label_de": lab_de, "en": en, "de": de, "count": k}


def teddy():
    head = [(*R(1), "mr", 6, "", ""), (*R(2), "incall", 0, "", ""), (*R(3), "inc", 1, "", ""), (*R(4), "inc", 2, "", ""),
            (*R(5), "inc", 3, "", ""), (*R(6), "inc", 4, "", ""),
            (*R(7, 10), "even", 0, "(4 rounds) Insert the safety eyes between rounds 8 and 9, 7 sts apart.", "(4 Runden) Sicherheitsaugen zwischen Runde 8 und 9 einsetzen, 7 M Abstand."),
            (*R(11), "dec", 4, "", ""), (*R(12), "dec", 3, "", ""), (*R(13), "dec", 2, "Stuff the head firmly.", "Kopf fest ausstopfen."),
            (*R(14), "even", 0, "This is the neck.", "Das ist der Hals."),
            (*R(15), "inc", 2, "", ""), (*R(16), "inc", 3, "", ""),
            (*R(17, 21), "even", 0, "(5 rounds)", "(5 Runden)"),
            (*R(22), "dec", 3, "", ""), (*R(23), "dec", 2, "Stuff the body firmly.", "Körper fest ausstopfen."),
            (*R(24), "dec", 1, "", ""), (*R(25), "decall", 0, "Close the opening and weave in the end.", "Öffnung zusammenziehen, Faden vernähen.")]
    muzzle = [(*R(1), "mr", 6, "", ""), (*R(2), "incall", 0, "", ""), (*R(3), "inc", 1, "", ""),
              (*R(4), "even", 0, "Fasten off with a long tail.", "Langen Faden lassen.")]
    ear = [(*R(1), "mr", 6, "", ""), (*R(2), "incall", 0, "", ""), (*R(3), "even", 0, "", "")]
    ear_r = rows(ear) + [flat("Close", "Schließen", 6, "Fold flat and work 6 sc through both layers. Fasten off with a long tail.", "Flach legen und 6 fM durch beide Lagen häkeln. Langen Faden lassen.")]
    arm = [(*R(1), "mr", 6, "", ""), (*R(2), "inc", 2, "", ""), (*R(3, 8), "even", 0, "(6 rounds) Stuff only the lower half.", "(6 Runden) Nur die untere Hälfte stopfen.")]
    arm_r = rows(arm) + [flat("Close", "Schließen", 4, "Fold flat and work 4 sc through both layers. Fasten off with a long tail.", "Flach legen und 4 fM durch beide Lagen häkeln. Langen Faden lassen.")]
    leg = [(*R(1), "mr", 6, "", ""), (*R(2), "incall", 0, "", ""), (*R(3), "inc", 1, "This is the sole.", "Das ist die Sohle."),
           (*R(4), "blo", 0, "", ""), (*R(5), "even", 0, "", ""), (*R(6), "dec", 1, "", ""),
           (*R(7, 9), "even", 0, "(3 rounds) Stuff firmly.", "(3 Runden) Fest ausstopfen.")]
    leg_r = rows(leg) + [flat("Close", "Schließen", 6, "Fold flat and work 6 sc through both layers. Fasten off with a long tail.", "Flach legen und 6 fM durch beide Lagen häkeln. Langen Faden lassen.")]
    tail = [(*R(1), "mr", 6, "", ""), (*R(2), "even", 0, "Fasten off with a long tail.", "Langen Faden lassen.")]
    return {
        "slug": "plush-teddy-bear", "statusz": "kesz", "langs": ["en", "de"],
        "name_en": "Plush Teddy Bear – Crochet Pattern", "name_de": "Plüsch-Teddybär – Häkelanleitung",
        "tagline_en": "A cuddly teddy in chenille yarn: head and body in one piece, soft flat-closed arms and legs, a cream muzzle. About 3 hours.",
        "tagline_de": "Ein kuscheliger Teddy aus Chenillegarn: Kopf und Körper in einem Stück, weiche flach geschlossene Arme und Beine, eine helle Schnauze. Ca. 3 Stunden.",
        "level_en": "3/6 – Easy+", "level_de": "3/6 – Leicht+",
        "size_en": "approx. 18 cm (7 in) tall with chenille yarn and a 5 mm hook", "size_de": "ca. 18 cm hoch mit Chenillegarn und Häkelnadel 5 mm",
        "hook": "5 mm (US H/8)", "gauge_en": "Not critical. Work tightly so the stuffing doesn't show.", "gauge_de": "Nicht entscheidend. Fest häkeln, damit die Füllung nicht durchscheint.",
        "materials": [
            {"text_en": "Chenille (velvet) yarn, bulky weight: main colour about 80 g (light brown), cream about 10 g for the muzzle", "text_de": "Chenillegarn (Samtgarn), dick: Hauptfarbe ca. 80 g (hellbraun), creme ca. 10 g für die Schnauze"},
            {"text_en": "Two 12 mm safety eyes, black yarn for the nose, fibrefill, 5 mm hook, stitch marker, tapestry needle", "text_de": "Zwei 12-mm-Sicherheitsaugen, schwarzes Garn für die Nase, Füllwatte, Häkelnadel 5 mm, Maschenmarkierer, Wollnadel"}],
        "abbr": ["sc", "inc", "sc2tog", "MR", "BLO", "st"],
        "notes": [
            {"text_en": "Work in a continuous spiral and mark the first stitch of each round. Chenille stitches are hard to see: count every round.", "text_de": "In Spiralrunden häkeln und die erste Masche jeder Runde markieren. Chenillemaschen sind schwer zu sehen: jede Runde zählen."},
            {"text_en": "For children under 3, embroider the eyes instead of using safety eyes.", "text_de": "Für Kinder unter 3 Jahren die Augen aufsticken statt Sicherheitsaugen zu verwenden."}],
        "sections": [
            {"title_en": "Head and body (main colour, one piece)", "title_de": "Kopf und Körper (Hauptfarbe, ein Stück)", "rows": rows(head)},
            {"title_en": "Muzzle (cream)", "title_de": "Schnauze (creme)", "rows": rows(muzzle)},
            {"title_en": "Ear (main colour, make 2)", "title_de": "Ohr (Hauptfarbe, 2x)", "rows": ear_r},
            {"title_en": "Arm (main colour, make 2)", "title_de": "Arm (Hauptfarbe, 2x)", "rows": arm_r},
            {"title_en": "Leg (main colour, make 2)", "title_de": "Bein (Hauptfarbe, 2x)", "rows": leg_r},
            {"title_en": "Tail (main colour)", "title_de": "Schwanz (Hauptfarbe)", "rows": rows(tail)}],
        "finishing": [
            {"text_en": "Muzzle: stuff lightly and sew it centred below the eyes, over rounds 9–12 of the head. Embroider a small triangle nose on the muzzle with black yarn.", "text_de": "Schnauze: leicht ausstopfen und mittig unter den Augen auf Runde 9–12 des Kopfes nähen. Mit schwarzem Garn eine kleine dreieckige Nase aufsticken."},
            {"text_en": "Ears: sew the flat edge to rounds 4–6 of the head, about 9 sts apart.", "text_de": "Ohren: die flache Kante an Runde 4–6 des Kopfes nähen, ca. 9 M Abstand."},
            {"text_en": "Arms: sew the flat top to the sides of the body at round 15, just below the neck.", "text_de": "Arme: die flache Oberkante seitlich an Runde 15 des Körpers nähen, direkt unter dem Hals."},
            {"text_en": "Legs: sew the flat top to the front of the body at rounds 21–22, so the bear can sit.", "text_de": "Beine: die flache Oberkante vorne an Runde 21–22 des Körpers nähen, damit der Bär sitzen kann."},
            {"text_en": "Tail: sew to the back of the body at round 22. Happy hooking!", "text_de": "Schwanz: hinten an Runde 22 des Körpers nähen. Viel Spaß beim Häkeln!"}],
        "figures": [{"fn": "circle_chart", "args": {"counts": [6, 12, 18, 24, 30, 36]}, "cap_hu": "Fej 1–6. kör", "cap_en": "Head rounds 1–6 (6 increases per round)", "cap_de": "Kopf Runde 1–6 (6 Zunahmen pro Runde)"}],
        "legend": ["sc", "inc", "mr"]}


def bunny():
    body = [(*R(1), "mr", 6, "", ""), (*R(2), "incall", 0, "", ""), (*R(3), "inc", 1, "", ""), (*R(4), "inc", 2, "", ""), (*R(5), "inc", 3, "", ""),
            (*R(6, 9), "even", 0, "(4 rounds) Insert the safety eyes between rounds 7 and 8, 5 sts apart.", "(4 Runden) Sicherheitsaugen zwischen Runde 7 und 8 einsetzen, 5 M Abstand."),
            (*R(10), "dec", 3, "", ""), (*R(11), "dec", 2, "Stuff the head firmly.", "Kopf fest ausstopfen."),
            (*R(12), "even", 0, "This is the neck.", "Das ist der Hals."),
            (*R(13), "inc", 2, "", ""),
            (*R(14), "cc", ("the dress colour", "der Kleidfarbe"), "", ""),
            (*R(15), "inc", 3, "", ""), (*R(16), "even", 0, "", ""),
            (*R(17), "blo", 0, "The free front loops of round 16 are for the skirt.", "Die freien vorderen Maschenglieder von Runde 16 sind für den Rock."),
            (*R(18, 19), "even", 0, "(2 rounds)", "(2 Runden)"),
            (*R(20), "dec", 3, "", ""), (*R(21), "dec", 2, "Stuff the body firmly.", "Körper fest ausstopfen."),
            (*R(22), "dec", 1, "", ""), (*R(23), "decall", 0, "Close the opening and weave in the end.", "Öffnung zusammenziehen, Faden vernähen.")]
    skirt = [{"label_en": "Round 1", "label_de": "Runde 1", "en": "Hold the bunny upside down. Join the dress colour in a free front loop of round 16. Ch 2 (does not count as a st), 2 hdc in each front loop around. Join with a sl st.", "de": "Hasen kopfüber halten. Kleidfarbe in ein freies vorderes Maschenglied von Runde 16 anschlingen. 2 Lm (zählen nicht als M), in jedes vordere Maschenglied 2 hStb. Mit 1 Km schließen.", "count": 60},
             {"label_en": "Round 2", "label_de": "Runde 2", "en": "Ch 2, hdc in each st around. Join with a sl st. Fasten off.", "de": "2 Lm, 1 hStb in jede M. Mit 1 Km schließen. Faden abschneiden.", "count": 60, "prev": 60, "change": 0}]
    ear = [(*R(1), "mr", 6, "", ""), (*R(2), "inc", 1, "", ""), (*R(3), "inc", 2, "", ""),
           (*R(4, 9), "even", 0, "(6 rounds) Do not stuff.", "(6 Runden) Nicht stopfen."),
           (*R(10), "dec", 1, "", ""), (*R(11, 12), "even", 0, "(2 rounds)", "(2 Runden)")]
    ear_r = rows(ear) + [flat("Close", "Schließen", 4, "Fold flat and work 4 sc through both layers. Fasten off with a long tail.", "Flach legen und 4 fM durch beide Lagen häkeln. Langen Faden lassen.")]
    arm = [(*R(1), "mr", 6, "", ""), (*R(2), "inc", 2, "", ""), (*R(3, 4), "even", 0, "(2 rounds)", "(2 Runden)"),
           (*R(5), "cc", ("the dress colour (sleeve)", "der Kleidfarbe (Ärmel)"), "", ""),
           (*R(6, 9), "even", 0, "(4 rounds) Stuff only the paw.", "(4 Runden) Nur die Pfote stopfen.")]
    arm_r = rows(arm) + [flat("Close", "Schließen", 4, "Fold flat and work 4 sc through both layers. Fasten off with a long tail.", "Flach legen und 4 fM durch beide Lagen häkeln. Langen Faden lassen.")]
    leg = [(*R(1), "mr", 6, "", ""), (*R(2), "incall", 0, "", ""), (*R(3, 6), "even", 0, "(4 rounds) Stuff.", "(4 Runden) Stopfen.")]
    leg_r = rows(leg) + [flat("Close", "Schließen", 6, "Fold flat and work 6 sc through both layers. Fasten off with a long tail.", "Flach legen und 6 fM durch beide Lagen häkeln. Langen Faden lassen.")]
    tail = [(*R(1), "mr", 6, "", ""), (*R(2), "incall", 0, "", ""), (*R(3), "even", 0, "", ""), (*R(4), "decall", 0, "Stuff a little and close.", "Etwas stopfen und schließen.")]
    return {
        "slug": "plush-bunny-dress", "statusz": "kesz", "langs": ["en", "de"],
        "name_en": "Plush Bunny in a Dress – Crochet Pattern", "name_de": "Plüsch-Hase im Kleid – Häkelanleitung",
        "tagline_en": "A soft chenille bunny with long ears and a ruffled dress made by a colour change, no sewing of clothes. About 3 hours.",
        "tagline_de": "Ein weicher Chenille-Hase mit langen Ohren und Rüschenkleid durch Farbwechsel, ohne Kleidung zu nähen. Ca. 3 Stunden.",
        "level_en": "3/6 – Easy+", "level_de": "3/6 – Leicht+",
        "size_en": "approx. 24 cm (9.5 in) tall including ears, with chenille yarn and a 5 mm hook", "size_de": "ca. 24 cm hoch mit Ohren, mit Chenillegarn und Häkelnadel 5 mm",
        "hook": "5 mm (US H/8)", "gauge_en": "Not critical. Work tightly so the stuffing doesn't show.", "gauge_de": "Nicht entscheidend. Fest häkeln, damit die Füllung nicht durchscheint.",
        "materials": [
            {"text_en": "Chenille (velvet) yarn, bulky weight: main colour about 60 g (white or cream), dress colour about 40 g (pink or sage)", "text_de": "Chenillegarn (Samtgarn), dick: Hauptfarbe ca. 60 g (weiß oder creme), Kleidfarbe ca. 40 g (rosa oder salbei)"},
            {"text_en": "Two 10 mm safety eyes, pink yarn for the nose, fibrefill, 5 mm hook, stitch marker, tapestry needle", "text_de": "Zwei 10-mm-Sicherheitsaugen, rosa Garn für die Nase, Füllwatte, Häkelnadel 5 mm, Maschenmarkierer, Wollnadel"}],
        "abbr": ["ch", "sl st", "sc", "hdc", "inc", "sc2tog", "MR", "BLO", "FLO", "st"],
        "notes": [
            {"text_en": "Work in a continuous spiral and mark the first stitch of each round. Chenille stitches are hard to see: count every round.", "text_de": "In Spiralrunden häkeln und die erste Masche jeder Runde markieren. Chenillemaschen sind schwer zu sehen: jede Runde zählen."},
            {"text_en": "For children under 3, embroider the eyes instead of using safety eyes.", "text_de": "Für Kinder unter 3 Jahren die Augen aufsticken statt Sicherheitsaugen zu verwenden."}],
        "sections": [
            {"title_en": "Head and body (start in main colour, one piece)", "title_de": "Kopf und Körper (in Hauptfarbe beginnen, ein Stück)", "rows": rows(body)},
            {"title_en": "Skirt (dress colour, into the front loops of round 16)", "title_de": "Rock (Kleidfarbe, in die vorderen Maschenglieder von Runde 16)", "rows": skirt},
            {"title_en": "Ear (main colour, make 2)", "title_de": "Ohr (Hauptfarbe, 2x)", "rows": ear_r},
            {"title_en": "Arm (main colour paw, dress colour sleeve, make 2)", "title_de": "Arm (Pfote Hauptfarbe, Ärmel Kleidfarbe, 2x)", "rows": arm_r},
            {"title_en": "Leg (main colour, make 2)", "title_de": "Bein (Hauptfarbe, 2x)", "rows": leg_r},
            {"title_en": "Tail (main colour)", "title_de": "Schwanz (Hauptfarbe)", "rows": rows(tail)}],
        "finishing": [
            {"text_en": "Nose: with pink yarn, embroider a small V nose between the eyes, one round below them (round 9 of the head).", "text_de": "Nase: mit rosa Garn eine kleine V-Nase zwischen den Augen sticken, eine Runde darunter (Runde 9 des Kopfes)."},
            {"text_en": "Ears: sew the flat edge to the top of the head at rounds 3–4, about 4 sts apart, standing up.", "text_de": "Ohren: die flache Kante oben am Kopf an Runde 3–4 annähen, ca. 4 M Abstand, aufrecht."},
            {"text_en": "Arms: sew the flat top to the sides of the body at round 14, just below the neck.", "text_de": "Arme: die flache Oberkante seitlich an Runde 14 des Körpers nähen, direkt unter dem Hals."},
            {"text_en": "Legs: sew the flat top under the skirt at rounds 20–21, so the bunny can sit.", "text_de": "Beine: die flache Oberkante unter dem Rock an Runde 20–21 nähen, damit der Hase sitzen kann."},
            {"text_en": "Tail: sew to the back at round 20, under the skirt. Happy hooking!", "text_de": "Schwanz: hinten an Runde 20 unter dem Rock annähen. Viel Spaß beim Häkeln!"}],
        "figures": [{"fn": "circle_chart", "args": {"counts": [6, 12, 18, 24, 30]}, "cap_hu": "Fej 1–5. kör", "cap_en": "Head rounds 1–5 (6 increases per round)", "cap_de": "Kopf Runde 1–5 (6 Zunahmen pro Runde)"}],
        "legend": ["sc", "inc", "mr"]}


if __name__ == "__main__":
    for p in (teddy(), bunny()):
        d = M / p["slug"]; d.mkdir(parents=True, exist_ok=True)
        (d / "pattern.json").write_text(json.dumps(p, indent=1, ensure_ascii=False), encoding="utf-8")
        print("wrote", p["slug"], [(s["title_en"].split(" (")[0], [r["count"] for r in s["rows"]]) for s in p["sections"]])
