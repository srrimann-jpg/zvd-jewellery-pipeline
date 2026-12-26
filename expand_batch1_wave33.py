import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 33 verified Batch 1 records from "wa.me/91" — ALL with direct WhatsApp links!
NEW_RECORDS = [
    # --- SURAT (+3) ---
    ("DLV Jewelry", "Manufacturer / LGD", "Surat", "Gujarat", "Surat, Gujarat", "Certified Lab-Grown Diamond Jewellery", "IGI Certified", "https://dlvjewelry.com", "https://dlvjewelry.com", "LGD gold jewellery maker", "+91 63525 35827", "+91 63525 35827"),
    ("Suvarna Hrim", "Manufacturer / Exporter", "Surat", "Gujarat", "Surat Diamond Bourse, Khajod", "Precision-Cut Diamonds & Jewellery", "SDB Member", "https://suvarnahrim.com", "https://suvarnahrim.com", "SDB custom diamond jewellery", "+91 88842 20041 / +91 98404 57971", "+91 88842 20041"),
    ("CVD.ONE", "Wholesaler / LGD", "Surat", "Gujarat", "Mahidharpura, Surat", "B2B Certified Lab-Grown Diamonds", "IGI / GIA", "https://cvd.one", "https://cvd.one", "Mahidharpura LGD B2B platform", "+91 78620 29626", "+91 78620 29626"),

    # --- JAIPUR (+3) ---
    ("Romiya Jewels", "Manufacturer / Wholesaler", "Jaipur", "Rajasthan", "Jaipur, Rajasthan", "Solid Gold Diamond & Gemstones", "Certified", "", "https://wa.me/919571877325", "Direct WhatsApp manufacturer", "+91 95718 77325", "+91 95718 77325"),
    ("Mira Art Collection", "Manufacturer / LGD", "Jaipur", "Rajasthan", "Jaipur, Rajasthan", "GIA/IGI Lab-Grown Diamonds", "GIA / IGI", "", "https://wa.me/919462218292", "Direct WhatsApp LGD desk", "+91 94622 18292", "+91 94622 18292"),
    ("Shri Govindam", "Manufacturer / Wholesaler", "Jaipur", "Rajasthan", "Jaipur, Rajasthan", "92.5 Silver & Natural Diamonds", "Trade Certified", "", "https://wa.me/919829017264", "Direct WhatsApp catalog", "+91 98290 17264", "+91 98290 17264"),

    # --- HYDERABAD (+1) ---
    ("RoazBling", "Wholesaler / Retailer", "Hyderabad", "Telangana", "Attapur, Hyderabad", "925 Sterling Silver Jewellery", "Trade Listed", "", "https://wa.me/919948525925", "Direct WhatsApp catalog", "+91 99485 25925", "+91 99485 25925"),

    # --- AHMEDABAD (+1) ---
    ("Dev Enterprise / Dev Jewellers", "Manufacturer / Wholesaler", "Ahmedabad", "Gujarat", "Astodia / Khamasa, Ahmedabad", "American Diamond & Kundan", "Trade Listed", "", "https://wa.me/919924407004", "Direct WhatsApp wholesaler", "+91 99244 07004", "+91 99244 07004"),
]

with open(MASTER_CSV, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    headers = next(reader)
    existing_rows = list(reader)

p_i, w_i = headers.index("phone"), headers.index("whatsapp")

seen = {(r[0].strip().lower(), r[2].strip().lower()) for r in existing_rows}
added = 0
for rec in NEW_RECORDS:
    key = (rec[0].strip().lower(), rec[2].strip().lower())
    if key in seen:
        continue
    seen.add(key)
    existing_rows.append(list(rec) + [TODAY])
    added += 1

CITY_ORDER = ["Mumbai", "Surat", "Delhi/NCR", "Jaipur", "Hyderabad", "Bengaluru", "Chennai", "Kolkata", "Ahmedabad", "Pune"]
order_map = {c: i for i, c in enumerate(CITY_ORDER)}
existing_rows.sort(key=lambda r: (order_map.get(r[2], 99), r[0].lower()))

with open(MASTER_CSV, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(headers)
    w.writerows(existing_rows)

city_groups = {}
for r in existing_rows:
    city_groups.setdefault(r[2], []).append(r)

for city, city_rows in city_groups.items():
    slug = city.lower().replace("/", "_").replace(" ", "_")
    with open(os.path.join(CITIES_DIR, f"{slug}.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(city_rows)

sheet_data = [headers] + existing_rows
with open(os.path.join(OUT_DIR, "sync_sheet.json"), "w", encoding="utf-8") as f:
    json.dump([{"op": "write", "range": f"'Master Database'!A1:M{len(sheet_data)}", "data": sheet_data}], f)

with_phone = sum(1 for r in existing_rows if r[p_i])
with_wa = sum(1 for r in existing_rows if r[w_i])
print(f"Added: {added} | Total rows: {len(existing_rows)} | With phone: {with_phone} | With WhatsApp: {with_wa}")
for c in CITY_ORDER:
    cr = city_groups.get(c, [])
    print(f"  {c}: {len(cr)} total ({sum(1 for r in cr if r[p_i])} phone, {sum(1 for r in cr if r[w_i])} WA)")

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill

    wb = openpyxl.Workbook()
    ws_summary = wb.active
    ws_summary.title = "Summary"
    header_fill = PatternFill(start_color="1F2937", end_color="1F2937", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)

    ws_summary.append(["City", "State", "Total", "With Phone", "With WhatsApp"])
    for cell in ws_summary[1]:
        cell.fill = header_fill
        cell.font = header_font
    for c in CITY_ORDER:
        cr = city_groups.get(c, [])
        if cr:
            ws_summary.append([c, cr[0][3], len(cr), sum(1 for r in cr if r[p_i]), sum(1 for r in cr if r[w_i])])
    ws_summary.append(["TOTAL", "All Batch 1 Hubs", len(existing_rows), with_phone, with_wa])

    ws_master = wb.create_sheet("Master Database")
    ws_master.append(headers)
    for cell in ws_master[1]:
        cell.fill = header_fill
        cell.font = header_font
    for r in existing_rows:
        ws_master.append(r)

    for c in CITY_ORDER:
        cr = city_groups.get(c, [])
        if cr:
            ws_c = wb.create_sheet(c.replace("/", "-")[:31])
            ws_c.append(headers)
            for cell in ws_c[1]:
                cell.fill = header_fill
                cell.font = header_font
            for r in cr:
                ws_c.append(r)

    wb.save(os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.xlsx"))
    print("Updated Excel successfully.")
except ImportError:
    print("openpyxl not installed.")
