# Reinigungs-Kalkulator app – Google Play + Apple App Store követelmények
Készült: 2026-12-14 · Forrás: WebSearch (hivatalos Apple/Google oldalak + szaksajtó). A „⚠ ellenőrizni” jelölésűeket a regisztrációnál a konzolban nézd meg.

## 0. Kiinduló helyzet (őszintén)
- **Natív app még nincs.** Van: Excel Kalkulations-Kit, landing a webes Rechnerrel (`site/`). A Kalkulátor projekt „TESZT” státuszú, bevétel még 0.
- A két áruház **elutasítja a „becsomagolt weboldalt”** (Apple 4.2 Minimum Functionality, Google webview/spam szabály). A landing-oldal Rechnere egy az egyben nem mehet fel.
- Javasolt út: **egy kódbázis (HTML/JS → Capacitor)**, valódi app-funkciókkal: offline működés, objektumok mentése a telefonon, PDF-ajánlat készítése és megosztása, Pro-előfizetés.

## 1. Fiókok és költség
| | Apple | Google Play |
|---|---|---|
| Díj | 99 USD/év (~36 000 Ft) | 25 USD egyszeri (~9 000 Ft) |
| Fióktípus | Egyéni vállalkozó → **egyéni fiók** (⚠ ellenőrizni). Eladóként a neved látszik. | Személyes **vagy** szervezeti fiók. A szervezeti fiókhoz D-U-N-S szám kell (ingyenes). |
| Tesztkötelezettség | nincs (TestFlight opcionális) | **Személyes fiók: zárt teszt min. 12 tesztelővel, 14 egymást követő napig** az élesítés előtt. A szervezeti fióknak (blogok szerint) nem kell ⚠ |
| Azonosítás | Apple ID, kétlépcsős azonosítás, személyi okmány | személyi okmány + cím ellenőrzése, telefon |
| Kifizetés/adó | W-8BEN adóűrlap, bankszámla | payments profil, adóadatok |
| Áfa | az áruház a kereskedő (merchant of record) → **az EU-s áfát ők vallják be** | ugyanígy |

**A döntést befolyásoló kockázat – nyilvános cím (EU DSA „trader” státusz):**
- Ha az app pénzt hoz, kereskedőnek számítasz.
- Apple: magánszemély fióknál **a cím, a telefonszám és az e-mail nyilvánosan megjelenik** az EU-s App Store-ban.
- Google: a nyilatkozat határideje 2027.02.01. Kereskedőknél a cím és a telefonszám **2027.03.01-től világszerte látszik**.
- → **Ne az otthoni címed legyen.** Használd az EV székhelyét, ha az nem az otthonod, vagy egy virtuális irodát (~5–10 000 Ft/hó) és egy külön telefonszámot.

## 2. Technikai követelmények (2026. december)
**Apple**
- Feltöltés csak **Xcode 26 / iOS 26 SDK**-val (2026.04.28 óta). Mac kell, vagy felhős build: GitHub Actions macOS runner vagy Codemagic. Nóra gépe nem kell hozzá.
- `PrivacyInfo.xcprivacy` (privacy manifest).
- Titkosítási nyilatkozat: `ITSAppUsesNonExemptEncryption = false` (csak HTTPS-t használunk).
- **Új korhatár-kérdőív** (4+/9+/13+/16+/18+; 2026.01.31 óta kötelező). Nálunk 4+.
- Vásárlás az appon belül csak **Apple IAP**-pal, „Vásárlások visszaállítása” gomb kötelező.
- Ha a felhasználó fiókot hozhat létre: **fióktörlés az appon belül** (5.1.1(v)).

**Google**
- **Target API 36 (Android 16)** új appokra (határidő 2026.08.31; már érvényes).
- Kép a teljes képernyőn, kivágások nélkül (edge-to-edge) és „predictive back” gesztus: API 35+ esetén kötelező viselkedés.
- AAB formátum, Play App Signing.
- **Data safety űrlap**, adatvédelmi URL, IARC tartalombesorolás, célközönség (18+), reklám-nyilatkozat.
- Digitális tartalmat Play Billinggel kell eladni.
- Fiók esetén törlés az appban **és** webes linken is.

