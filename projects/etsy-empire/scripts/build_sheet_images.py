#!/usr/bin/env python3
"""Listingképek a táblázat-termékekhez (2000x2000, HTML -> Playwright).

python3 scripts/build_sheet_images.py <slug>
Bemenet: termekek/<slug>/screens/*.png (valódi LibreOffice-render, sheet_screens.py)
         termekek/<slug>/listing.json  ("kepek": [{"tipus", "felirat", "alfelirat", "screen"}...], "tabs")
Kimenet: termekek/<slug>/kepek/NN-*.jpg  + az utolsó kép a szerkesztetlen valós képernyőkép.
"""
import json, sys, subprocess, tempfile, html
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sheet_themes import THEMES, css as theme_css

ROOT = Path(__file__).resolve().parent.parent
slug = sys.argv[1]
P = ROOT / "termekek" / slug
L = json.loads((P / "listing.json").read_text())
cfg = L["kepek_terv"]
out = P / "kepek"
out.mkdir(exist_ok=True)
S = P / "screens"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:2000px;height:2000px;background:#F6F1E9;font-family:Inter,sans-serif;color:#22393C;overflow:hidden;position:relative}
.top{padding:120px 120px 0}
h1{font-size:118px;line-height:1.02;font-weight:800;letter-spacing:-2px;color:#2F5D62}
h2{font-size:96px;line-height:1.05;font-weight:800;letter-spacing:-1.5px;color:#2F5D62}
.sub{font-size:50px;margin-top:28px;color:#5B6B6D;font-weight:500}
.badge{display:inline-block;background:#D9A441;color:#fff;font-weight:800;font-size:42px;padding:18px 38px;border-radius:60px;margin-top:40px;letter-spacing:1px}
.badge.dark{background:#2F5D62}
.shot{position:absolute;left:120px;right:120px;background:#fff;border-radius:28px;box-shadow:0 30px 80px rgba(34,57,60,.22);overflow:hidden;display:flex;align-items:flex-start;justify-content:center}
.shot img{width:100%;display:block;object-fit:contain;object-position:top}
.laptop{position:absolute;left:90px;bottom:250px;width:1500px}
.laptop .scr{background:#1E2A2C;border-radius:36px 36px 0 0;padding:34px 34px 40px}
.laptop .scr div{background:#fff;height:900px;overflow:hidden;border-radius:6px}
.laptop .scr img{width:100%}
.laptop .base{height:56px;background:linear-gradient(#D5D9DA,#AEB4B6);margin:0 -90px;border-radius:0 0 50px 50px}
.phone{position:absolute;right:110px;bottom:170px;width:520px;height:1020px;background:#1E2A2C;border-radius:80px;padding:26px;box-shadow:0 30px 70px rgba(0,0,0,.3)}
.phone div{background:#fff;width:100%;height:100%;border-radius:58px;overflow:hidden}
.phone img{height:100%;object-fit:cover;object-position:left top}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:26px 40px;padding:70px 120px 0}
.tab{background:#fff;border-radius:22px;padding:30px 36px;font-size:44px;font-weight:700;color:#2F5D62;box-shadow:0 8px 24px rgba(34,57,60,.08);display:flex;gap:24px;align-items:center}
.tab span{width:58px;height:58px;border-radius:50%;background:#2F5D62;color:#fff;font-size:30px;display:flex;align-items:center;justify-content:center;flex:none}
.tab small{display:block;font-size:31px;font-weight:500;color:#5B6B6D;margin-top:4px}
.steps{padding:80px 120px 0;display:flex;flex-direction:column;gap:46px}
.step{background:#fff;border-radius:30px;padding:56px 60px;display:flex;gap:50px;align-items:center;box-shadow:0 10px 30px rgba(34,57,60,.08)}
.step b{width:140px;height:140px;border-radius:50%;background:#D9A441;color:#fff;font-size:80px;display:flex;align-items:center;justify-content:center;flex:none}
.step h3{font-size:60px;color:#2F5D62}
.step p{font-size:40px;color:#5B6B6D;margin-top:12px;line-height:1.3}
.foot{position:absolute;left:0;right:0;bottom:60px;text-align:center;font-size:34px;color:#8A9799;font-weight:600;letter-spacing:2px}
"""


TH = THEMES[slug]
CSS = theme_css(CSS, slug) + "h1,h2,.step h3{" + TH["head_css"] + "}"


def page(body):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{TH['deco']}<div style='position:absolute;inset:0'>{body}</div><div class='foot'>AURELIAVENN</div></body></html>"


def esc(s):
    return html.escape(s or "")


CROPDIR = Path(tempfile.mkdtemp())


def img(name, crop=None):
    if not crop:
        return (S / name).resolve().as_uri()
    im = Image.open(S / name)
    w, h = im.size
    c = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    q = CROPDIR / f"{abs(hash((name, tuple(crop))))}.png"
    c.save(q)
    return q.as_uri()


def build(k, i):
    t = k["tipus"]
    f, sub = esc(k.get("felirat")), esc(k.get("alfelirat"))
    if t == "cover":
        return page(f"<div class='top'><h1>{f}</h1><div class='sub'>{sub}</div>"
                    f"<div class='badge'>GOOGLE SHEETS + EXCEL</div> <div class='badge dark'>INSTANT DOWNLOAD</div></div>"
                    f"<div class='laptop'><div class='scr'><div><img src='{img(k['screen'])}'></div></div><div class='base'></div></div>"
                    f"<div class='phone'><div><img src='{img(k.get('phone', k['screen']))}'></div></div>")
    if t == "tabs":
        cells = "".join(f"<div class='tab'><span>{n + 1}</span><div>{esc(a)}<small>{esc(b)}</small></div></div>"
                        for n, (a, b) in enumerate(L["tabs"]))
        return page(f"<div class='top'><h2>{f}</h2><div class='sub'>{sub}</div></div><div class='grid'>{cells}</div>")
    if t == "screen":
        top = k.get("top", 520)
        return page(f"<div class='top'><h2>{f}</h2><div class='sub'>{sub}</div></div>"
                    f"<div class='shot' style='top:{top}px;max-height:{1880 - top}px'><img style='max-height:{1880 - top}px' src='{img(k['screen'], k.get('crop'))}'></div>")
    if t == "steps":
        st = "".join(f"<div class='step'><b>{n + 1}</b><div><h3>{esc(a)}</h3><p>{esc(b)}</p></div></div>" for n, (a, b) in enumerate(k["lepesek"]))
        return page(f"<div class='top'><h2>{f}</h2><div class='sub'>{sub}</div></div><div class='steps'>{st}</div>")
    raise SystemExit("ismeretlen tipus " + t)


NODE = """
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2000,height:2000}});
for(const [h,o] of JSON.parse(process.argv[1])){await p.goto('file://'+h);await p.waitForTimeout(300);await p.screenshot({path:o});}await b.close();})();
"""

with tempfile.TemporaryDirectory() as td:
    jobs = []
    for i, k in enumerate(cfg, 1):
        h = Path(td) / f"{i:02d}.html"
        h.write_text(build(k, i))
        jobs.append([str(h), str(Path(td) / f"{i:02d}.png")])
    subprocess.run(["node", "-e", NODE, json.dumps(jobs)], check=True)
    for i, (k, (_, png)) in enumerate(zip(cfg, jobs), 1):
        Image.open(png).convert("RGB").save(out / f"{i:02d}-{k['nev']}.jpg", quality=88, optimize=True)
# szerkesztetlen valós képernyőkép (Etsy 2026-10-22): a Dashboard-render fehér négyzetre téve, felirat nélkül
raw = Image.open(S / L["valos_kepernyokep"]).convert("RGB")
side = max(raw.size)
sq = Image.new("RGB", (side, side), "white")
sq.paste(raw, ((side - raw.width) // 2, (side - raw.height) // 2))
sq = sq.resize((2000, 2000), Image.LANCZOS) if side < 2000 else sq
n = len(cfg) + 1
sq.save(out / f"{n:02d}-real-screenshot.jpg", quality=90)
for p in sorted(out.glob("*.jpg")):
    print(p.name, Image.open(p).size, round(p.stat().st_size / 1024), "KB")
