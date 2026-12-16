import {
  berechneObjekt, berechneStundensatz, beispielObjekt, neuerBereich, uid, fmtEur, fmtNum, fmtPct,
  LEISTUNGSWERTE, type Objekt,
} from "../calc";
import * as store from "../store";
import { h, zahlFeld, textFeld, bon, haptik } from "./dom";
import { zeigeProDialog } from "./pro";

export interface Nav { oeffneObjekt(id: string | null): void }

const satz = () => berechneStundensatz(store.get().stundensatz).netto;
const ergebnis = (o: Objekt) => berechneObjekt(o, satz(), store.get().stundensatz.mwst);

export function objektListe(nav: Nav): HTMLElement {
  const s = store.get();
  const neu = (beispiel: boolean) => {
    if (!store.darfNeuesObjekt()) { zeigeProDialog("Mehrere Objekte speichern"); return; }
    const now = new Date().toISOString();
    const o: Objekt = beispiel ? beispielObjekt() : {
      id: uid(), kunde: "", adresse: "", bereiche: [neuerBereich()], anfahrtJeEinsatz: 0,
      einsaetzeProWoche: 5, zuschlag: 0, erstellt: now, geaendert: now,
    };
    store.update((x) => x.objekte.unshift(o));
    haptik();
    nav.oeffneObjekt(o.id);
  };

  const liste = s.objekte.length
    ? h("ul", { class: "liste" }, ...s.objekte.map((o) => {
        const e = ergebnis(o);
        return h("li", {},
          h("button", { class: "karte", onclick: () => nav.oeffneObjekt(o.id) },
            h("span", { class: "karte-titel" }, o.kunde || "Ohne Namen"),
            h("span", { class: "karte-sub" }, `${fmtNum(e.flaeche)} m² · ${fmtNum(e.stundenMonat, 1)} h/Monat`),
            h("span", { class: "karte-preis zahl" }, fmtEur(e.nettoMonat), h("small", {}, " netto/Monat")),
          ));
      }))
    : h("div", { class: "leer" },
        h("p", {}, "Noch kein Objekt. Legen Sie Ihr erstes Objekt an oder starten Sie mit dem Beispiel (360 m² Büro)."),
        h("button", { class: "knopf zweit", onclick: () => neu(true) }, "Beispiel-Objekt laden"),
      );

  return h("div", { class: "screen" },
    h("header", { class: "kopf" }, h("h1", {}, "Objekte"),
      h("p", {}, `Stundensatz netto: ${fmtEur(satz())} (aus dem Rechner)`)),
    liste,
    h("button", { class: "knopf", onclick: () => neu(false) }, "+ Neues Objekt"),
    !s.pro ? h("p", { class: "klein" }, `Kostenlos: ${store.FREI_OBJEKTE} Objekt. Mit Pro: unbegrenzt.`) : null,
  );
}

