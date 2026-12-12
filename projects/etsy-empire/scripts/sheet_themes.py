"""Táblázat-termékek külön dizájnja (Nóra, 2026-12-08: „legyen más-más design a 3 plannerhez”).
Közös: build_sheets.py (xlsx), build_sheet_images.py (listingképek), build_sheet_pdf.py (vevői PDF).
"""

THEMES = {
    # Könyvelés: sötétkék + korall, letisztult üzleti
    "small-business-bookkeeping-spreadsheet": dict(
        brand="1F3A5F", accent="E07A5F", light="E8EEF6", input="FDF3EE", calc="F2F4F7", tab="9DB2CC",
        series2="E07A5F", bg="#EEF2F7", ink="#1B2B3F", muted="#5A6B80", xl_font="Calibri",
        head_css="font-family:'Inter Display',Inter,sans-serif;font-weight:800;letter-spacing:-2px",
        deco="<div style='position:absolute;left:0;right:0;top:0;height:36px;background:#1F3A5F'></div>"
             "<div style='position:absolute;left:0;width:520px;top:36px;height:14px;background:#E07A5F'></div>"),
    # Takarítás: friss türkiz + citromsárga, buborékok
    "cleaning-business-bookkeeping-spreadsheet": dict(
        brand="0E7C86", accent="F2C14E", light="E3F4F5", input="FFFBEA", calc="F1F6F6", tab="7FC4CA",
        series2="F2C14E", bg="#EAF7F7", ink="#0B3B40", muted="#4F7477", xl_font="Arial",
        head_css="font-family:'Inter Display',Inter,sans-serif;font-weight:900;letter-spacing:-1.5px",
        deco="<div style='position:absolute;right:-200px;bottom:-200px;width:620px;height:620px;border-radius:50%;background:#CDEDEF'></div>"
             "<div style='position:absolute;left:70px;bottom:50px;width:90px;height:90px;border-radius:50%;background:#F2C14E;opacity:.6'></div>"
             "<div style='position:absolute;left:190px;bottom:110px;width:46px;height:46px;border-radius:50%;border:7px solid #0E7C86;opacity:.35'></div>"),
    # Esküvő: mályva + pezsgőarany, serif, vékony keret
    "wedding-planner-spreadsheet": dict(
        brand="7D4E5E", accent="C9A27E", light="F5EAEC", input="FFF8F3", calc="F6F2F1", tab="D9B8C1",
        series2="E3C9CF", bg="#FBF5F2", ink="#4A2F38", muted="#8A6F77", xl_font="Georgia",
        head_css="font-family:Caladea,'DejaVu Serif',serif;font-weight:700;letter-spacing:0",
        deco="<div style='position:absolute;inset:40px;border:3px solid #C9A27E;border-radius:6px'></div>"
             "<div style='position:absolute;inset:56px;border:1px solid #C9A27E;border-radius:4px'></div>"),
}

OLD = {"#2F5D62": "brand", "#D9A441": "accent", "#F6F1E9": "bg", "#22393C": "ink", "#5B6B6D": "muted", "#FFF9EC": "input"}


def css(text, slug):
    """A régi (petrol/arany) színkódok cseréje a termék témájára."""
    t = THEMES[slug]
    for old, key in OLD.items():
        v = t[key]
        text = text.replace(old, v if v.startswith("#") else "#" + v)
    return text
