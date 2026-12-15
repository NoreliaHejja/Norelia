import { berechneObjekt, berechneStundensatz, fmtEur, fmtNum } from "../calc";
import * as store from "../store";
import { h } from "./dom";
import { zeigeProDialog } from "./pro";
import type { Nav } from "./objekte";

// v0.1: Übersicht der Angebotswerte je Objekt. v0.2: PDF-Erstellung + Teilen (Pro).
export function angeboteScreen(nav: Nav & { tab(t: string): void }): HTMLElement {
  const s = store.get();
  const satz = berechneStundensatz(s.stundensatz).netto;
  const inhalt = s.objekte.length
    ? h("ul", { class: "liste" }, ...s.objekte.map((o) => {
        const e = berechneObjekt(o, satz, s.stundensatz.mwst);
        return h("li", { class: "karte statisch" },
          h("span", { class: "karte-titel" }, o.kunde || "Ohne Namen"),
          h("span", { class: "karte-sub" }, `${o.adresse || "–"} · ${fmtNum(e.flaeche)} m²`),
          h("div", { class: "angebot-zahlen" },
            h("span", {}, "netto/Monat", h("b", { class: "zahl" }, fmtEur(e.nettoMonat))),
            h("span", {}, "brutto/Monat", h("b", { class: "zahl" }, fmtEur(e.bruttoMonat))),
            h("span", {}, "€/m²", h("b", { class: "zahl" }, fmtEur(e.preisJeM2))),
          ),
          h("div", { class: "knopf-reihe" },
            h("button", { class: "knopf zweit", onclick: () => { nav.tab("objekte"); nav.oeffneObjekt(o.id); } }, "Bearbeiten"),
            h("button", { class: "knopf", onclick: () => zeigeProDialog("Das PDF-Angebot") }, "PDF-Angebot"),
          ),
        );
      }))
    : h("div", { class: "leer" },
        h("p", {}, "Angebote entstehen aus Ihren Objekten. Legen Sie zuerst ein Objekt an."),
        h("button", { class: "knopf", onclick: () => nav.tab("objekte") }, "Zu den Objekten"));

  return h("div", { class: "screen" },
    h("header", { class: "kopf" }, h("h1", {}, "Angebote")),
    inhalt,
  );
}
