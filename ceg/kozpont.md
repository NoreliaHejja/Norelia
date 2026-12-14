# Központ + 3 projekt-munkamenet (Nóra döntése, 2026-12-14)

**Központ (Nóra nézi):** https://claude.ai/artifact/DJqQTA2k3u1P65Q5rSknuT – privát Artifact.
- Itt látszik a havi bevétel az 1 M Ft-os célhoz mérve, és mindhárom projekt következő lépése.

**3 külön munkamenet, mindegyik csak a saját projektjén dolgozik:**

| Projekt | Hatókör | doc_id |
|---|---|---|
| Könyv | `projects/etsy-empire/books/`, KDP/D2D/B&N csomagok, Reinigungsfirma-könyv (`projects/reinigungsfirma-os/docs/buch/`) | `konyv` |
| Etsy | `projects/aureliavenn-etsy/`, `projects/etsy-empire/` (a könyvek kivételével), `projects/pet-printables/` | `etsy` |
| App · Reinigungsfirma | Reinigungs-Kalkulator app (Google Play + App Store, Knowtech néven), `projects/reinigungsfirma-os/` (landing, Kit, Digistore) | `app` |

A Főnök (az eredeti munkamenet) végzi:
- a heti áttekintést;
- a projektek közötti döntéseket;
- a `ceg/` közös fájlok rendben tartását.

## Frissítési szabály (minden projekt-munkamenet)
1. **Minden munkablokk végén frissítsd a központot.** ArtifactData `update` a következőre: `url` = a központ címe, `collection` = `data/kozpont/projektek`, `doc_id` = a saját azonosítód. Előtte olvasd be (`get`), és add meg az `if_version`-t.
2. **Mezők:**
   - `statusz`: 1–3 szó;
   - `ho_bevetel_ft`: a tárgyhónap **nettó** bevétele Ft-ban; ha ismeretlen, `null`;
   - `bevetel_megj`: honnan jön a szám;
   - `kovetkezo_lepes`: 1–2 mondat;
   - `nora_teendo`: csak az, amit Nórának kell tennie;
   - `frissitve`: ISO idő, Z-vel;
   - `frissitette`: a projekt neve.
3. **Hónapzáráskor:** új sor a `data/kozpont/havi` gyűjteménybe, `doc_id` = `ÉÉÉÉ-HH_<projekt>`, mezők: `{honap: "ÉÉÉÉ-HH", projekt, ft}`.
4. **Csak valós szám kerülhet be:** amit egy forrás (Etsy, KDP, Digistore, Nóra) igazol. Becslést ne írj be.
5. **Git:** a `claude/agent-system-hierarchy-dtlwmn` branchre pushold. Push előtt: `git fetch origin <branch> && git merge --no-edit FETCH_HEAD`.
6. **Napló:** minden döntés és eredmény menjen a `ceg/naplo.md`-be is.
7. **Ami nem a te projekted:** ne nyúlj hozzá. Írd be a `nora_teendo`-ba vagy jelezd Nórának, hogy a Főnök döntse el.
