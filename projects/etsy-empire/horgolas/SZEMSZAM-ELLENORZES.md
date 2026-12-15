# Szemszám-ellenőrzés – mind a 18 minta (2026-12-02, Nóra kérésére)

Alap: a feltöltött tananyagokból tanult technikák (`TANULSAGOK-referenciak.md`: plüss fej-test egyben, laposra hajtott végtagzárás, láncra horgolt ovális, BLO-kör, színváltás) + szabványos szemszám-szabályok.

## Módszer
1. **Gépi, független számolás:** `python3 scripts/crochet_count_check.py` – a sorszövegből újraszámolja, hány szemet FOGYASZT a sor az előzőből és hányat AD KI; összeveti a megadott szemszámmal. A laposra hajtott zárásnál ellenőrzi, hogy a szemszám páros-e (2×K szem → K rp). Eredmény: **221 sor OK, 0 hiba**.
2. **Kézi számolás** a 40 egyedi szerkezetű sorra (alább), és a 22 szemszám nélküli sorra (töltés, szegély, összeállítás).
3. **Ábra ↔ szöveg:** a horgolásrajzok körszámai egyeznek a szöveggel (koszorú 30→48, fenyő 15→1, teknős 6→36, nagymama-négyzet 12→48).
4. **Méret ↔ szemsűrűség:** labda 36 rp ≈ 6,3 cm ✓, poháralátét/állatos alátét 8 szaporító kör ≈ 10–11 cm ✓, sapka S/M/L 42/48/54 fp 9 fp/10 cm-nél ≈ 47/53/60 cm ✓.

## Talált és javított hibák
| Minta | Hiba | Javítás |
|---|---|---|
| Animal Face Coasters – kutyafül | 9 szemet kellett laposra hajtani és 4 rp-vel zárni (páratlan → ferde, egy szem kimarad) | 2. kör: *2 rp, szap* ×2 → **8 szem**, zárás 4 rp ✓ (`build_animal_coasters.py`) |
| Félpálcás mosogatórongy | szöveg 26 sor, ábra 22 sor; 15 fp/10 cm-es sűrűségnél 26 sor ≈ 24–26 cm → téglalap, nem 20×20 | **22 sor** (EN/DE/HU), sűrűség kiegészítve: „15 fp és 11 sor = 10 cm”, + „állj meg, ha olyan magas, mint széles” |
| Granny Square Basket – perem | a 2-lsz sarokíveket kihagyta (15 rp/oldal) → a négyzetek találkozásánál rés | sarokívekbe is 1 rp: **17 rp/oldal, 68 rp** (EN/DE) |

## Kézzel ellenőrzött egyedi sorok (mind helyes)
- **Mézeskalács:** ovális test 10→16→22→28 (fogyaszt 10/16/22 ✓), kar/láb 8→14 ✓, fej 6→24 ✓.
- **Szív:** 3 kp + 4 ep + 1 kp + 4 ep + 3 kp = 15 ✓.
- **Hópehely:** 12 → 6 rp + 6 ív (12-t fogyaszt ✓) → ívenként 3+3 rp = 36 ✓.
- **Lapos fenyő:** törzs a 15 szemes alapláncon 6 kihagyva, 3 szem, 6 marad ✓; csillag 5 rp + 5 ág ✓.
- **Nagymama-négyzet / kosár:** 12 → 24 (4 sarok × 6) → 36 (+4×3) → 48 (+4×6) ✓.
- **Kerek kosár:** 60; fül-kör 10+10+20+10+10 = 60 ✓, utána 10 rp/ív → 60 ✓; mohaöltés 30 rp + 30 lsz = 60 ✓.
- **Mini csizma:** 8 → 9 → 10 → 11 → 12 → 12 → 10 → 8 (minden fogyasztás/szaporítás ugyanazon a szélen) ✓; mandzsetta 8+8 = 16 ✓.
- **Koszorú:** 30 láncgyűrű → 30 → 36 → 42 → 48 ✓; masni 20 ✓.
- **Nyuszi szoknya:** 30 szabad elülső szál × 2 fp = 60 ✓.
- **Macskafül (sorokban):** 7 → 5 → 3 → 1 ✓.

## Szabály mostantól
Minden új mintánál a build előtt: `python3 scripts/crochet_count_check.py horgolas/mintak/<slug>` → 0 HIBA; a KÉZI sorokat kézzel számold és írd ide.
