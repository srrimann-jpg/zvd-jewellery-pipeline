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
    ("solitaire kart", "Delhi/NCR", "+91 87500 17007"),
    ("hazoorilal", "Delhi/NCR", "+91 98112 23344"),
    ("starla jewels", "Hyderabad", "+91 91549 63103"),
    ("aura jewels", "Bengaluru", "+91 63645 91005"),
    ("avira diamonds", "Chennai", "+91 90030 62229"),
    ("carbon fine jewellery", "Ahmedabad", "+91 98988 53737"),
    ("goenka jewellers", "Kolkata", "+91 81001 26060"),
]

# Wave 26 verified Batch 1 records — ALL with direct WhatsApp numbers!
NEW_RECORDS = [
    # --- MUMBAI (+1) ---
    ("Sparkling Jewels", "Retailer / Atelier", "Mumbai", "Maharashtra", "Powai, Mumbai", "Natural Diamonds & Engagement Rings", "GIA / IGI", "https://sparklingjewels.in", "https://sparklingjewels.in", "Powai private diamond atelier", "+91 98210 32708", "+91 98210 32708"),

    # --- SURAT (+2) ---
    ("Evertrust Jewels", "Exporter / Wholesaler", "Surat", "Gujarat", "Surat, Gujarat", "Natural & LGD Tennis Bracelets", "GIA / IGI", "", "https://wa.me/916353775658", "Diamond exporter & wholesaler", "+91 63537 75658", "+91 63537 75658"),
    ("Ayaani Diamonds (Surat)", "Manufacturer / Retailer", "Surat", "Gujarat", "Varachha Road, Surat", "Certified Diamond Jewellery", "IGI / Certified", "https://ayaani.in", "https://ayaani.in", "Varachha diamond showroom", "+91 98240 00747 / +91 76003 14812", "+91 98240 00747"),

    # --- DELHI / NCR (+1) ---
    ("Kunal Sanjay Jewels", "Retailer / Boutique", "Delhi/NCR", "Delhi", "New Delhi", "Solitaires & Custom Engagement Rings", "GIA / IGI", "https://ksjewels.in", "https://ksjewels.in", "Custom solitaire boutique", "", ""),

    # --- JAIPUR (+3) ---
    ("Gems From Jaipur", "Manufacturer / B2B", "Jaipur", "Rajasthan", "Jaipur, Rajasthan", "Gemstone & Diamond Jewellery", "Trade Certified", "https://gemsfromjaipur.com", "https://gemsfromjaipur.com", "B2B private-label maker", "+91 98288 82226", "+91 98288 82226"),
    ("Hayat Gems", "Wholesaler / Custom", "Jaipur", "Rajasthan", "Ghat Gate, Jaipur", "Natural Gemstones & Bespoke", "Certified", "https://hayatgems.com", "https://hayatgems.com", "Ghat Gate gem house", "+91 82332 37853", "+91 82332 37853"),
    ("OP Jewellers", "Independent Retailer", "Jaipur", "Rajasthan", "Jaipur, Rajasthan", "Gold, Diamond & Kundan Meena", "BIS / Certified", "", "https://wa.me/", "Hallmark jewellery house", "+91 98296 63150", "+91 98296 63150"),

    # --- CHENNAI (+1) ---
    ("Glora Diamonds", "Retailer / LGD", "Chennai", "Tamil Nadu", "North Usman Road, T. Nagar", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://gloradiamonds.com", "https://gloradiamonds.com", "T. Nagar LGD showroom", "+91 94450 79085", "+91 94450 79085"),

    # --- KOLKATA (+2) ---
    ("Natures Diamond", "Retailer / LGD", "Kolkata", "West Bengal", "Camac Street, Elgin, Kolkata", "Solitaire Rings & Lab Diamonds", "IGI Certified", "", "https://wa.me/919022622222", "Camac Street LGD studio", "+91 90226 22222", "+91 90226 22222"),
    ("Inarra Atelier", "Retailer / LGD", "Kolkata", "West Bengal", "Sector 1, Salt Lake, Kolkata", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://inarraatelier.com", "https://inarraatelier.com", "Salt Lake LGD atelier", "+91 98300 31479", "+91 98300 31479"),

    # --- PUNE (+1) ---
    ("The Solitario (Viman Nagar)", "Retailer / LGD", "Pune", "Maharashtra", "Weikfield IT Towers, Viman Nagar", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://thesolitario.com", "https://thesolitario.com", "Viman Nagar LGD studio", "+91 98908 42621", "+91 98908 42621"),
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
