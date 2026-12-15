import { h } from "./dom";

// v0.1: Pro-Hinweis. v0.2: Kauf über Apple In-App-Purchase / Google Play Billing.
export function zeigeProDialog(grund: string): void {
  const dlg = h("dialog", { class: "pro-dialog", "aria-labelledby": "pro-titel" },
    h("h2", { id: "pro-titel" }, "Reinigungs-Kalkulator Pro"),
    h("p", { class: "pro-grund" }, grund + " ist eine Pro-Funktion."),
    h("ul", {},
      h("li", {}, "Unbegrenzt viele Objekte"),
      h("li", {}, "PDF-Angebot mit Ihrem Logo"),
      h("li", {}, "Eigene Leistungswerte speichern"),
    ),
    h("p", { class: "pro-preis zahl" }, "9,99 € / Monat · 79 € / Jahr"),
    h("p", { class: "klein" }, "Der Kauf über den App Store / Google Play wird in Kürze freigeschaltet."),
    h("button", { class: "knopf", onclick: () => dlg.close() }, "Schließen"),
  );
  dlg.addEventListener("close", () => dlg.remove());
  document.body.append(dlg);
  dlg.showModal();
}
