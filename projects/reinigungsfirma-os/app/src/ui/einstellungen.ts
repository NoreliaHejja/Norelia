import * as store from "../store";
import { h, textFeld } from "./dom";
import { RECHTLICHES } from "../rechtliches";

export function einstellungenScreen(): HTMLElement {
  const s = store.get();
  const f = s.firma;
  const setF = (k: keyof store.Firma) => (v: string) => store.update((x) => (x.firma[k] = v));

  const land = h("select", { id: "land" },
    ...(["DE", "AT", "CH"] as store.Land[]).map((l) =>
      h("option", { value: l, selected: s.land === l }, { DE: "Deutschland (19 %)", AT: "Österreich (20 %)", CH: "Schweiz (8,1 %)" }[l])));
  land.addEventListener("change", () => store.update((x) => (x.land = land.value as store.Land)));

  const rechtlich = (k: keyof typeof RECHTLICHES) => {
    const dlg = h("dialog", { class: "text-dialog" },
      h("div", { class: "text-inhalt" }, ...RECHTLICHES[k].map((p) => (p.startsWith("# ") ? h("h2", {}, p.slice(2)) : h("p", {}, p)))),
      h("button", { class: "knopf", onclick: () => dlg.close() }, "Schließen"));
    dlg.addEventListener("close", () => dlg.remove());
    document.body.append(dlg); dlg.showModal();
  };

  return h("div", { class: "screen" },
    h("header", { class: "kopf" }, h("h1", {}, "Einstellungen")),
    h("details", { class: "gruppe", open: true },
      h("summary", {}, "Land und Mehrwertsteuer"),
      h("div", { class: "feld" }, h("label", { for: "land" }, "Land"), h("div", { class: "eingabe" }, land)),
    ),
    h("details", { class: "gruppe" },
      h("summary", {}, "Ihre Firma (für das Angebot)"),
      textFeld({ label: "Firmenname", wert: f.name, auto: "organization", onChange: setF("name") }),
      textFeld({ label: "Straße, Nr.", wert: f.strasse, auto: "street-address", onChange: setF("strasse") }),
      textFeld({ label: "PLZ, Ort", wert: f.plzOrt, onChange: setF("plzOrt") }),
      textFeld({ label: "Telefon", wert: f.telefon, typ: "tel", auto: "tel", onChange: setF("telefon") }),
      textFeld({ label: "E-Mail", wert: f.email, typ: "email", auto: "email", onChange: setF("email") }),
      textFeld({ label: "USt-IdNr. / Steuernummer", wert: f.ustId, onChange: setF("ustId") }),
    ),
    h("details", { class: "gruppe" },
      h("summary", {}, "Pro"),
      h("p", {}, s.pro ? "Pro ist aktiv." : "Sie nutzen die kostenlose Version."),
      h("button", { class: "knopf zweit", disabled: true }, "Käufe wiederherstellen"),
    ),
    h("details", { class: "gruppe" },
      h("summary", {}, "Rechtliches"),
      h("div", { class: "link-liste" },
        h("button", { class: "link", onclick: () => rechtlich("impressum") }, "Impressum"),
        h("button", { class: "link", onclick: () => rechtlich("datenschutz") }, "Datenschutzerklärung"),
        h("button", { class: "link", onclick: () => rechtlich("hinweis") }, "Haftungsausschluss"),
      ),
    ),
    h("details", { class: "gruppe" },
      h("summary", {}, "Daten"),
      h("p", { class: "klein" }, "Alle Daten liegen nur auf diesem Gerät. Es gibt kein Konto und keinen Server."),
      h("button", { class: "knopf gefahr", onclick: () => { if (confirm("Alle Eingaben und Objekte löschen?")) { store.reset(); location.reload(); } } }, "Alle Daten löschen"),
    ),
    h("p", { class: "klein zentriert" }, "Reinigungs-Kalkulator · Version 0.1.0"),
  );
}
