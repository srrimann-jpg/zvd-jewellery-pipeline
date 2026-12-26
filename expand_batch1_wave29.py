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
    ("bapalal & co.", "Chennai", "+91 9840082730"),
]

# Wave 29 verified Batch 1 records from site:wa.me — ALL with direct WhatsApp links!
NEW_RECORDS = [
    # --- SURAT (+5) ---
    ("Krishna Diamonds (Surat)", "Manufacturer / LGD", "Surat", "Gujarat", "Surat, Gujarat", "CVD/HPHT & Natural Diamonds", "GIA / IGI", "", "https://wa.me/917984069879", "Direct WhatsApp diamond desk", "+91 79840 69879", "+91 79840 69879"),
    ("HR Jewels", "Manufacturer / Wholesaler", "Surat", "Gujarat", "Surat, Gujarat", "Polki, Natural & LGD Jewellery", "Trade Certified", "", "https://wa.me/919213690938", "Direct WhatsApp wholesaler", "+91 92136 90938", "+91 92136 90938"),
    ("G9 Jewellery", "Manufacturer / LGD", "Surat", "Gujarat", "Surat, Gujarat", "Gold & Lab-Grown Diamonds", "IGI Certified", "", "https://wa.me/917285858542", "Direct WhatsApp catalog", "+91 72858 58542", "+91 72858 58542"),
    ("Dhyani Jewellery", "Wholesaler / Custom", "Surat", "Gujarat", "Mini Bazar, Surat", "Loose Diamonds & Custom Jewellery", "Certified", "", "https://wa.me/919512129512", "Mini Bazar WhatsApp desk", "+91 95121 29512", "+91 95121 29512"),
    ("Aashirvad Jewels", "Manufacturer / Custom", "Surat", "Gujarat", "Surat, Gujarat", "Custom Diamond & Gold Jewellery", "Trade Certified", "", "https://wa.me/919979271701", "Direct WhatsApp manufacturer", "+91 99792 71701", "+91 99792 71701"),

    # --- HYDERABAD (+1) ---
    ("Gautham Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "Hyderabad, Telangana", "Pearls, Gold & Diamond Bridal", "Certified", "https://gauthamjewellers.com", "https://gauthamjewellers.com", "Pearl & bridal specialist", "+91 98850 46539", "+91 98850 46539"),

    # --- CHENNAI (+1) ---
    ("Fashion Jewell", "Retailer / Wholesaler", "Chennai", "Tamil Nadu", "Sowcarpet, George Town", "Fashion & Ornaments", "Trade Listed", "", "https://wa.me/918778850663", "Direct WhatsApp catalog", "+91 87788 50663", "+91 87788 50663"),

    # --- KOLKATA (+3) ---
    ("Shree Ambey Jewellers", "Independent Retailer", "Kolkata", "West Bengal", "Baguiati, Kolkata", "HUID Gold, Diamond & Silver", "BIS / Certified", "", "https://wa.me/919088814141", "Direct WhatsApp catalog", "+91 90888 14141", "+91 90888 14141"),
    ("Puja Jewelley", "Wholesaler / Manufacturer", "Kolkata", "West Bengal", "Adi Banstala Lane, Burrabazar", "Gold, Silver & Diamond Ornaments", "Trade Listed", "", "https://wa.me/918100990001", "Burrabazar WhatsApp wholesaler", "+91 81009 90001", "+91 81009 90001"),
    ("The Silver Era by Hira Panna Jewels", "Retailer / Boutique", "Kolkata", "West Bengal", "Lord Sinha Road, Elgin", "92.5 Silver & Diamond-Accented", "Certified", "", "https://wa.me/918910447751", "Direct WhatsApp catalog", "+91 89104 47751", "+91 89104 47751"),

    # --- PUNE (+1) ---
    ("Charbhuja Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Pune, Maharashtra", "Gold & Silver Jewellery", "BIS Hallmark", "", "https://wa.me/917014223885", "Direct WhatsApp catalog", "+91 70142 23885", "+91 70142 23885"),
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
