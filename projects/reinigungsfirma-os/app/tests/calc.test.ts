import { berechneStundensatz, berechneObjekt, beispielObjekt, STUNDENSATZ_BEISPIEL } from "../src/calc";

const r2 = (v: number) => Math.round(v * 100) / 100;

describe("Stundensatz (Excel-Kit Referenz)", () => {
  it("Beispielwerte → 29,75 €/h netto", () => {
    const r = berechneStundensatz(STUNDENSATZ_BEISPIEL);
    expect(r2(r.netto)).toBe(29.75);
    expect(r2(r.brutto)).toBe(35.4);
    expect(STUNDENSATZ_BEISPIEL.gemeinkostenMonat).toBe(2000);
  });
  it("Null-Eingaben ohne NaN/Infinity", () => {
    const r = berechneStundensatz({ ...STUNDENSATZ_BEISPIEL, arbeitstage: 0, verrechenbareStunden: 0 });
    expect(Number.isFinite(r.netto)).toBe(true);
  });
});

describe("Objektkalkulation (Excel-Kit Referenz)", () => {
  it("360 m² Büro → 1 046,71 €/Monat, 2,91 €/m²", () => {
    const satz = berechneStundensatz(STUNDENSATZ_BEISPIEL).netto;
    const e = berechneObjekt(beispielObjekt(), satz, 0.19);
    expect(e.flaeche).toBe(360);
    expect(r2(e.nettoMonat)).toBe(1046.71);
    expect(r2(e.preisJeM2)).toBe(2.91);
  });
  it("Zuschlag wirkt nur auf Reinigungskosten, nicht auf Anfahrt", () => {
    const o = { ...beispielObjekt(), zuschlag: 0.1 };
    const e0 = berechneObjekt(beispielObjekt(), 30, 0.19);
    const e1 = berechneObjekt(o, 30, 0.19);
    expect(r2(e1.nettoMonat - e0.nettoMonat)).toBe(r2(e0.kostenMonat * 0.1));
  });
});
