#!/usr/bin/env python3
"""Független szemszám-ellenőrzés (Nóra, 2026-12-02): az angol sorszövegből újraszámolja,
hány szemet FOGYASZT a sor az előzőből és hányat AD KI, és összeveti a pattern.json "count"/"prev" értékeivel.
A builder check()-je csak prev+change==count-ot nézi; ez a szöveget magát ellenőrzi.
  python3 scripts/crochet_count_check.py [horgolas/mintak/<slug> ...]   (alap: mind)
Kimenet soronként: OK / HIBA / KÉZI (ritka szerkezet, kézzel ellenőrizve – lásd horgolas/SZEMSZAM-ELLENORZES.md)."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NUM = {"once": 1, "twice": 2, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}


def n(x):
    return int(x) if x.isdigit() else NUM[x]


def sim(t, prev):
    """(fogyaszt, kiad) vagy None. t: angol sorszöveg (kisbetűs)."""
    m = re.search(r"magic ring[.,](?: ch \d+[^,]*,)? (\d+) (sc|hdc|dc)", t)
    if m and "counts as" not in t: return 0, int(m.group(1))
    m = re.match(r"ch (\d+)\. (sc|hdc) in (?:the )?(2nd|3rd) ch from (?:the )?hook and in each ch across", t)
    if m: return 0, int(m.group(1)) - (1 if m.group(3) == "2nd" else 2)
    m = re.search(r"fold flat and work (\d+) sc through both layers", t)
    if m: return prev, int(m.group(1)) if prev == 2 * int(m.group(1)) else -1  # páratlan szemszám nem hajtható laposra
    if re.search(r"sc2tog, sc in each st across to last 2 sts, sc2tog", t): return prev, prev - 2
    m = re.search(r"sc2tog, sc in the next (\d+) sts?, sc2tog", t)
    if m: return int(m.group(1)) + 4, int(m.group(1)) + 2
    if re.search(r"sc3tog", t) and prev == 3: return 3, 1
    m = re.search(r"sc in the next (\d+) sts, 2 sc in the last st", t)
    if m: return int(m.group(1)) + 1, int(m.group(1)) + 2
    if re.search(r"2 sc in the first st[^.]*, sc in each st across", t): return prev, prev + 1
    m = re.search(r"\*sc in the next (?:(\d+) )?sts?, inc\.?\* repeat (twice|\w+ times)", t)
    if m:
        k = int(m.group(1) or 1); rep = 2 if m.group(2) == "twice" else n(m.group(2).split()[0])
        return rep * (k + 1), rep * (k + 2)
    if re.search(r"(inc|2 (sc|hdc) in) (in )?each st", t): return prev, 2 * prev
    if re.search(r"sc2tog around", t): return prev, prev // 2
    m = re.search(r"\*(?:sc|hdc) in the next (?:(\d+) )?sts?, (inc|2 (?:sc|hdc) in the next st|sc2tog)(?: in the next st)?\.?\* repeat (?:from \* to \* )?(\w+)(?: more)? times?", t)
    if m:
        k = int(m.group(1) or 1); rep = n(m.group(3)) + (1 if "more" in m.group(0) else 0)
        if m.group(2) == "sc2tog": return rep * (k + 2), rep * (k + 1)
        return rep * (k + 1), rep * (k + 2)
    if re.search(r"(sc|hdc) in each st (around|across)", t) and "*" not in t and "skip" not in t: return prev, prev
    return None


def check(folder):
    p = json.loads((folder / "pattern.json").read_text())
    out = []
    for s in p["sections"]:
        prev = None
        for r in s["rows"]:
            t = r.get("en", "").lower(); c = r.get("count")
            if c is None: out.append(("KÉZI", s["title_en"], r.get("label_en"), "nincs szemszám (szegély/összeállítás)")); prev = None; continue
            res = sim(t, r.get("prev", prev) or 0)
            if res is None: out.append(("KÉZI", s["title_en"], r.get("label_en"), t[:70]))
            else:
                cons, prod = res; pv = r.get("prev", prev)
                bad = (pv is not None and cons not in (0, pv)) or prod != c
                out.append(("HIBA" if bad else "OK", s["title_en"], r.get("label_en"), f"előző {pv}, fogyaszt {cons}, kiad {prod}, várt {c}"))
            prev = c
    return out


if __name__ == "__main__":
    dirs = [ROOT / a for a in sys.argv[1:]] or sorted((ROOT / "horgolas" / "mintak").glob("*/"))
    tot = {"OK": 0, "HIBA": 0, "KÉZI": 0}
    for d in dirs:
        for st, sec, lab, msg in check(d):
            tot[st] += 1
            if st != "OK": print(f"{st:4} {d.name:28} {sec[:28]:28} {lab}: {msg}")
    print(tot)
    sys.exit(1 if tot["HIBA"] else 0)
