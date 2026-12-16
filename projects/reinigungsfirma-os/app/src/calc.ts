// Rechenkern – 1:1 die Formeln des Kalkulations-Kits (scripts/build_kit.py).
// Referenz mit Beispielwerten: Stundensatz netto 29,75 €/h; 360 m² Büro → 1 046,71 €/Monat, 2,91 €/m².

export interface StundensatzInput {
  bruttolohn: number;          // €/h
  agAnteil: number;            // Anteil, z. B. 0.21
  umlagen: number;             // Anteil, z. B. 0.05
  arbeitstage: number;         // pro Jahr
  urlaubstage: number;
  feiertage: number;
  krankheitstage: number;
  gemeinkostenMonat: number;   // € pro Monat, Summe
  verrechenbareStunden: number; // pro Monat, alle Mitarbeiter
  materialJeStunde: number;    // €/h
  gewinn: number;              // Aufschlag auf Selbstkosten, Anteil
  mwst: number;                // Anteil
}

export interface StundensatzResult {
  lohnJeBezahlteStunde: number;
  produktiverAnteil: number;
  lohnJeProduktiveStunde: number;
  gemeinkostenJeStunde: number;
  material: number;
  selbstkosten: number;
  gewinnBetrag: number;
  netto: number;
  brutto: number;
}

export const GEMEINKOSTEN_BEISPIEL: { name: string; betrag: number }[] = [
  { name: "Büro / Miete", betrag: 400 },
  { name: "Fahrzeuge (Leasing, Sprit, Versicherung)", betrag: 900 },
  { name: "Betriebs- und Haftpflichtversicherung", betrag: 120 },
  { name: "Steuerberater / Buchhaltung", betrag: 250 },
  { name: "Telefon, Software, Internet", betrag: 80 },
  { name: "Geschäftsführer-Gehalt (Ihr eigener Lohn)", betrag: 0 },
  { name: "Werbung", betrag: 100 },
  { name: "Sonstiges", betrag: 150 },
];

export const STUNDENSATZ_BEISPIEL: StundensatzInput = {
  bruttolohn: 15,
  agAnteil: 0.21,
  umlagen: 0.05,
  arbeitstage: 261,
  urlaubstage: 26,
  feiertage: 10,
  krankheitstage: 12,
  gemeinkostenMonat: GEMEINKOSTEN_BEISPIEL.reduce((s, g) => s + g.betrag, 0),
  verrechenbareStunden: 800,
  materialJeStunde: 0.9,
  gewinn: 0.12,
  mwst: 0.19,
};

const n = (v: number) => (Number.isFinite(v) ? v : 0);

export function berechneStundensatz(i: StundensatzInput): StundensatzResult {
  const lohnJeBezahlteStunde = n(i.bruttolohn) * (1 + n(i.agAnteil) + n(i.umlagen));
  const produktiveTage = n(i.arbeitstage) - n(i.urlaubstage) - n(i.feiertage) - n(i.krankheitstage);
  const produktiverAnteil = i.arbeitstage > 0 ? produktiveTage / i.arbeitstage : 0;
  const lohnJeProduktiveStunde = produktiverAnteil > 0 ? lohnJeBezahlteStunde / produktiverAnteil : 0;
  const gemeinkostenJeStunde = i.verrechenbareStunden > 0 ? n(i.gemeinkostenMonat) / i.verrechenbareStunden : 0;
  const material = n(i.materialJeStunde);
  const selbstkosten = lohnJeProduktiveStunde + gemeinkostenJeStunde + material;
  const gewinnBetrag = selbstkosten * n(i.gewinn);
  const netto = selbstkosten + gewinnBetrag;
  return {
    lohnJeBezahlteStunde, produktiverAnteil, lohnJeProduktiveStunde, gemeinkostenJeStunde,
    material, selbstkosten, gewinnBetrag, netto, brutto: netto * (1 + n(i.mwst)),
  };
}

// ---------------- Leistungswerte ----------------
export interface Raumart { id: string; name: string; m2h: number; hinweis: string }

export const LEISTUNGSWERTE: Raumart[] = [
  { id: "buero-hart", name: "Büro, Hartboden", m2h: 200, hinweis: "Normal möbliert" },
  { id: "buero-teppich", name: "Büro, Teppich", m2h: 180, hinweis: "Saugen braucht mehr Zeit" },
  { id: "buero-moebliert", name: "Büro, stark möbliert", m2h: 140, hinweis: "Viele Arbeitsplätze, viel Kleinkram" },
  { id: "flur", name: "Flur / Verkehrsfläche", m2h: 300, hinweis: "Wenig Möbel" },
  { id: "foyer", name: "Eingangsbereich / Foyer", m2h: 220, hinweis: "Glas und Schmutzfangmatten beachten" },
  { id: "treppe", name: "Treppenhaus", m2h: 150, hinweis: "Pro m² Grundfläche inkl. Stufen" },
  { id: "sanitaer", name: "Sanitär / WC", m2h: 60, hinweis: "Hoher Aufwand, Hygiene" },
  { id: "kueche", name: "Teeküche", m2h: 110, hinweis: "Spüle, Geräte außen" },
  { id: "besprechung", name: "Besprechungsraum", m2h: 220, hinweis: "" },
  { id: "umkleide", name: "Umkleide / Dusche", m2h: 90, hinweis: "" },
  { id: "praxis", name: "Arztpraxis / Behandlungsraum", m2h: 120, hinweis: "Ggf. Desinfektion extra kalkulieren" },
  { id: "lager", name: "Lager / Nebenraum", m2h: 400, hinweis: "Nur Boden" },
  { id: "werkstatt", name: "Werkstatt / Produktion", m2h: 250, hinweis: "Stark abhängig vom Verschmutzungsgrad" },
];

