# Etsy → Amazon KDP összefűzés (Nóra, 2026-11-13)

Cél: a kész Etsy digitális termékekből eladható KDP-könyv (papír, 8.5x11, fekete-fehér), angolul ÉS németül.
Szabály: a hosszú könyv „közbenső” napjain (amikor nem készül kész könyv) 1 összefűzés/nap.

## Hogyan
- 3–4 rokon termék vagy 1 termék kibővítve → 60–110 oldal (KDP: ≤108 old. fix nyomdaköltség, ezért 100–108 old. ideális).
- Belső: fekete-fehér, FEHÉR háttér (teljes színes háttér tilos – KDP elutasítja), szél-ellenőrzés; minta: `scripts/build_kdp_bundle.py`, `scripts/kdp_books.py`, `scripts/kdp_books_de.py`; borító: `scripts/kdp_cover.py` (DE-nél meta lang de).
- Ár: 8,99–9,99 $ / €. Jogdíj ≈ 0,6 × ár − 2,84 $.
- Kimenet: `kdp/<slug>/` (interior.pdf, cover.pdf, KDP_FELTOLTES.md: cím, alcím, leírás, 7 kulcsszó, kategória, AI = Yes) → zip Nórának. Nóra tölti fel (KDP-t nem automatizálunk).

## Sor (felülről lefelé; ha elfogy: az új Etsy-termékekből, vagy a termekotletek.md T1–T4 trend-sorából)
| # | Könyv | Forrás | EN | DE |
|---|---|---|---|---|
| 1 | Large Print Word Search for Adults (100 rejtvény, nagy betű) | T1 trend + generátor | KÉSZ 2026-12-06 (`kdp/large-print-word-search/`, 120 old., 8,99 $) | KÉSZ 2026-12-13 Wortsuchrätsel in Großdruck (`kdp/wortsuche-grossdruck/`, 120 old., 8,99 €) |
| 2 | Self-Compassion Journal for Women (90 napos, a Gentle Life Guides mellé) | T3 trend + Still Lit gyakorlatai | KÉSZ 2026-12-09 (`kdp/self-compassion-journal/`, 108 old., 9,99 $) | KÉSZ 2026-12-12 Selbstmitgefühl-Tagebuch für Frauen (`kdp/selbstmitgefuehl-tagebuch/`, 108 old., 9,99 €) |
| 3 | Bold & Easy Coloring Book for Adults (50 kép) | T4 trend + linework | ELHALASZTVA 2026-12-10: 50 AI-vonalrajz kell (Higgsfield-kredit) → Nóra dönt | – |
| 4 | Cat & Dog Owner Planner (cat-enrichment-planner + ready-for-a-dog-kit bővítve) | Etsy | – | – |
| 5 | Reading Journal / Book Lover's Log | T2 trend | KÉSZ 2026-12-10 (`kdp/reading-journal/`, 100 old., 8,99 $) | KÉSZ 2026-12-11 Mein Lesetagebuch (`kdp/lesetagebuch/`, 100 old., 8,99 €) |
| 6 | következő 3–4 új Etsy-termék tematikus csomagja | Etsy | – | – |

## KDP-kapu (Nóra, 2026-11-14) – minden összefűzött könyvre is
- **Kifestő (Nóra, 2026-11-29):** minden kép a JOBB (páratlan) oldalon, üres hátoldallal; páros oldalszámmal zár (`jobb_oldalra`, `paros_vege` a `scripts/kdp_books.py`-ban).
- Trim (8.5x11) a KDP-ben pontosan ugyanaz; borító = 2×8,5 + 0,25 + oldal×0,002252 × 11,25 in (`kdp_cover.py`), pdfinfo-val ellenőrizve.
- Belív: a lap szélétől 0,25 in-en belül nincs tinta (fehér háttér, keret és kép is a margón belül); kontaktlapon + pixel-ellenőrzéssel.
- Feltöltési lap: `KDP_FELTOLTES.pdf` nagy betűvel: `python3 scripts/kdp_lap.py kdp/<slug>/KDP_FELTOLTES.md`.
