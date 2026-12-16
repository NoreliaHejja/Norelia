# Reinigungs-Kalkulator – App (v0.1)

Kiadó: Knowtech Hungary Kft. · Követelmények: `../docs/07-app-store-kovetelmenyek.md`

## Parancsok
```bash
npm install
npm test          # számítómotor = Excel-Kit (29,75 €/h; 360 m² → 1 046,71 €/hó, 2,91 €/m²)
npm run dev       # böngészős előnézet
npm run build     # dist/ → ebből lesz a Capacitor-app
```

## Felépítés
- `src/calc.ts` – számítás (a `scripts/build_kit.py` képletei 1:1), Leistungswerte, formázás
- `src/store.ts` – helyi tárolás (nincs fiók, nincs szerver), Pro-korlát: 1 ingyenes objektum
- `src/ui/` – Rechner · Objekte · Angebote · Einstellungen (alsó tab bar)
- `src/rechtliches.ts` – Impressum / Datenschutz / Haftungsausschluss (Knowtech, `[…]` = kitöltendő)
- Betűk az appba csomagolva (`src/fonts/`), nincs külső URL, tracker vagy CDN.

## Állapot
- [x] v0.1: Rechner, objektumok + bereichek, ár-összesítő, Pro-dialógus, beállítások, jogi szövegek
- [ ] v0.2: PDF-ajánlat (logóval) + natív megosztás, IAP (Apple/Google), Käufe wiederherstellen, saját Leistungswerte
- [ ] v0.3: Capacitor (Android API 36, iOS Xcode 26), ikon, splash, PrivacyInfo.xcprivacy, felhős build (GitHub Actions)
- [ ] Áruházi anyagok (de-DE), képernyőképek