// ---------------- Objektkalkulation ----------------
export interface Bereich {
  id: string;
  name: string;
  raumartId: string;
  flaeche: number;            // m²
  m2h: number;                // Leistungswert (aus Raumart übernommen, änderbar)
  proWoche: number;           // Reinigungen pro Woche
}

export interface Objekt {
  id: string;
  kunde: string;
  adresse: string;
  bereiche: Bereich[];
  anfahrtJeEinsatz: number;   // € netto
  einsaetzeProWoche: number;
  zuschlag: number;           // Anteil
  erstellt: string;           // ISO
  geaendert: string;          // ISO
}

export const WOCHEN_PRO_MONAT = 4.33;

export interface BereichErgebnis { stundenJeReinigung: number; stundenMonat: number; kostenMonat: number }
export interface ObjektErgebnis {
  bereiche: BereichErgebnis[];
  flaeche: number;
  stundenMonat: number;
  kostenMonat: number;
  anfahrtMonat: number;
  nettoMonat: number;
  mwstBetrag: number;
  bruttoMonat: number;
  preisJeM2: number;
  jahrNetto: number;
}

export function berechneObjekt(o: Objekt, stundensatzNetto: number, mwst: number): ObjektErgebnis {
  const bereiche = o.bereiche.map((b) => {
    const stundenJeReinigung = b.m2h > 0 ? n(b.flaeche) / b.m2h : 0;
    const stundenMonat = stundenJeReinigung * n(b.proWoche) * WOCHEN_PRO_MONAT;
    return { stundenJeReinigung, stundenMonat, kostenMonat: stundenMonat * stundensatzNetto };
  });
  const flaeche = o.bereiche.reduce((s, b) => s + n(b.flaeche), 0);
  const stundenMonat = bereiche.reduce((s, b) => s + b.stundenMonat, 0);
  const kostenMonat = bereiche.reduce((s, b) => s + b.kostenMonat, 0);
  const anfahrtMonat = n(o.anfahrtJeEinsatz) * n(o.einsaetzeProWoche) * WOCHEN_PRO_MONAT;
  const nettoMonat = kostenMonat * (1 + n(o.zuschlag)) + anfahrtMonat;
  const mwstBetrag = nettoMonat * n(mwst);
  return {
    bereiche, flaeche, stundenMonat, kostenMonat, anfahrtMonat, nettoMonat, mwstBetrag,
    bruttoMonat: nettoMonat + mwstBetrag,
    preisJeM2: flaeche > 0 ? nettoMonat / flaeche : 0,
    jahrNetto: nettoMonat * 12,
  };
}

export function uid(): string {
  return Math.random().toString(36).slice(2, 10) + Date.now().toString(36).slice(-4);
}

export function neuerBereich(raumartId = "buero-hart", flaeche = 0, proWoche = 5, name = ""): Bereich {
  const r = LEISTUNGSWERTE.find((x) => x.id === raumartId) ?? LEISTUNGSWERTE[0];
  return { id: uid(), name: name || r.name, raumartId: r.id, flaeche, m2h: r.m2h, proWoche };
}

export function beispielObjekt(): Objekt {
  const now = new Date().toISOString();
  return {
    id: uid(),
    kunde: "Muster Steuerberatung GmbH",
    adresse: "Hauptstraße 12, 1. OG",
    bereiche: [
      neuerBereich("buero-teppich", 240, 3, "Büros"),
      neuerBereich("flur", 60, 3, "Flur"),
      neuerBereich("sanitaer", 18, 5, "WC Damen/Herren"),
      neuerBereich("kueche", 12, 5, "Teeküche"),
      neuerBereich("besprechung", 30, 1, "Besprechung"),
    ],
    anfahrtJeEinsatz: 8,
    einsaetzeProWoche: 5,
    zuschlag: 0,
    erstellt: now,
    geaendert: now,
  };
}

// ---------------- Format ----------------
const eur = new Intl.NumberFormat("de-DE", { style: "currency", currency: "EUR" });
const num = (d: number) => new Intl.NumberFormat("de-DE", { minimumFractionDigits: d, maximumFractionDigits: d });
export const fmtEur = (v: number) => eur.format(v);
export const fmtNum = (v: number, d = 0) => num(d).format(v);
export const fmtPct = (v: number) => num(1).format(v * 100) + " %";
