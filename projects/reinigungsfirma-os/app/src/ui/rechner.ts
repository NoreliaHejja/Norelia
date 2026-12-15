import { berechneStundensatz, fmtEur, fmtPct } from "../calc";
import * as store from "../store";
import { h, zahlFeld, bon } from "./dom";

export function rechnerScreen(): HTMLElement {
  const s = store.get();
  const ergebnis = h("div");
  const set = (fn: (st: store.AppState) => void) => { store.update(fn); zeichne(); };

  function zeichne() {
    const st = store.get();
    const r = berechneStundensatz(st.stundensatz);
    ergebnis.replaceChildren(
      bon("Mindest-Stundensatz", [
        ["Lohnkosten je produktive Stunde", fmtEur(r.lohnJeProduktiveStunde)],
        ["Gemeinkosten je Stunde", fmtEur(r.gemeinkostenJeStunde)],
        ["Material je Stunde", fmtEur(r.material)],
        ["Selbstkosten je Stunde", fmtEur(r.selbstkosten), true],
        [`Wagnis & Gewinn (${fmtPct(st.stundensatz.gewinn)})`, fmtEur(r.gewinnBetrag)],
        ["Stundensatz netto", fmtEur(r.netto), true],
        [`inkl. MwSt (${fmtPct(st.stundensatz.mwst)})`, fmtEur(r.brutto)],
      ], `Produktive Zeit: ${fmtPct(r.produktiverAnteil)} der bezahlten Zeit. Richtwerte, bitte prüfen. Keine Steuer- oder Rechtsberatung.`),
    );
  }
  zeichne();

  const st = s.stundensatz;
  return h("div", { class: "screen" },
    h("header", { class: "kopf" }, h("h1", {}, "Stundensatz"), h("p", {}, "Was muss eine verkaufte Reinigungsstunde mindestens kosten?")),
    ergebnis,
    h("details", { class: "gruppe", open: true },
      h("summary", {}, "Lohn"),
      zahlFeld({ label: "Bruttostundenlohn Reinigungskraft", wert: st.bruttolohn, einheit: "€/h", onChange: (v) => set((x) => (x.stundensatz.bruttolohn = v)) }),
      zahlFeld({ label: "Arbeitgeberanteil Sozialversicherung", wert: st.agAnteil, pct: true, hinweis: "Richtwert DE ca. 20–22 %, bitte mit Lohnbüro prüfen", onChange: (v) => set((x) => (x.stundensatz.agAnteil = v)) }),
      zahlFeld({ label: "Umlagen, Berufsgenossenschaft, Sonstiges", wert: st.umlagen, pct: true, hinweis: "U1/U2, Insolvenzgeld, BG", onChange: (v) => set((x) => (x.stundensatz.umlagen = v)) }),
    ),
    h("details", { class: "gruppe" },
      h("summary", {}, "Ausfallzeiten pro Jahr"),
      zahlFeld({ label: "Arbeitstage pro Jahr", wert: st.arbeitstage, einheit: "Tage", onChange: (v) => set((x) => (x.stundensatz.arbeitstage = v)) }),
      zahlFeld({ label: "Urlaubstage", wert: st.urlaubstage, einheit: "Tage", onChange: (v) => set((x) => (x.stundensatz.urlaubstage = v)) }),
      zahlFeld({ label: "Feiertage (Werktage)", wert: st.feiertage, einheit: "Tage", onChange: (v) => set((x) => (x.stundensatz.feiertage = v)) }),
      zahlFeld({ label: "Krankheitstage (Durchschnitt)", wert: st.krankheitstage, einheit: "Tage", onChange: (v) => set((x) => (x.stundensatz.krankheitstage = v)) }),
    ),
    h("details", { class: "gruppe" },
      h("summary", {}, "Gemeinkosten pro Monat"),
      ...s.gemeinkosten.map((g, i) =>
        zahlFeld({ label: g.name, wert: g.betrag, einheit: "€", onChange: (v) => set((x) => (x.gemeinkosten[i].betrag = v)) })),
      zahlFeld({ label: "Verrechenbare Stunden pro Monat (alle Mitarbeiter)", wert: st.verrechenbareStunden, einheit: "h", hinweis: "Stunden, die Sie Kunden tatsächlich in Rechnung stellen", onChange: (v) => set((x) => (x.stundensatz.verrechenbareStunden = v)) }),
    ),
    h("details", { class: "gruppe" },
      h("summary", {}, "Material und Gewinn"),
      zahlFeld({ label: "Material & Reinigungsmittel je Stunde", wert: st.materialJeStunde, einheit: "€/h", hinweis: "Richtwert 0,60–1,20 €/h in der Unterhaltsreinigung", onChange: (v) => set((x) => (x.stundensatz.materialJeStunde = v)) }),
      zahlFeld({ label: "Wagnis & Gewinn (Aufschlag)", wert: st.gewinn, pct: true, onChange: (v) => set((x) => (x.stundensatz.gewinn = v)) }),
    ),
    h("p", { class: "klein" }, "Beispielwerte sind vorausgefüllt. Ihre Eingaben bleiben nur auf diesem Gerät gespeichert."),
  );
}
