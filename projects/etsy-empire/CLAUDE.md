# etsy-empire – napi digitális termékgyár (AureliaVenn bolt)

Cél: **a hét minden napján 2 új prémium termék + 1 kiegészítés, ha van értelme** (színváltozat, A4-változat vagy 3–4 termékes bundle; bundle 24+ oldallal → KDP) Emilynek (lásd `persona.md`),
Etsy-re (fő csatorna) és Amazon KDP-re (csak 24+ oldalas bundle-ök). Témák: kutya, macska, kisgyermekes családi élet.
Termék nyelve: US English. Riport Nórának: magyarul, tömören.

## Mappák és fájlok
| Mi | Hol |
|---|---|
| termékek (HTML forrás, PDF, képek, listing.json) | `termekek/<slug>/` |
| közösségi szövegek | `marketing_szovegek/<slug>_social.json` |
| ötlet-rotáció | `termekotletek.md` |
| PDF-render + túlcsordulás-ellenőrzés | `scripts/render_pdf.js` |
| listingképek (4:5) a PDF-ből | `scripts/listing_kepek.py` |
| Etsy feltöltés + élesítés (API v3, api.etsy.com) | `etsy_uploader.py` (folytatja a félbeszakadt feltöltést) |
| Etsy OAuth (PKCE, token-frissítés) | `etsy_oauth.py` – tokenek és kulcs: `~/.config/etsy/` (repón kívül!). Ha a konténer újraindul és a token elveszett: `python3 etsy_oauth.py link` → Nóra engedélyez → `code <URL>` |
| KDP csomag (kézi feltöltésre) | `amazon_kdp.py`; több termékből 24+ oldalas könyv: `scripts/build_kdp_bundle.py` → `kdp/<könyv>/` |
| Emily reel (9:16 felirat) | `scripts/reel_overlay.sh`; videókönyvtár: `marketing_szovegek/emily_videok.json` |
| posztcsomag | `social_poster.py` |

> **SZÜNET (Nóra, 2026-12-03):** az Etsy-termékgyártás áll, a napi etsy-empire ütemezett futás kikapcsolva (trig_017wWfBvVT3nTqYSv8NW4z3r). Új terméket ne készíts, amíg Nóra nem indítja újra. Fut tovább: Emily social, névre szóló rendelések, könyvgyártás.

## ÚJ IRÁNY: ENGEDÉLYEZETT ÖRÖKZÖLD „RENDSZER-TERMÉKEK” (Nóra, 2026-12-02) – FELÜLÍR MINDEN LENTI RITMUST
Ok: az Etsy 2026-10-22-i AI-szabálya (Seller Handbook „Important updates to AI use on Etsy”).
- **TILOS (Etsy, Payhip, mindenhol):** AI-val írt **minta** (horgolás, kötés, varrás), **recept**, „hogyan csináld” útmutató/e-könyv, ötletgyűjtemény mint fő termék. Horgolás- és szabásminta-gyártás **leállítva**; a meglévő mintákat és a Toddler Recipe Cards-ot inaktiválni kell. Ribblr és TPT csatorna **ELVETVE** (mindkettő tiltja az AI-tartalmat). **Kivétel (Nóra, 2026-12-03):** a meglévő 18 horgolásminta KDP-könyvként mehet (EN + DE, `scripts/build_crochet_book.py`), KDP-n AI-közlés = Igen (szöveg + képek); új minta továbbra sem készül.
- **SZABAD (ezt gyártjuk):** eszköz, nem útmutató – tervező, követőlap, munkalap, táblázat/Excel/Sheets, sablon, kitölthető PDF, dátum nélküli (örökzöld). Ár 9,99–29,99 $, cél-átlag 15 $.
- **Sor (rangsor):** 1) Családi otthonszervező rendszer 19,99 $ · 2) Dátum nélküli ADHD-barát digitális tervező 17,99 $ · 3) Háziállat egészségügyi füzet 9,99–12,99 $ (KDP papír is) · 4) Kisvállalkozói Excel-kitek (kutyasétáltatás/kisállat-felügyelet, otthoni gyerekfelügyelet, háztartási takarítás) 19,99–29,99 $ · 5) Óvodás előkészítő munkalap-csomag (teszt 9,99 $ → 19,99–24,99 $) · 6) Költségvetési táblázat 12,99 $. Napi: 2 örökzöld + 1 szezonális listing.
- **Képek:** 1. kép = valódi PDF-előnézet (nem AI-életkép). AI-életkép csak AI-közléssel; valósághű AI-ember helyett inkább kéz nélküli, asztalon fekvő lapok (Kalifornia SB 1050, 2027-01-01-től jelölés kell). Fizikai (POD) terméknél az Etsy 2027 elejétől szerkesztetlen valódi fotót kér (POD-ra eltérő szabály: ellenőrizni).
- **Feltöltés:** `etsy_uploader.py --feltolt` **--aktival NÉLKÜL** (piszkozat); Nóra élesít (robot-listing tilalom miatt). A 2026-11-10-i automatikus élesítési kivétel ezzel megszűnik.
- **Csatornák:** Etsy (fő) + **Payhip** (saját bolt, 5%, EU-áfát intézi; TikTok/Pinterest link ide) + KDP (papír változat). Ugyanazokból a fájlokból.
- **Leírás:** „Designed by AureliaVenn with the help of AI tools” + Nóra szerepe (válogat, ellenőriz, jóváhagy).

