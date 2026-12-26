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
    ("sun point jewellers", "Kolkata", "+91 98312 61646"),
]

# Wave 28 verified Batch 1 records from site:wa.me — ALL with direct WhatsApp links!
NEW_RECORDS = [
    # --- MUMBAI (+1) ---
    ("Rare Diamondss", "Retailer / LGD", "Mumbai", "Maharashtra", "Mumbai", "Custom Lab-Grown Jewellery", "IGI / GIA", "", "https://wa.me/919355799597", "Direct WhatsApp business catalog", "+91 93557 99597", "+91 93557 99597"),

    # --- SURAT (+2) ---
    ("JD Maniya", "Wholesaler / Manufacturer", "Surat", "Gujarat", "Kapodra Rasna Road, Surat", "Gold, Silver & LGD/Moissanite", "Trade Listed", "", "https://wa.me/919714145664", "Direct WhatsApp wholesaler", "+91 97141 45664", "+91 97141 45664"),
    ("Jweldim Jewels", "Retailer / Bespoke", "Surat", "Gujarat", "Varachha Road, Surat", "Fine Diamond Jewellery & Rings", "Certified", "", "https://wa.me/919924799099", "Direct WhatsApp business catalog", "+91 99247 99099", "+91 99247 99099"),

    # --- HYDERABAD (+3) ---
    ("Jatin Mor Jewels", "Independent Retailer", "Hyderabad", "Telangana", "Punjagutta Officers Colony", "Gold & Diamond Jewellery", "BIS / Certified", "", "https://wa.me/919100004949", "Direct WhatsApp business catalog", "+91 91000 04949", "+91 91000 04949"),
    ("Sri Vishweshwara Gems and Jewellers", "Retailer / Wholesaler", "Hyderabad", "Telangana", "Kubera Towers, Himayatnagar", "Natural Gemstones & Jewellery", "Certified", "", "https://wa.me/919966709787", "Direct WhatsApp business catalog", "+91 99667 09787", "+91 99667 09787"),
    ("SS Gems and Rudraksha Shop", "Retailer", "Hyderabad", "Telangana", "ECIL, Kamala Nagar, Hyderabad", "Gemstones & Spiritual Jewellery", "Trade Listed", "", "https://wa.me/919848237182", "Direct WhatsApp business catalog", "+91 98482 37182", "+91 98482 37182"),

    # --- BENGALURU (+1) ---
    ("Nine Gems", "Retailer / Wholesaler", "Bengaluru", "Karnataka", "Tasker Town, Bengaluru", "Certified Gemstones & Diamonds", "Certified", "https://9gems.in", "https://wa.me/919008997997", "Direct WhatsApp business catalog", "+91 90089 97997", "+91 90089 97997"),

    # --- AHMEDABAD (+1) ---
    ("Enishka by Shri Vardhman Ornaments", "Retailer / LGD", "Ahmedabad", "Gujarat", "C.G. Road, Ahmedabad", "Natural & Lab-Grown Diamonds", "IGI Certified", "https://enishka.com", "https://enishka.com", "C.G. Road showroom", "", ""),

    # --- PUNE (+1) ---
    ("Shri Siddhi Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Sun City Road, Pune", "Gold, Silver, Platinum & Diamond", "BIS / Certified", "", "https://wa.me/919209256050", "Direct WhatsApp business catalog", "+91 92092 56050", "+91 92092 56050"),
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