**Egyszerűsítés, amit javaslok:** nincs felhasználói fiók, minden adat a telefonon marad.
- Nem kell fióktörlés.
- Az adatvédelmi űrlapokon az lehet a válasz: „nem gyűjtünk adatot”.
- Nincs szerver, és nincs DSGVO-kockázat.
- Összhangban van a projekt szabályával: nincs tracker, nincs külső font.

## 3. Pénz: árazás és jutalék
- **Modell:** ingyenes letöltés, 1 objektumos kalkuláció ingyen. A Pro (korlátlan objektum, PDF-ajánlat a saját logóval, Leistungswerte-táblák) előfizetés: **9,99 €/hó vagy 79 €/év**.
- **Jutalék:** a Google előfizetéseknél 15%.
- **Apple EU:** új feltételek 2026.10.01-től: IAP 26%, alternatív fizetés 20%, kilinkelés 15%. A Small Business Program mértéke az új EU-s feltételekben nem egyértelmű, a regisztrációnál ellenőrizni kell ⚠.
- **Webes vásárlás (Digistore):** a Kit- és OS-vásárlók a weben vesznek. Az appban a Pro-funkció IAP. A kódos feloldás vagy kilinkelés feltételei Apple-nél korlátozottak; az első verzióba nem tesszük bele.

## 4. Design-kritériumok
**Közös (márka):**
- Színek: petrol `#0F4C5C`, hab `#9FE3D1`, papír `#F5F7F7`, tinta `#0C1B2A`.
- Betűk: Schibsted Grotesk + JetBrains Mono (a számokhoz), **az appba csomagolva**.
- Csak világos téma.
- Az eredmény „nyugta” formájú, ahogy a landingen.

**Apple HIG:**
- alsó tab bar (Rechner · Objekte · Angebote · Einstellungen), nincs hamburger menü;
- érintési felület min. 44 pt;
- safe area (notch, Dynamic Island);
- Dynamic Type (szövegnagyítás);
- natív megosztás (PDF), haptika a számításnál.

**Android Material 3:**
- érintési felület min. 48 dp;
- edge-to-edge kijelzés, a rendszer vissza-gesztusa működjön;
- navigation bar alul.

**Akadálymentesség:**
- kontraszt min. 4.5:1;
- képernyőolvasó-címkék a mezőkön.

**Ami miatt elutasítanak (kerüld):**
- böngészőérzet;
- offline hibaoldal;
- „Coming soon” képernyő;
- placeholder szöveg;
- törött link;
- a leírásban más platform (Android) említése az Apple-nél.

## 5. Áruház-anyagok (de-DE listing, DACH-ra)
| | Apple | Google |
|---|---|---|
| Név | 30 kar. | 30 kar. |
| Alcím / rövid leírás | alcím 30 kar. | rövid leírás 80 kar. |
| Kulcsszavak | 100 kar. | – (a leírásból) |
| Leírás | 4000 kar. (+ promóciós szöveg 170) | 4000 kar. |
| Ikon | 1024×1024 PNG, átlátszóság nélkül | 512×512 PNG |
| Képek | iPhone 6,9": **1320×2868** (3–10 db). iPad (13": 2064×2752) csak ha iPadet is támogatunk → **első verzió: csak iPhone** | 2–8 telefonkép (9:16) + **feature graphic 1024×500** |
| URL-ek | támogatás, adatvédelem, (marketing) | adatvédelem, (fióktörlés) |
| Kategória | Business | Business |
| Review | demo-adatok, megjegyzés a reviewernek | App access: nincs belépés |

**DE-jogi elemek az appban:**
- Impressum (DDG §5), Datenschutzerklärung (link a weboldalra és az appban is);
- „Keine Steuer-/Rechtsberatung” hiány-nyilatkozat a kalkulációnál;
- AI-képek jelölése a marketinganyagban.

