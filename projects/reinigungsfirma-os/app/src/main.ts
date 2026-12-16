import "./styles.css";
import { h } from "./ui/dom";
import { rechnerScreen } from "./ui/rechner";
import { objektListe, objektDetail } from "./ui/objekte";
import { angeboteScreen } from "./ui/angebote";
import { einstellungenScreen } from "./ui/einstellungen";

type Tab = "rechner" | "objekte" | "angebote" | "einstellungen";

const ICONS: Record<Tab, string> = {
  rechner: '<path d="M7 3h10a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2Zm1 3v3h8V6H8Zm0 6v2h2v-2H8Zm3 0v2h2v-2h-2Zm3 0v5h2v-5h-2Zm-6 3v2h2v-2H8Zm3 0v2h2v-2h-2Z"/>',
  objekte: '<path d="M4 21V5l8-3 8 3v16h-6v-5h-4v5H4Zm4-13v2h2V8H8Zm6 0v2h2V8h-2Zm-6 4v2h2v-2H8Zm6 0v2h2v-2h-2Z"/>',
  angebote: '<path d="M6 2h9l5 5v13a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2Zm8 1.5V8h4.5L14 3.5ZM8 12v2h8v-2H8Zm0 4v2h5v-2H8Z"/>',
  einstellungen: '<path d="M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7Zm8.6 4.9-.1-2.8 2-1.6-2-3.4-2.4.9a8 8 0 0 0-2.4-1.4L15.3 2h-4l-.4 2.5c-.9.3-1.7.8-2.4 1.4l-2.4-.9-2 3.4 2 1.6-.1 2.8-2 1.6 2 3.4 2.4-.9c.7.6 1.5 1.1 2.4 1.4l.4 2.5h4l.4-2.5c.9-.3 1.7-.8 2.4-1.4l2.4.9 2-3.4-2-1.6Z"/>',
};
const LABEL: Record<Tab, string> = { rechner: "Rechner", objekte: "Objekte", angebote: "Angebote", einstellungen: "Einstellungen" };

let tab: Tab = "rechner";
let offenesObjekt: string | null = null;
const main = h("main", { id: "inhalt" });

const nav = {
  oeffneObjekt(id: string | null) {
    // Detailansicht als eigener Verlaufseintrag: System-Zurück (Android-Geste, Browser) führt zur Liste.
    if (id && !offenesObjekt) history.pushState({ objekt: id }, "");
    else if (!id && offenesObjekt && history.state?.objekt) { history.back(); return; }
    offenesObjekt = id; render();
  },
  tab(t: string) {
    if (offenesObjekt && history.state?.objekt) history.replaceState(null, "");
    tab = t as Tab; offenesObjekt = null; render();
  },
};

const tabbar = h("nav", { class: "tabbar", "aria-label": "Hauptnavigation" },
  ...(Object.keys(LABEL) as Tab[]).map((t) => {
    const b = h("button", { class: "tab", "data-tab": t, onclick: () => nav.tab(t) });
    b.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true">${ICONS[t]}</svg><span>${LABEL[t]}</span>`;
    return b;
  }));

function render() {
  let screen: HTMLElement;
  if (tab === "rechner") screen = rechnerScreen();
  else if (tab === "objekte") screen = offenesObjekt ? objektDetail(offenesObjekt, nav) : objektListe(nav);
  else if (tab === "angebote") screen = angeboteScreen(nav);
  else screen = einstellungenScreen();
  main.replaceChildren(screen);
  main.scrollTop = 0;
  tabbar.querySelectorAll<HTMLElement>(".tab").forEach((b) => {
    const aktiv = b.dataset.tab === tab;
    b.classList.toggle("aktiv", aktiv);
    if (aktiv) b.setAttribute("aria-current", "page"); else b.removeAttribute("aria-current");
  });
}

window.addEventListener("popstate", () => {
  if (offenesObjekt) { offenesObjekt = null; render(); }
});

document.getElementById("app")!.append(main, tabbar);
render();
