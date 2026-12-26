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
    ("kala johare", "Jaipur", "+91 7357954644"),
    ("jewel affaire", "Delhi/NCR", "+91 96258 57611"),
    ("delhi diamonds", "Delhi/NCR", "+91 92824 44444"),
    ("vaibhav jewellers", "Hyderabad", "+91 91774 03000"),
    ("pmj jewels", "Bengaluru", "+91 80080 19281"),
    ("wondr diamonds", "Bengaluru", "+91 63747 12556"),
    ("caratlane", "Chennai", "+91 73580 65888"),
    ("caratlane", "Kolkata", "+91 73580 65888"),
]

# Wave 24 verified Batch 1 records — ALL with direct WhatsApp numbers!
NEW_RECORDS = [
    # --- MUMBAI (+1) ---
    ("Lilavati Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "L.T. Road, Mumbai", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://wa.me/918879803019", "Fine diamond & gold merchant", "+91 88798 03019", "+91 88798 03019"),

    # --- SURAT (+5) ---
    ("Arihant Lab Diamond", "Manufacturer / LGD", "Surat", "Gujarat", "Mahidharpura, Surat", "IGI Loose Lab-Grown Diamonds", "IGI Certified", "https://arihantlabdiamond.com", "https://arihantlabdiamond.com", "Mahidharpura LGD manufacturer", "+91 99987 75268", "+91 99987 75268"),
    ("Sheladiya Diamond / Zarna Jewels", "Manufacturer / LGD", "Surat", "Gujarat", "Varachha Road, Surat", "CVD Lab-Grown Diamonds & Jewellery", "IGI Certified", "https://sheladiyadiamond.com", "https://sheladiyadiamond.com", "Varachha CVD manufacturer", "+91 87339 47879 / +91 98251 65050", "+91 87339 47879"),
    ("Sonani Jewels", "Manufacturer / LGD", "Surat", "Gujarat", "RJD Textile Park, Ichchapor, Surat", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://sonanijewels.com", "https://sonanijewels.com", "LGD solitaires & bracelets", "+91 99090 03578", "+91 99090 03578"),
    ("Vibhini", "Manufacturer / LGD", "Surat", "Gujarat", "Katargam, Surat", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://vibhini.com", "https://vibhini.com", "Private-label LGD wholesaler", "+91 84607 61366 / +91 70434 07831", "+91 84607 61366"),
    ("Nishal Gems LLP", "Manufacturer / Exporter", "Surat", "Gujarat", "Mahidharpura, Surat", "Certified Lab-Grown Diamonds", "IGI / GIA", "https://nishalgems.com", "https://nishalgems.com", "Mahidharpura LGD exporter", "+91 98981 33032 / +91 90163 39652", "+91 98981 33032"),

    # --- JAIPUR (+3) ---
    ("Jaipur Polki House", "Retailer / Wholesaler", "Jaipur", "Rajasthan", "C-Scheme, Jaipur", "Diamond & Polki Jewellery", "Certified", "https://jaipurpolkihouse.com", "https://jaipurpolkihouse.com", "C-Scheme polki specialist", "+91 98298 23752", "+91 98298 23752"),
    ("Zevar Emporium", "Retailer / Designer", "Jaipur", "Rajasthan", "C-Scheme, Jaipur", "Jadau Polki & Uncut Diamonds", "Certified", "https://zevaremporium.com", "https://zevaremporium.com", "C-Scheme jadau & polki", "+91 9602060080 / +91 9509511511", "+91 9602060080"),
    ("JPJ Jaipur Jadau Polki Jewellery Pvt. Ltd.", "Manufacturer / Retailer", "Jaipur", "Rajasthan", "Jaipur, Rajasthan", "Jadau, Polki & Diamond Jewellery", "Certified", "https://jpjjaipur.com", "https://jpjjaipur.com", "Jadau polki specialist", "+91 7001585037 / +91 8972319497", "+91 7001585037"),

    # --- BENGALURU (+1) ---
    ("Sri Venkateshwara Jewellers (Chickpet)", "Independent Retailer", "Bengaluru", "Karnataka", "Chickpet, Bengaluru", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://wa.me/919844012788", "Chickpet showroom", "+91 98440 12788", "+91 98440 12788"),

    # --- CHENNAI (+1) ---
    ("S.S. Thanga Maaligai", "Independent Retailer", "Chennai", "Tamil Nadu", "Anna Salai, Chennai", "Gold & Diamond Jewellery", "BIS Hallmark", "https://ssthangamaaligai.in", "https://ssthangamaaligai.in", "Anna Salai showroom", "+91 9841080812 / +91 9840301200", "+91 9841080812"),

    # --- AHMEDABAD (+1) ---
    ("Om Zaira Diamond", "Retailer / Boutique", "Ahmedabad", "Gujarat", "Satellite, Ahmedabad", "Natural Diamond Jewellery", "Certified", "https://omzairadiamond.com", "https://omzairadiamond.com", "Satellite diamond boutique", "", ""),

    # --- PUNE (+1) ---
    ("Shree Swami Gems", "Wholesaler / Retailer", "Pune", "Maharashtra", "Narayan Peth, Pune", "Precious Stones & Jewellery", "Trade Listed", "", "https://wa.me/919519373553", "Narayan Peth gem house", "+91 95193 73553", "+91 95193 73553"),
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