## RITMUS (Nóra, 2026-11-29) – felülírja a lenti listing-darabszámokat
- **Napi 3 új listing**, csak keresett témában: következő szezon (jan.: New Year/téli/hóember-kit · febr.: Valentin · húsvét: nyuszi), + napi 1 horgolás. Egyedi, kevéssé keresett printable nincs. Ok: 98 listing nov.-ben ≈ 22 € díj, kevés hozam (`ceg/naplo.md` 11-29).
- **Napi 5 Alura-optimalizálás** a legtöbbet megtekintett listingeken (top 50), Nóra jóváhagyta.
- **Árak:** bestseller kitek 5,99 €, csomag 9,99 € (Christmas Kindness Mega Bundle #4628243037). Cél: decemberben pozitív Etsy-egyenleg.
- **Ribblr** (horgolásminták 2. csatornája, Nóra tölti fel): csomag `bolt/ribblr/`.

## SOCIAL: TIKTOK AZ ELSŐDLEGES (Nóra, 2026-12-01)
- A social csatorna a **TikTok**: napi 2 függőleges (9:16) videó Emily-rutinban (18:30, 21:30), IG/FB Reel keresztposzttal. A Pinterest háttércsatorna, napi 1 pin. Karácsony után 2027-es tervezők, dec. 16-tól Valentin.
- Minden új termékvideó 9:16-ban is készüljön (vagy ffmpeg-gel 1:1-ből elmosott háttérrel).

## ÉLETTEL TELI KÉPEK + VIDEÓ (Nóra, 2026-11-29) – felülírja a 2026-11-22-es „csak a termék, tiszta háttér” borítószabályt
- „Most minden termék egysíkú lett.” → Minden új és minden fogyó/hirdetett termékhez: **2 életképes AI-fotó** (Higgsfield nano_banana_2, a termék saját képe image_references-ként: gyerekek/család/osztály használja a kinyomtatott lapokat, meleg, szezonális hangulat) **+ 1 rövid videó** (seedance_2_5, omni_reference, start_image = a legjobb életkép, 6 s, 720p, hang nélkül, 1:1; ≈ 42 kredit). A Higgsfield-kreditek erre valók.
- Elhelyezés: az 1. kép marad (bestseller és futó borító-teszt miatt), az életképek a 2–3. helyre, a videó az Etsy listing-videóba (`POST /shops/{shop}/listings/{id}/videos`).
- Hűség: a kinyomtatott lapok a referencia szerint; horgolás/varrás kész darabja a minta méretarányos vázlatához kötve (szemsűrűség, forma). Minden ilyen listing leírásába: „Lifestyle photos are AI-generated mockups …”.
- Első kör (2026-11-29): 8 karácsonyi listing + Gingerbread Man; képek: `bolt/eletkepek/<listing_id>/`.

## KÉTHETES TESZT (Nóra, 2026-11-23; eltolva 2026-11-26: nov. 26 → dec. 9, kiértékelés dec. 10) – felülír minden lenti ritmust
- **Naponta 1 szabásminta** (`szabas/README.md`, `szabas/SOR.md`) **+ 2 horgolásminta** (`horgolas/README.md`) **+ 2 PDF printable** (lenti szabályok). Napi 5 optimalizálás marad. A termékcsaládokat később szétválogatjuk (külön bolt / rovat).
- Horgolás most tesztelő nélkül is élesíthető (Nóra döntése), DE: az 1. kép saját, a mintához hű SÉMA-rajz (PIL, „diagram” felirattal; AI-illusztráció nem, mert díszesebbet mutat, mint ami a mintából kijön), + mintaoldal + tartalom (`scripts/build_crochet_listing_images.py`); AI-*fotó* a kész darabról 2026-11-29 óta MEHET (Nóra), de csak a minta méretarányos vázlatához kötve (forma, szemsűrűség), és az 1–2. képre; a leírásban: „The photos are AI-generated illustrations of the finished piece …; a maker-tested photo will be added.” A szemszám-kapu kötelező. Tesztelői fotó, ha jön, utólag kerül fel.
- Dec. 10: kiértékelés termékcsaládonként (megtekintés, kedvelés, eladás / listing) → Nóra dönt a folytatásról.

## HORGOLÁSMINTÁK + NAPI 2 PRINTABLE (Nóra, 2026-11-23) – a fenti kéthetes teszt idejére felfüggesztve
- **Naponta 2 új printable** (a lenti szabályokkal) **+ 2 horgolásminta-piszkozat** (EN + DE). Részletek: `horgolas/README.md`, sor: `horgolas/SOR.md`.
- Horgolásmintát **csak tesztelő által elkészített és lefotózott** darab után élesítünk; AI-fotó a kész darabról tilos. Max. 6 minta várhat tesztre.

## AKTUÁLIS RITMUS (Nóra, 2026-11-22) – ez felülír minden korábbi ritmust és borítószabályt
- **Csak digitális termék.** POD (Printify póló/bögre) új terméke nincs; a meglévő POD- és névre szóló listingek maradnak, a rendelésteljesítés fut tovább.
- ~~Naponta 3~~ → **naponta 2 új digitális termék** (2026-11-23), a hét minden napján (a Kindness-minta és a termekotletek.md sorrendje szerint; szűk, long-tail rés).
- **Borító = csak a termék, tiszta háttérrel:** `python3 scripts/clean_cover.py termekek/<slug> [o1 o2 o3]` → 01-cover.jpg (4:5) + 01-cover-square.jpg (images[0]). Nincs életkép, kellék, Higgsfield-mockup, felirat-szalag.
- Napi 5 listing optimalizálása marad.

## ÚJ RITMUS (Nóra, 2026-11-17) – ez felülírja a lenti napi 2+1-et
Az Etsy Stats szerint (nov. 11–17: 19 látogató; Etsy-keresés 2, Ads 6, közösségi média 0) és az API szerint (az 52 új listing átlag 0,2–0,5 megtekintés) az új termék most nem hoz forgalmat. Ezért: **naponta 5 listing optimalizálása** (long-tail cím + 13 tag, `bolt/optimalizalas.json`), **új digitális termék csak H/Sze/P 1 db**, **POD szünet nov. 24-ig**, mérés `scripts/etsy_stats.py`. Etsy-tudás: `.claude/skills/etsy-bolt/SKILL.md`. Felülvizsgálat: nov. 24.

## NYERŐ MINTA: Kindness Elf (Nóra, 2026-11-18) – minden új digitális termék ehhez igazodik
Az eddigi 2 Etsy-eladás mindkettője a Kindness Elf Kit (#4586400098) volt: 46 megtekintés, 2 kedvelés, 3,99 € (akcióban 3,59 €). Ezt másoljuk, nem a sok különálló printable-t.
- **Téma:** napi rituálé-kit egy szereplővel (elf, rénszarvas, hóember, cupido, manó, nyuszi…) + kedvesség/jócselekedet, 3–8 éveseknek; „no mess, no special doll, 5 perc naponta”. A szülő estéjét spórolja meg.
- **Tartalom (~18 oldal):** érkező levél · 24 napi cetli (4/oldal, mindegyik egy kis kedves feladat) · „útlevél”/névadó lap · színezős tracker · 2–3 „mentőlevél” (elfelejtetted, megfogták, késik) · búcsúlevél · üres cetlik. US Letter + A4.
- **Ár:** 3,99 € (bundle 7,99 €). Olcsó belépő, a kedvezmény működött.
- **Cím:** az első 3–4 szó a pontos long-tail keresés („Kindness Elf Arrival Letter…”, „Kindness Snowman Kit…”), utána a kit elemei és a korosztály (Toddlers and Preschool).
- **13 tag:** csak a szereplő + kindness + elem kombinációk („kindness elf letter”, „elf kindness cards”, „toddler elf ideas”); generikus tag tilos.
- **Borító:** meleg, hangulatos életkép fa asztalon (kakaó, sütemény, fényfüzér, szalag), a kinyomtatott levél jól olvasható címmel („Hello from the North Pole!”), rajta INSTANT DOWNLOAD sáv; négyzetes első kép.
- **Leírás:** első mondat a szülő gondja („The elf tradition you'll actually enjoy. No mess, no midnight flour.”), WHAT'S INSIDE lista, korosztály, PAIR IT WITH (rokon termék), AI-közlés.
- **Naptár:** a szereplőt a szezon adja: dec. elf/rénszarvas · jan. hóember · febr. Valentin-cupido · márc. manó (leprechaun, védjegy nélkül) · ápr. nyuszi · tanév vége / nyári kindness. Mindig 4–5 héttel a szezon előtt kell élesíteni.

## Napi rutin (ütemezett futás, memória nélkül)
1. Olvasd: ez a fájl, `persona.md`, `termekotletek.md`. Új termék: a két legfelső „ötlet” sor (ha 5 alá fogy a lista, előbb írj 10 új ötletet a persona alapján, ismétlés nélkül). Kiegészítés: a legrégebbi kész termék színváltozata, vagy ha van 3–4 rokon kész termék, bundle.
2. Írj egy generátort: `scripts/build_<slug>.py` (közös elemek: `scripts/common.py`, stílus: `assets/base.css`) → `termekek/<slug>/<slug>.html`. Minták: `build_cook_with_me.py`, `build_meal_planner.py`. A listing.json-ba kerüljön `kepszoveg` (listingkép-feliratok) és `social` (poszt-szövegek Emily hangján).
   8 oldal: borító, használati útmutató, 5 funkcionális oldal (legalább 1 gyerekoldal), záró oldal.
3. `node scripts/render_pdf.js termekek/<slug>/<slug>.html` → **OVERFLOW: none** kell; `pdfinfo` → Letter, 8 oldal. Utána `node scripts/render_a4.js termekek/<slug>/<slug>.html` → A4 PDF (az AureliaVenn-szabály: mindig Letter + A4).
4. Kontaktlap (`pdftoppm` + `montage`) → nézd meg; hibát javíts.
5. `listing.json` a minta szerint (cím ≤140, 13 tag ≤20 kar., mindkét PDF a files-ban, leírásban „INSTANT DIGITAL DOWNLOAD. No physical item will be shipped.” és a záró mondat: „Designed by our small shop, AureliaVenn, with the help of AI tools.”, `status: kesz`).
6. `python3 scripts/listing_kepek.py termekek/<slug>` → `python3 etsy_uploader.py termekek/<slug> --feltolt --aktival` (ha nincs API-kulcs: száraz futás, és jelezd) → `python3 amazon_kdp.py termekek/<slug>` → `python3 social_poster.py termekek/<slug>`.
7. `termekotletek.md`: a sor → „kész (dátum)”. Commit + push.
8. Nórának: rövid napi riport (mi ment ki, cím, ár, Etsy-link). Jóváhagyás nem kell.

## Borító és képek (Nóra, 2026-11-12)
- Az 1. kép (borító) legyen **színes, életképes mockup**: a nyomtatott oldalak valós környezetben (konyhapult, gyerekasztal, karácsonyi asztal), élénk, szezonális színekkel, vásárlásra csábító szöveg-kiemeléssel (pl. „INSTANT DOWNLOAD”, „Editable”). Higgsfield (nano_banana_pro / gpt_image) a lefotózott PDF-oldal referenciájával, „no extra text” promptrésszel; a feliratot mi tesszük rá. Előbb balance-ellenőrzés.
- Menet: oldal-PNG-k (pdftoppm, 2 db: borító + legszebb belső oldal) → Higgsfield media_upload + PUT + media_confirm → `generate_image_batch` (nano_banana_2, 4:5, image_references) → letöltés (d8j0ntlcm91z4.cloudfront.net) → `python3 scripts/cover_overlay.py <mockup.png> termekek/<slug>/kepek/01-cover.jpg "Cím" "Alcím" "#színkód"` → nézd meg → ez legyen az images[0]. Élő listingen csere: kép-feltöltés `rank=1, overwrite=true` (a régit lecseréli). Ha a Higgsfield nem elérhető: a `listing_kepek.py` borítója marad, és jelezd.
- **Négyzetes első kép (2026-11-15):** az Etsy shop-rács és a mobil négyzetesre vágja a 4:5-ös borítót (levágja a címsávot és az INSTANT DOWNLOAD sávot). Ezért az `images[0]` mindig `python3 scripts/square_cover.py termekek/<slug>/kepek/01-cover.jpg` → `01-cover-square.jpg` (2000x2000).
- Trend-szabály: a `termekotletek.md` keresletalapú; ha a lista fogy, előbb trendkutatás (Etsy/Pinterest szezon), csak utána új ötlet.

## Szabályok (kötelező)
- **Etsy: automatikus élesítés** (Nóra döntése, 2026-11-10): jóváhagyás nélkül megy ki, ha a minőségi kapu átment (OVERFLOW: none, kontaktlap rendben, uploader-ellenőrzés hibátlan). Kétes minőség → `status: javitando`, nem tölt fel. Költség: 0,20 $/listing (+ 4 havonta megújítás).
- **Marketing (Nóra, 2026-11-29: „MINDIG ENGEDÉLYEZEM, kimehetnek a pinek, a Metricool és minden marketing”):** Pinterest-pin, Metricool-ütemezés és minden marketingposzt jóváhagyás nélkül mehet (AI-közléssel). E-mail küldés és KDP továbbra is Nóra jóváhagyásával.
- **KDP-kapu (Nóra, 2026-11-14):** borító és belív mérete pontosan a KDP-ben választott trim szerint, semmi nem lóg ki a keretből (0,25 in biztonsági sáv), feltöltési lap Arial 16 pt (Nóra, 2026-11-29), tágabb sorközű PDF-ben (`scripts/kdp_lap.py`). Részletek: `books/SOROZAT.md` „KDP-kapu”.
- **Kifestők (Nóra, 2026-11-29):** minden kifestőkép a JOBB (páratlan) oldalra kerül, hátoldala üres; a könyv páros oldalszámmal zár. Generátorban: `jobb_oldalra(pages)` a kép elé, `paros_vege(pages)` a végére (`scripts/kdp_books.py`). Oldalszám-változásnál a papírborító gerince: `scripts/kdp_cover_respine.py`.
- **Kindle e-könyv borító (2026-11-17):** min. 625 × 1000 px, max. 10 000 px, JPG RGB, ajánlott 2560 px magas → `scripts/kdp_ebook_cover.py` (minden kdp/ csomagba `ebook-cover.jpg`). Részletek: `books/SOROZAT.md` KDP-kapu.
- **KDP-t nem automatizálunk** (nincs API; a robotos feltöltés fióktiltást kockáztat) → csak csomag, Nóra tölti fel.
- **Posztolás**: Emily napi Metricool-ütemezése jóváhagyás nélkül megy (Nóra, 2026-11-19); egyéb poszt csak jóváhagyás után, Metricoolon át, `isAiGenerated: true`; Emily posztjaiban „AI-generated character”.
- **Etsy AI-közlés** minden leírásban; nincs kitalált vélemény, nincs hamis „eredeti ár”/akció.
- Nincs állatorvosi/nevelési „szakértői” állítás; minden ilyen oldalon: „planning aid, not veterinary advice”.
- Nincs másolás: más bolt termékét, nevét, dizájnját nem utánozzuk.
- Mérce: 1 termék ≈ 1 óra Claude-munka, 0 Ft; Nóra ideje terméken ≤ 5 perc (jóváhagyás).

## Printify POD (2026-11-12)
- **Napi max. 2 POD-termék (Nóra, 2026-11-15)**: a rendelések Printify-költségét Nóra előre fizeti, ezért kevesebb, jobban kiválasztott termék. Alap: 1 dizájn → felnőtt póló + bögre.
- Bolt: Printify „Aurelia Venn” (28692848), Etsy-hez kötve. Feltöltő: `printify_uploader.py pod/<slug>.json [--publish]`; token a proxyban (api.printify.com network secret).
- Dizájn-szabálykönyv: `pod/DESIGN.md` (fantáziadús, trendi, ötlet-alapú; védjegy tilos). Minden új POD-dizájn ez alapján.
- TikTok Shop: a Printify-integráció csak US eladónak megy, magyar eladó nem regisztrálhat → most nem (lásd ceg/naplo.md).
- **Bögre-képek (Nóra, 2026-11-13):** a kétoldalas bögrénél (blueprint 68, minta x=0.25/0.75) a Printify csak 1 mockupot ad, és az a bögre üres közepét mutatja. Ezért minden bögre publikálása után kötelező: 3 saját Higgsfield-mockup (nano_banana_2, a Printify-feltöltés preview_url-je → `media_import_url`): (1) stúdió-közeli, fül jobbra, (2) jobb kézben tartva, minta szembe, (3) két bögre egymás mellett = mindkét oldal → 2000x2500 JPG `pod/mockups/` → Etsy képfeltöltés rank 1 (overwrite=true), 2, 3. Ellenőrizd a kontaktlapon, hogy a minta látszik. Utólagos Printify-újrapublikálásnál `images: false`, különben felülírja.
- **Mug wrap PNG (Nóra, 2026-11-14, bestseller-minta: 12e megtekintés, 2,33 €):** minden új POD-bögre dizájnja digitális termékként is megy: 11oz (2550x1050) + 15oz (2625x1140) PNG, 300 DPI, átlátszó, minta mindkét oldalon; listing 2,49 €, `is_supply: true`, licenc: személyes + kisvállalkozói max. 200 bögre. Minta: `termekek/mug-wrap-<slug>/`. Borító: `cover_overlay.py ... "PNG · 300 DPI · Sublimation ready" "PNG|FILE"`.
- **Névre szóló termékek (Nóra, 2026-11-14):** `personalized/` – dizájnok `designs.json` + `art/`, renderelő `render.py` (név-ellenőrzés), listingek `create_listings.py` (Etsy API közvetlenül, NEM Printify-publikálás; SKU `PFY-<bp>-<provider>-<variant>-<kód>`, max 32 kar.; névmező az új `/shops/{shop}/listings/{id}/personalization` végponttal), teljesítés `orders.py --live` (ütemezett: 8:23 és 20:23). Árak: bögre 16,99 €, póló felnőtt 22,99–26,99 €, gyerek 16,99 €.