export function objektDetail(id: string, nav: Nav): HTMLElement {
  const finde = () => store.get().objekte.find((o) => o.id === id);
  const o = finde();
  if (!o) return objektListe(nav);

  const ergebnisBox = h("div");
  const zeilenBox = h("div");
  const set = (fn: (o: Objekt) => void, neuZeichnen = false) => {
    store.update(() => { const x = finde(); if (x) { fn(x); x.geaendert = new Date().toISOString(); } });
    if (neuZeichnen) zeichneBereiche();
    zeichne();
  };

  function zeichne() {
    const x = finde(); if (!x) return;
    const e = ergebnis(x);
    ergebnisBox.replaceChildren(bon(x.kunde || "Objekt", [
      ["Fläche", fmtNum(e.flaeche) + " m²"],
      ["Stunden pro Monat", fmtNum(e.stundenMonat, 1) + " h"],
      ["Reinigung", fmtEur(e.kostenMonat)],
      ...(x.zuschlag ? [[`Zuschlag ${fmtPct(x.zuschlag)}`, fmtEur(e.kostenMonat * x.zuschlag)] as [string, string]] : []),
      ["Anfahrt", fmtEur(e.anfahrtMonat)],
      ["Monatspreis netto", fmtEur(e.nettoMonat), true],
      ["MwSt", fmtEur(e.mwstBetrag)],
      ["Monatspreis brutto", fmtEur(e.bruttoMonat)],
      ["Preis je m² (netto)", fmtEur(e.preisJeM2)],
      ["Jahreswert netto", fmtEur(e.jahrNetto)],
    ], `Stundensatz ${fmtEur(satz())} · 4,33 Wochen/Monat · Richtwerte, bitte prüfen.`));
    zeilenBox.querySelectorAll<HTMLElement>("[data-std]").forEach((el, i) => {
      el.textContent = `${fmtNum(e.bereiche[i]?.stundenMonat ?? 0, 1)} h/Monat · ${fmtEur(e.bereiche[i]?.kostenMonat ?? 0)}`;
    });
  }

  function zeichneBereiche() {
    const x = finde(); if (!x) return;
    zeilenBox.replaceChildren(...x.bereiche.map((b, i) => {
      const sel = h("select", { "aria-label": "Raumart" },
        ...LEISTUNGSWERTE.map((r) => h("option", { value: r.id, selected: r.id === b.raumartId }, `${r.name} (${r.m2h} m²/h)`)));
      sel.addEventListener("change", () => {
        const r = LEISTUNGSWERTE.find((y) => y.id === sel.value)!;
        set((y) => { const bb = y.bereiche[i]; const autoName = LEISTUNGSWERTE.some((q) => q.name === bb.name) || !bb.name;
          bb.raumartId = r.id; bb.m2h = r.m2h; if (autoName) bb.name = r.name; }, true);
      });
      return h("div", { class: "bereich" },
        h("div", { class: "bereich-kopf" },
          textFeld({ label: "Bereich", wert: b.name, onChange: (v) => set((y) => (y.bereiche[i].name = v)) }),
          h("button", { class: "icon-knopf", "aria-label": "Bereich löschen", onclick: () => {
            if (b.flaeche > 0 && !confirm(`Bereich „${b.name || "ohne Namen"}“ löschen?`)) return;
            set((y) => y.bereiche.splice(i, 1), true);
          } }, "×"),
        ),
        h("div", { class: "feld" }, h("label", {}, "Raumart"), h("div", { class: "eingabe" }, sel)),
        h("div", { class: "reihe3" },
          zahlFeld({ label: "Fläche", wert: b.flaeche, einheit: "m²", onChange: (v) => set((y) => (y.bereiche[i].flaeche = v)) }),
          zahlFeld({ label: "Leistung", wert: b.m2h, einheit: "m²/h", onChange: (v) => set((y) => (y.bereiche[i].m2h = v)) }),
          zahlFeld({ label: "pro Woche", wert: b.proWoche, einheit: "×", onChange: (v) => set((y) => (y.bereiche[i].proWoche = v)) }),
        ),
        h("p", { class: "bereich-std zahl", "data-std": "1" }),
      );
    }));
    zeichne();
  }

  const loeschen = () => {
    if (!confirm("Objekt wirklich löschen?")) return;
    store.update((s) => (s.objekte = s.objekte.filter((y) => y.id !== id)));
    nav.oeffneObjekt(null);
  };

  const view = h("div", { class: "screen" },
    h("header", { class: "kopf mit-zurueck" },
      h("button", { class: "zurueck", onclick: () => nav.oeffneObjekt(null) }, "‹ Objekte"),
      h("h1", {}, "Objekt")),
    ergebnisBox,
    h("details", { class: "gruppe", open: true },
      h("summary", {}, "Kunde"),
      textFeld({ label: "Kunde", wert: o.kunde, auto: "organization", onChange: (v) => set((y) => (y.kunde = v)) }),
      textFeld({ label: "Objekt / Adresse", wert: o.adresse, onChange: (v) => set((y) => (y.adresse = v)) }),
    ),
    h("details", { class: "gruppe", open: true },
      h("summary", {}, "Bereiche"),
      zeilenBox,
      h("button", { class: "knopf zweit", onclick: () => { set((y) => y.bereiche.push(neuerBereich())); zeichneBereiche(); haptik(); } }, "+ Bereich"),
    ),
    h("details", { class: "gruppe" },
      h("summary", {}, "Anfahrt und Zuschläge"),
      zahlFeld({ label: "Anfahrt je Einsatz (netto)", wert: o.anfahrtJeEinsatz, einheit: "€", onChange: (v) => set((y) => (y.anfahrtJeEinsatz = v)) }),
      zahlFeld({ label: "Einsätze pro Woche", wert: o.einsaetzeProWoche, einheit: "×", onChange: (v) => set((y) => (y.einsaetzeProWoche = v)) }),
      zahlFeld({ label: "Sonderzuschlag (z. B. Nacht, Wochenende)", wert: o.zuschlag, pct: true, onChange: (v) => set((y) => (y.zuschlag = v)) }),
    ),
    h("button", { class: "knopf gefahr", onclick: loeschen }, "Objekt löschen"),
  );
  zeichneBereiche();
  return view;
}