## 6. Ütemterv és ráfordítás
| Lépés | Ki | Idő |
|---|---|---|
| D-U-N-S (EV), virtuális cím döntés | Nóra | 1 óra + 5–30 nap várakozás |
| Apple + Google fiók | Nóra (okmány, fizetés) | 2–3 óra |
| App-kód (Capacitor, offline, PDF, IAP), felhős build | én | 2–3 hét |
| Áruház-szövegek, képernyőképek, ikon, feature graphic | én | 2 nap |
| Zárt teszt: 12 tesztelő × 14 nap (személyes Google-fióknál) | Nóra toboroz, én adom a szöveget | 14+ nap |
| Beküldés, review-javítások | én + Nóra kattint | 1–2 hét |
- Összesen: ~5–7 hét, ~45 000 Ft + évi 36 000 Ft Apple, és **Nóra ideje kb. 5–6 óra**.

## Források
- [Google Play target API](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en) · [developer.android.com target SDK](https://developer.android.com/google/play/requirements/target-sdk)
- [Google Play 12 tesztelő / 14 nap](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en)
- [Google Play trader status](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en) · [2027-es dátumok](https://www.neoteo.com/en/google-play-sets-2027-dates-for-developer-status-and-address-disclosure)
- [Google Play fióktörlés](https://support.google.com/googleplay/android-developer/answer/13327111?hl=en)
- [Apple SDK minimum (Xcode 26, 2026.04.28)](https://developer.apple.com/news/upcoming-requirements/?id=04282026a)
- [Apple korhatár-frissítés](https://developer.apple.com/support/upcoming-requirements/requirement-20260131a)
- [Apple DSA trader](https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-eu-digital-services-act-compliance-information) · [9to5mac: egyéni fióknál a cím nyilvános](https://9to5mac.com/2024/08/15/app-store-eu-developers-address/)
- [Apple EU változások 2026.08](https://www.apple.com/uk/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union/) · [TechCrunch](https://techcrunch.com/2026/08/18/apple-overhauls-its-eu-app-store-fees-loosens-rules-for-alternative-app-stores/)
- [Apple képernyőkép-specifikáció](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications)
- [4.2 elutasítások (Apple fórum)](https://developer.apple.com/forums/thread/812889) · [Capgo: review 2026](https://capgo.app/blog/how-to-pass-app-store-review-2026/)

## 7. Frissítés 2026-12-14: Knowtech-fiók vagy EV?
- Tény (Nóra): a Knowtech-nek van D-U-N-S száma, és van Google-fejlesztői fiókja.
- Számítás 100 Ft nettó bevételre (durva becslés, a könyvelővel ellenőrizni):
  - **Knowtech:** 9% társasági adó → 91. A Nórára eső 74% → 67,3. Osztalékadó 15% + szocho 13% → **~48 Ft** marad.
  - **EV átalányadóval** (40% költséghányad; szja 15% + TB 18,5% + szocho 13% a jövedelem 60%-ára) → **~72 Ft** marad.
- A Knowtech előnye: nincs 12 tesztelős kör, és a cég címe jelenik meg nyilvánosan.
- Az EV előnye: ~+50% marad Nórának, és a jogi papírok (Impressum, Digistore) már az EV-re szólnak.
- **Javaslat:** az EV-re kérjünk saját D-U-N-S számot (ingyenes, 5–30 nap), és Google-nél azzal szervezeti fiókot.
  - Ehhez meg kell nézni, hogy egyéni vállalkozóként nyitható-e szervezeti fiók.
  - A várakozás alatt készül az app.
  - A Knowtech-fiók csak tartalék.

### 7b. Javított számítás (Nóra: a nyereség a cégben marad, nincs osztalék)
- **Knowtech:** 100 Ft bevétel → 9% társasági adó után **91 Ft a cégben** marad. Ebből a Nórára jutó rész (74%) **~67 Ft**, de ez nem az ő zsebében van.
  - A valós költségek (fejlesztés, hirdetés, eszközök) levonhatók a társasági adó alapjából.
- **EV:** **~72 Ft** készpénz Nórának, a költségeket nem vonhatja le külön.
- **Új döntés:** a **Knowtech-fiókról indul** a teszt és az élesítés.
  - Előnyök: gyorsabb (nincs 12 tesztelő, kész fiók), nincs otthoni cím, és a cégnél ~91 Ft marad visszaforgatásra.
  - Újra kell nézni, ha az app tartósan **>100 000 Ft/hó** bevételt hoz. Akkor kérdés, hogy a pénz Nóra személyes jövedelmi céljához kell-e. Ha igen, az appot át kell vinni az EV fiókjába (az átvitel feltételeit akkor ellenőrizni).
- **Teendő:**
  - A Knowtech TEÁOR-jai között legyen 5829 (Egyéb szoftverkiadás) vagy 6201. Ha nincs, a könyvelő online felveszi.
  - Az app Impressuma és adatvédelmi nyilatkozata a Knowtech-re szól (külön az apphoz; a weboldal és a Digistore marad az EV-n).

## 8. Frissítés 2026-12-16
**Google Play „Product Requirements” (bejelentés: 2026.12.09, határidő: 2027.02.15).** Nóra képernyőképei alapján.
- Memória: a P90 memória- és bitmaphasználat a megadott küszöb alatt legyen. Ellenőrzés: Android vitals.
- DEX: a >10 MB DEX-kódú appoknál min. 25% optimalizálás kell (R8).
- Nálunk: a Capacitor-app DEX-mérete jóval 10 MB alatt lesz, ezért a szabály nem vonatkozik ránk. Az R8 (`minifyEnabled true`) mégis bekapcsolva kerül a buildbe.
- Sanktion: 2027.02.15-től gyengébb láthatóság, frissítési korlát, szüneteltetett telepítés.

**D-U-N-S ellenőrzés (Play Console, Nóra adatai):**
- A fiókhoz kötött D-U-N-S: **987872741**. A szervezet neve **„Pócz-Héjja Nóra Aurélia”**, a cím Farkastó u. 82., Tatabánya.
- Ez **nem a Knowtech Hungary Kft.**: a cégnév helyén Nóra neve áll.
- A D&B-ben van külön Knowtech Hungary Kft. profil, a kapcsolattartó ott Pócz János.
- Következmény: a mostani fiókkal az app kiadója Nóra (EV/magánszemély) lenne, nem a Knowtech.
- Javítás:
  1. Lekérni a Knowtech saját D-U-N-S számát (Apple D-U-N-S Lookup, ingyenes).
  2. Ezzel **új Google payments profilt** nyitni a Knowtech adataival, majd hozzákapcsolni a fejlesztői fiókhoz.
  - A D-U-N-S szám egy meglévő payments profilban nem módosítható.
- Az Apple szervezeti fiókhoz ugyanez a Knowtech D-U-N-S szám kell.

**Support e-mail:** info@reinigung-kalkulieren.de (ugyanaz, mint a landingen). ⚠ A domain még nincs megvéve; a beküldés előtt működnie kell.

**Frissítés 2026-12-16 (az élő oldal ellenőrzése után):**
- A reinigung-kalkulieren.de él. Az Impressum az **EV**-re szól: Pócz-Héjja Nóra Aurélia, Farkastó u. 82., Tatabánya, nyilvántartási szám 57628169, HU59581086.
- A Play-fiók D-U-N-S száma (987872741) ugyanerre a névre és címre szól. Tehát nagy valószínűséggel **az EV D-U-N-S száma**, és a Play-fiók már ma is az EV szervezeti fiókja. Ellenőrizni kell a D&B-ben vagy az Apple D-U-N-S Lookupban.
- Az app adatvédelmi URL-je kerülhet a meglévő oldalra: `/datenschutz/#app`, vagy egy külön `/app/datenschutz/` oldalra. A felelős fél ugyanaz legyen, mint az app kiadója.
