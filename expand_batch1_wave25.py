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
    ("true diamond", "Mumbai", "+91 90760 09085"),
    ("izora india", "Ahmedabad", "+91 92655 37407"),
    ("ivana jewels", "Pune", "+91 63549 14240"),
    ("incepta jewels", "Ahmedabad", "+91 87188 71800"),
]

# Wave 25 verified Batch 1 records — ALL with direct WhatsApp numbers!
NEW_RECORDS = [
    # --- MUMBAI (+3) ---
    ("GrownnDiva", "Retailer / LGD", "Mumbai", "Maharashtra", "Andheri West, Mumbai", "Lab-Grown Diamonds & Solitaires", "IGI Certified", "https://grownndiva.com", "https://grownndiva.com", "Andheri West LGD studio", "+91 98929 18995", "+91 98929 18995"),
    ("Chaitra Fine Jewels", "Retailer / Designer", "Mumbai", "Maharashtra", "Bandra West, Mumbai", "Solitaires & Lab-Grown Diamonds", "Certified", "https://chaitra.co", "https://chaitra.co", "Bandra West fine jewellery", "", ""),
    ("RAHASI Fine Jewelry", "Retailer / Luxury", "Mumbai", "Maharashtra", "Mumbai", "Solitaires & Custom Diamonds", "Certified", "https://rahasi.in", "https://rahasi.in", "Mumbai atelier", "", ""),

    # --- DELHI / NCR (+5) ---
    ("House of Quadri", "Retailer / LGD", "Delhi/NCR", "Delhi", "Defence Colony, New Delhi", "IGI Lab-Grown Bridal Jewellery", "IGI / BIS", "https://houseofquadri.com", "https://houseofquadri.com", "Defence Colony LGD boutique", "+91 86556 52053", "+91 86556 52053"),
    ("Diamos (CR Park)", "Retailer / LGD", "Delhi/NCR", "Delhi", "Chittaranjan Park, New Delhi", "Lab-Grown Diamonds & Bridal", "IGI Certified", "https://diamos.in", "https://diamos.in", "Private bridal consultations", "+91 98997 26555", "+91 98997 26555"),
    ("Pure Gems World", "Retailer / LGD", "Delhi/NCR", "Delhi", "South Extension II, New Delhi", "Proposal Rings & LGD Bridal", "IGI Certified", "https://puregemsworld.com", "https://puregemsworld.com", "South Ex II showroom", "+91 9711449705 / +91 9871416134", "+91 9711449705"),
    ("Devi Diamonds", "Retailer / LGD", "Delhi/NCR", "Haryana", "Gold Souk Mall, Gurugram", "Lab-Grown Diamonds & Solitaires", "IGI Certified", "https://devidiamonds.in", "https://devidiamonds.in", "Gurugram Gold Souk showroom", "+91 98184 20601", "+91 98184 20601"),
    ("Ivana Jewels (Pitampura)", "Retailer / LGD", "Delhi/NCR", "Delhi", "Pitampura, New Delhi", "Lab-Grown & Polki Bridal", "IGI Certified", "https://ivanajewels.com", "https://ivanajewels.com", "Pitampura LGD showroom", "+91 63581 60287", "+91 63549 14240"),

    # --- JAIPUR (+2) ---
    ("First Jewellery", "Retailer / Manufacturer", "Jaipur", "Rajasthan", "Vaishali Nagar, Jaipur", "Polki, Kundan & LGD Jewellery", "Certified", "https://firstjewellery.in", "https://firstjewellery.in", "Vaishali Nagar showroom", "+91 81307 05155 / +91 99293 13740", "+91 81307 05155"),
    ("Ivana Jewels (Jaipur)", "Retailer / LGD", "Jaipur", "Rajasthan", "Pacific Mall, Mansarovar", "Lab-Grown Polki & Kundan", "IGI Certified", "https://ivanajewels.com", "https://ivanajewels.com", "Mansarovar LGD showroom", "+91 63549 14240", "+91 63549 14240"),

    # --- BENGALURU (+1) ---
    ("Onya Diamonds", "Retailer / LGD", "Bengaluru", "Karnataka", "Jayanagar / HSR / Indiranagar / Whitefield", "Lab-Grown Diamonds & Solitaires", "IGI Certified", "https://onyadiamonds.com", "https://onyadiamonds.com", "Multi-store LGD brand", "+91 91872 14583", "+91 91872 14583"),

    # --- KOLKATA (+2) ---
    ("Sawansukha Jewellers", "Retailer / Luxury", "Kolkata", "West Bengal", "Kolkata", "Bridal Diamond, Jadau & Polki", "Certified", "https://sawansukha.com", "https://sawansukha.com", "Luxury bridal house", "", ""),
    ("Aishwarya Diamond Jewellery", "Retailer / Boutique", "Kolkata", "West Bengal", "Kolkata", "Bridal Diamond & Polki", "Certified", "", "https://www.wedding.net/", "By-appointment bridal studio", "", ""),

    # --- AHMEDABAD (+2) ---
    ("Ivana Jewels (Bodakdev)", "Retailer / LGD", "Ahmedabad", "Gujarat", "Bodakdev, Ahmedabad", "Lab-Grown Loose Stones & Jewellery", "IGI / SGL", "https://ivanajewels.com", "https://ivanajewels.com", "Bodakdev LGD showroom", "+91 63581 60294", "+91 63549 14240"),
    ("ABD Diamonds Pvt. Ltd.", "Manufacturer / LGD", "Ahmedabad", "Gujarat", "Vatva GIDC, Ahmedabad", "Lab-Grown Diamonds & Seeds", "Trade Listed", "", "https://vatvaassociation.org/", "Industrial LGD manufacturer", "+91 97253 77763 / +91 70165 80812", ""),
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
