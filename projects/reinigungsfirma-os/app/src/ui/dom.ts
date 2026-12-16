type Attrs = Record<string, string | number | boolean | EventListener | undefined>;
type Child = Node | string | null | undefined | false;

export function h<K extends keyof HTMLElementTagNameMap>(tag: K, attrs: Attrs = {}, ...children: Child[]): HTMLElementTagNameMap[K] {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v === undefined || v === false) continue;
    if (k.startsWith("on") && typeof v === "function") el.addEventListener(k.slice(2), v as EventListener);
    else if (k === "class") el.className = String(v);
    else if (v === true) el.setAttribute(k, "");
    else el.setAttribute(k, String(v));
  }
  for (const c of children) if (c !== null && c !== undefined && c !== false) el.append(c);
  return el;
}

let feldNr = 0;

/** Zahlenfeld mit Label, Einheit und Hinweis. `pct`: Anzeige in %, gespeichert als Anteil. */
export function zahlFeld(opts: {
  label: string; wert: number; einheit?: string; hinweis?: string; pct?: boolean; schritt?: number;
  onChange: (v: number) => void;
}): HTMLElement {
  const id = "f" + ++feldNr;
  const anzeige = opts.pct ? +(opts.wert * 100).toFixed(2) : opts.wert;
  const input = h("input", {
    id, type: "text", inputmode: "decimal", value: String(anzeige).replace(".", ","),
    autocomplete: "off", "aria-describedby": (opts.hinweis ? id + "h " : "") + id + "e",
  });
  const fehler = h("p", { class: "fehler", id: id + "e", role: "alert" });
  input.addEventListener("input", () => {
    const roh = input.value.replace(/\s/g, "").replace(/\.(?=\d{3}(\D|$))/g, "").replace(",", ".");
    const v = roh === "" ? 0 : Number(roh);
    const ok = Number.isFinite(v) && v >= 0;
    input.toggleAttribute("aria-invalid", !ok);
    fehler.textContent = ok ? "" : "Bitte eine Zahl eingeben, z. B. 12,50. Es wird mit dem letzten gültigen Wert gerechnet.";
    if (ok) opts.onChange(opts.pct ? v / 100 : v);
  });
  input.addEventListener("focus", () => input.select());
  return h("div", { class: "feld" },
    h("label", { for: id }, opts.label),
    h("div", { class: "eingabe" }, input, opts.einheit || opts.pct ? h("span", { class: "einheit" }, opts.pct ? "%" : opts.einheit!) : null),
    opts.hinweis ? h("p", { class: "hinweis", id: id + "h" }, opts.hinweis) : null,
    fehler,
  );
}

export function textFeld(opts: { label: string; wert: string; typ?: string; auto?: string; onChange: (v: string) => void }): HTMLElement {
  const id = "f" + ++feldNr;
  const input = h("input", { id, type: opts.typ ?? "text", value: opts.wert, autocomplete: opts.auto ?? "off" });
  input.addEventListener("input", () => opts.onChange(input.value));
  return h("div", { class: "feld" }, h("label", { for: id }, opts.label), h("div", { class: "eingabe" }, input));
}

export function bon(titel: string, zeilen: [string, string, boolean?][], fuss?: string): HTMLElement {
  return h("section", { class: "bon", "aria-live": "polite" },
    h("p", { class: "bon-titel" }, titel),
    ...zeilen.map(([k, v, stark]) => h("div", { class: "bon-zeile" + (stark ? " stark" : "") }, h("span", {}, k), h("span", { class: "zahl" }, v))),
    fuss ? h("p", { class: "bon-fuss" }, fuss) : null,
  );
}

export function haptik(): void {
  try { navigator.vibrate?.(8); } catch { /* nicht verfügbar */ }
}
