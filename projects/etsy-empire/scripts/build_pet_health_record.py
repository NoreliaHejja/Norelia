#!/usr/bin/env python3
"""Pet Health Record Binder (kutya + macska, dátum nélküli) – ÚJ IRÁNY sor #3. Csak nyilvántartó/követő oldalak, nincs állatorvosi tanács.
  python3 scripts/build_pet_health_record.py → termekek/pet-health-record-binder/*.html"""
from pathlib import Path
from common import page_head, footer, cover
import build_home_management_system as H

SLUG = "pet-health-record-binder"
NAME = "Pet Health Record Binder"
OUT = Path(__file__).resolve().parent.parent / "termekek" / SLUG
H.NAME = NAME
P, table, lines, checks, field = H.P, H.table, H.lines, H.checks, H.field
MONTHS = H.MONTHS


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pg = [cover(NAME, "Every vet visit, vaccine, medicine, weight and pet-sitter note in one place – for dogs and cats. Undated, so you can start today.",
                "Printable pet records for dogs & cats", "21 pages · US Letter + A4 · Print one set per pet", "cat")]
    pg.append(P("Start here", "What's inside", "book",
                '<p class="subtitle">Print one set for each pet and keep it in a folder with the vet papers. Take it to every vet visit and hand the pet-sitter sheet to anyone caring for your pet.</p>'
                + "".join(f'<div class="step"><div class="num">{i+1}</div><div><b>{t}</b><p>{d}</p></div></div>' for i, (t, d) in enumerate([
                    ("Pet profile", "Photo, ID, microchip, insurance, food and important contacts"),
                    ("Health records", "Vaccinations, parasite prevention, vet visits, medications, allergies, surgeries"),
                    ("Tracking", "Weight log, symptom tracker, monthly care checklist, grooming log"),
                    ("Care & travel", "Pet-sitter sheet, boarding checklist, emergency info card"),
                    ("Costs", "Pet expense log and yearly cost summary")]))
                + '<div class="card warm" style="margin-top:auto"><h3>Good to know</h3><div class="mini">A record-keeping tool only, not veterinary advice. Always follow your veterinarian\'s instructions.</div></div>', "What's inside"))
    pg.append(P("Profile", "My Pet", "cat",
                '<div class="row"><div class="card col" style="height:2.4in;display:flex;align-items:center;justify-content:center;color:var(--sage)">Photo</div>'
                '<div class="col">' + "".join(f'<span class="lbl">{x}</span><div class="wline" style="height:.27in"></div>' for x in ["Name", "Species & breed", "Birthday / adoption day", "Sex · spayed / neutered", "Color & markings"]) + '</div></div>'
                + '<div class="row">' + field("Microchip number") + field("Registration / license") + '</div>'
                + '<div class="row">' + field("Insurance company") + field("Policy number") + '</div>'
                + '<div class="row">' + field("Food brand & amount") + field("Feeding times") + '</div>'
                + '<h3 style="margin:12px 0 6px">Important contacts</h3>' + table(["Who", "Name", "Phone", "Address / notes"], 5, rh=".4in"), "Pet profile"))
    pg.append(P("Records", "Vaccination Record", "check", table(["Vaccine", "Date given", "Vet / clinic", "Batch / lot", "Next due"], 18, widths=["1.6in", ".9in", "", ".9in", ".9in"], rh=".44in"), "Vaccinations"))
    pg.append(P("Records", "Flea, Tick & Worm Prevention", "check",
                table(["Date", "Product", "Dose", "Given by", "Next due"], 20, widths=[".8in", "", ".8in", "1in", ".9in"], rh=".4in"), "Parasite prevention"))
    for k in range(2):
        pg.append(P("Records", "Vet Visit Log", "heart",
                    "".join(f'<div class="card" style="margin-bottom:10px"><div class="row">' + field("Date") + field("Vet / clinic") + field("Weight") + '</div><div class="row">' + field("Reason for visit") + field("Diagnosis") + '</div><div class="row">' + field("Treatment / medicine") + field("Cost") + '</div><div class="row">' + field("Follow-up") + '</div></div>' for _ in range(3)), "Vet visits"))
    pg.append(P("Records", "Medication Log", "check",
                table(["Medicine", "Dose", "How often", "Start", "End", "Prescribed by"], 18, widths=["1.5in", ".7in", ".9in", ".7in", ".7in", ""], rh=".44in"), "Medications"))
    dh = "".join(f'<th class="c" style="font-size:6.5pt;padding:3px 0">{d}</th>' for d in range(1, 32))
    rows = "".join("<tr><td></td>" + "<td class=c></td>" * 31 + "</tr>" for _ in range(8))
    pg.append(P("Tracking", "Daily Medication Tracker", "check",
                '<div class="row" style="margin-bottom:8px">' + field("Month") + field("Pet") + '</div>'
                + f'<table class="tbl" style="--rh:.5in"><thead><tr><th style="width:1.4in">Medicine & time</th>{dh}</tr></thead><tbody>{rows}</tbody></table>'
                + '<div class="card warm" style="margin-top:12px"><h3>Notes</h3>' + lines(5, ".26in") + '</div>', "Medication tracker"))
    pg.append(P("Records", "Allergies, Conditions & Surgeries", "heart",
                '<h3 style="margin:0 0 6px">Allergies & sensitivities</h3>' + table(["Allergy", "Reaction", "Notes"], 5, rh=".4in")
                + '<h3 style="margin:12px 0 6px">Ongoing conditions</h3>' + table(["Condition", "Diagnosed", "Treatment", "Notes"], 5, rh=".4in")
                + '<h3 style="margin:12px 0 6px">Surgeries & procedures</h3>' + table(["Date", "Procedure", "Clinic", "Notes"], 5, rh=".4in"), "Conditions & surgeries"))
    pg.append(P("Tracking", "Weight Log", "scale",
                '<div class="row" style="margin-bottom:8px">' + field("Target weight (from your vet)") + field("Unit: lb / kg") + '</div>'
                + table(["Date", "Weight", "Change", "Body condition / notes"], 22, widths=[".9in", ".9in", ".9in", ""], rh=".36in"), "Weight log"))
    pg.append(P("Tracking", "Symptom Tracker", "heart",
                '<p class="subtitle">Write down anything unusual, so you can show your vet exactly what happened and when.</p>'
                + table(["Date & time", "What I noticed", "Eating / drinking", "Energy", "Action taken"], 16, widths=["1in", "", "1.1in", ".8in", "1.3in"], rh=".46in"), "Symptom tracker"))
    mh = "".join(f'<th class="c">{m[:3]}</th>' for m in MONTHS)
    tasks = ["Flea & tick prevention", "Worm prevention", "Heartworm (dogs)", "Weigh", "Brush teeth", "Trim nails", "Check ears", "Wash bedding", "Clean bowls & toys", "Check ID tag & collar", "Restock food", "Litter deep clean (cats)"]
    rows = "".join(f"<tr><td>{t}</td>" + '<td class="c"><span class="chk"></span></td>' * 12 + "</tr>" for t in tasks)
    rows += ("<tr><td></td>" + '<td class="c"><span class="chk"></span></td>' * 12 + "</tr>") * 3
    pg.append(P("Tracking", "Monthly Care Checklist", "check",
                '<div class="row" style="margin-bottom:8px">' + field("Year") + field("Pet") + '</div>'
                + f'<table class="tbl" style="--rh:.46in"><thead><tr><th style="width:1.8in">Task</th>{mh}</tr></thead><tbody>{rows}</tbody></table>', "Monthly care"))
    pg.append(P("Tracking", "Grooming Log", "check",
                table(["Date", "Bath", "Nails", "Haircut", "Ears / teeth", "Groomer", "Cost"], 22, widths=[".8in", ".55in", ".55in", ".7in", ".9in", "", ".7in"], rh=".36in", center_from=1), "Grooming"))
    pg.append(P("Care", "Pet-Sitter Sheet", "hug",
                '<div class="row">' + field("Pet's name") + field("Owner's phone") + '</div><div class="row">' + field("Vet & emergency vet") + field("Vet phone") + '</div>'
                + '<div class="row"><div class="card col"><h3>Feeding</h3>' + lines(5, ".26in") + '</div><div class="card col"><h3>Medicine</h3>' + lines(5, ".26in") + '</div></div>'
                + '<div class="row" style="margin-top:10px"><div class="card col"><h3>Walks, litter & routine</h3>' + lines(5, ".26in") + '</div><div class="card warm col"><h3>Habits, fears & house rules</h3>' + lines(5, ".26in") + '</div></div>'
                + '<div class="card" style="margin-top:10px"><h3>Where to find things</h3>' + lines(3, ".26in") + '</div>', "Pet-sitter sheet"))
    items = ["Food (enough + 2 days)", "Bowls", "Medicines & instructions", "Vaccination record copy", "Leash, collar & ID tag", "Bed or blanket that smells of home",
             "Favorite toys", "Treats", "Litter & tray (cats)", "Poop bags", "Carrier or crate", "Emergency contacts"]
    pg.append(P("Care", "Boarding & Travel Checklist", "check",
                '<div class="row"><div class="card col"><h3>Pack</h3>' + checks(items, 4) + '</div>'
                '<div class="col"><div class="card"><h3>Before you go</h3>' + checks(["Vaccines up to date", "Book boarding / sitter", "Refill medicines", "Update microchip details", "Print pet-sitter sheet"], 3) + '</div>'
                '<div class="card warm" style="margin-top:10px"><h3>Trip details</h3>' + "".join(f'<span class="lbl">{x}</span><div class="wline" style="height:.26in"></div>' for x in ["Dates", "Where", "Contact"]) + '</div></div></div>', "Boarding & travel"))
    card = ('<div class="card" style="border:2px dashed var(--line);padding:12px 14px"><h3>Pet emergency info</h3>'
            + "".join(f'<span class="lbl">{x}</span><div class="wline" style="height:.24in"></div>' for x in ["Pet name & species", "Owner & phone", "Vet & phone", "Allergies / medicines", "Microchip"]) + '</div>')
    pg.append(P("Care", "Emergency Info Cards", "heart",
                '<p class="subtitle">Cut out, fill in and keep one in your wallet, one on the fridge and one in the car.</p>'
                f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">{card * 4}</div>', "Emergency cards"))
    pg.append(P("Costs", "Pet Expense Log", "cart",
                '<div class="row" style="margin-bottom:8px">' + field("Year") + field("Monthly pet budget") + '</div>'
                + table(["Date", "What", "Category", "Amount"], 22, widths=[".8in", "", "1.4in", ".9in"], rh=".34in"), "Expense log"))
    cats = ["Food", "Treats", "Vet & medicine", "Insurance", "Grooming", "Toys & gear", "Boarding & sitter", "Other"]
    rows = "".join(f"<tr><td>{c}</td>" + "<td></td>" * 12 + "<td></td></tr>" for c in cats) + "<tr><td><b>Total</b></td>" + "<td></td>" * 13 + "</tr>"
    pg.append(P("Costs", "Yearly Cost Summary", "cart",
                f'<table class="tbl" style="--rh:.62in;font-size:7.6pt"><thead><tr><th style="width:1.2in">Category</th>{mh}<th class="c">Year</th></tr></thead><tbody>{rows}</tbody></table>', "Yearly costs"))
    pg.append(P("Memories", "Milestones & Happy Moments", "heart",
                '<div class="row"><div class="card col" style="height:2.6in;display:flex;align-items:center;justify-content:center;color:var(--sage)">Favorite photo</div>'
                '<div class="col">' + "".join(f'<span class="lbl">{x}</span><div class="wline" style="height:.27in"></div>' for x in ["Gotcha day", "First vet visit", "Favorite toy", "Favorite treat", "Funniest habit"]) + '</div></div>'
                + '<div class="card" style="margin-top:12px"><h3>Happy moments</h3>' + lines(12, ".28in") + '</div>', "Milestones"))
    pg.append(P("Notes", "Notes", "book", lines(24, ".33in"), "For personal use only · © AureliaVenn"))
    html = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{NAME}</title><link rel="stylesheet" href="../../assets/base.css"><style>{H.CSS}</style></head><body>{"".join(pg)}</body></html>'
    (OUT / f"{SLUG}.html").write_text(html, encoding="utf-8")
    print("wrote", len(pg), "pages")


if __name__ == "__main__":
    main()
