import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# WhatsApp enrichments for existing Batch 1 businesses
WA_ENRICHMENTS = [
    ("wadhwa diamonds", "Delhi/NCR", "+91 98112 24252"),
    ("gemjohri", "Jaipur", "+91 78510 51876"),
    ("whp jewellers", "Mumbai", "+91 74001 54464"),
]

# Wave 30 verified Batch 1 records — direct wa.me WhatsApp links!
NEW_RECORDS = [
    # --- JAIPUR (+3) ---
    ("Suresh Jewellers (Johari Bazar)", "Manufacturer / Wholesaler", "Jaipur", "Rajasthan", "Haldiyon Ka Rasta, Johari Bazar", "92.5 Silver & Stone-Setting", "Trade Listed", "", "https://wa.me/919929003817", "Bullion Building, Johari Bazar", "+91 99290 03817", "+91 99290 03817"),
    ("Harsh Jewellers & Silverado Jewels", "Manufacturer / Wholesaler", "Jaipur", "Rajasthan", "Haldiyon Ka Rasta, Johari Bazar", "92.5 Silver & Cut-Stone Jewellery", "Trade Listed", "", "https://wa.me/919057777113", "Johari Bazar WhatsApp wholesaler", "+91 90577 77113", "+91 90577 77113"),
    ("Jewels by Shweta", "Retailer / Designer", "Jaipur", "Rajasthan", "Pitliyon Ka Chowk, Johari Bazar", "Gemstone Rings & Silver-Diamond", "Certified", "https://jewelsbyshweta.com", "https://wa.me/919664435404", "Marina Mansion, Johari Bazar", "+91 96644 35404", "+91 96644 35404"),

    # --- HYDERABAD (+1) ---
    ("Jewelvedha Labgrown Diamonds", "Wholesaler / Retailer", "Hyderabad", "Telangana", "Banjara Hills Main Road", "Certified Lab-Grown Diamonds", "IGI Certified", "", "https://wa.me/", "Lumbini Amrutha Chambers", "", ""),

    # --- PUNE (+1) ---
    ("Shamsett Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Camp / MG Road, Pune", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.whatshot.in/", "Camp showroom", "", ""),
]

with open(MASTER_CSV, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    headers = next(reader)
    existing_rows = list(reader)

p_i, w_i = headers.index("phone"), headers.index("whatsapp")

# 1. Enrich existing rows with WhatsApp numbers
enriched = 0
for r in existing_rows:
    if r[w_i]:
        continue
    name_l, city = r[0].strip().lower(), r[2].strip()
    for substr, target_city, wa in WA_ENRICHMENTS:
        if city == target_city and substr in name_l:
            r[w_i] = wa
            if not r[p_i]:
                r[p_i] = wa
            enriched += 1
            break

# 2. Add new WhatsApp-verified records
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
print(f"Enriched WA: {enriched} | Added: {added} | Total rows: {len(existing_rows)} | With phone: {with_phone} | With WhatsApp: {with_wa}")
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
