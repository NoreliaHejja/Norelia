// Lokaler Speicher – alle Daten bleiben auf dem Gerät (kein Konto, kein Server).
// Später in der nativen App: Capacitor Preferences als Backend (gleiche Schnittstelle).
import { STUNDENSATZ_BEISPIEL, GEMEINKOSTEN_BEISPIEL, type StundensatzInput, type Objekt } from "./calc";

export type Land = "DE" | "AT" | "CH";
export const MWST: Record<Land, number> = { DE: 0.19, AT: 0.2, CH: 0.081 };

export interface Firma {
  name: string; strasse: string; plzOrt: string; telefon: string; email: string; ustId: string;
  logo: string; // data-URL, optional
}

export interface AppState {
  version: 1;
  land: Land;
  stundensatz: StundensatzInput;
  gemeinkosten: { name: string; betrag: number }[];
  objekte: Objekt[];
  firma: Firma;
  pro: boolean;          // wird in v0.2 durch den Store-Kauf (IAP) gesetzt
  onboarded: boolean;
}

const KEY = "rk.state.v1";
export const FREI_OBJEKTE = 1;

export function defaultState(): AppState {
  return {
    version: 1,
    land: "DE",
    stundensatz: { ...STUNDENSATZ_BEISPIEL },
    gemeinkosten: GEMEINKOSTEN_BEISPIEL.map((g) => ({ ...g })),
    objekte: [],
    firma: { name: "", strasse: "", plzOrt: "", telefon: "", email: "", ustId: "", logo: "" },
    pro: false,
    onboarded: false,
  };
}

let state: AppState = load();
const listeners = new Set<() => void>();

function load(): AppState {
  try {
    const raw = localStorage.getItem(KEY);
    if (raw) return { ...defaultState(), ...JSON.parse(raw) };
  } catch { /* privater Modus o. Ä. → Standardwerte */ }
  return defaultState();
}

export function get(): AppState { return state; }

export function update(fn: (s: AppState) => void): void {
  fn(state);
  state.stundensatz.gemeinkostenMonat = state.gemeinkosten.reduce((s, g) => s + (Number(g.betrag) || 0), 0);
  state.stundensatz.mwst = MWST[state.land];
  try { localStorage.setItem(KEY, JSON.stringify(state)); } catch { /* Speicher voll/gesperrt */ }
  listeners.forEach((l) => l());
}

export function subscribe(l: () => void): () => void { listeners.add(l); return () => listeners.delete(l); }

export function reset(): void {
  state = defaultState();
  try { localStorage.removeItem(KEY); } catch { /* egal */ }
  listeners.forEach((l) => l());
}

export function darfNeuesObjekt(): boolean { return state.pro || state.objekte.length < FREI_OBJEKTE; }
