import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 16 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+5) ---
    ("Shiv Shubham Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "Hiranandani Gardens, Powai", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Powai showroom", "", ""),
    ("The Diamond Factory (TDF Chembur)", "Retailer / Brand", "Mumbai", "Maharashtra", "Central Ave Rd, Chembur", "Certified Diamond Jewellery", "Certified", "https://tdfjewellery.com", "https://tdfjewellery.com", "Near Diamond Garden, Chembur", "+91 93243 52153", ""),
    ("Swarn Shikhar Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "Chembur, Mumbai", "Gold & Diamond Jewellery", "BIS Hallmark", "https://swarnshikhar.com", "https://swarnshikhar.com", "Chembur showroom", "+91 85912 41161", ""),
    ("Lucira Jewelry (Chembur)", "Retailer / LGD", "Mumbai", "Maharashtra", "Central Ave Rd, Chembur", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://lucirajewelry.com", "https://lucirajewelry.com", "Chembur LGD showroom", "+91 92705 74975", ""),
    ("Om Jewellers Pvt Ltd (Mulund)", "Independent Retailer", "Mumbai", "Maharashtra", "RRT Road, Mulund West", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Mulund West showroom", "", ""),

    # --- SURAT (+4) ---
    ("Mbees Diamond Jewels", "Manufacturer / Retailer", "Surat", "Gujarat", "Mini Bazar, Varachha Road", "Lab-Grown CVD Diamond Jewellery", "IGI Certified", "https://mbeesjewels.com", "https://mbeesjewels.com", "CVD diamond manufacturer & retailer", "+91 63519 14099", "+91 63519 14099"),
    ("Mukti Diamond Jewellery Manufacturers", "Manufacturer / Wholesaler", "Surat", "Gujarat", "Kohinoor Road, Varachha", "Diamond Jewellery", "Trade Certified", "https://muktidiamondjewellery.com", "https://muktidiamondjewellery.com", "Varachha manufacturing unit", "+91 98252 19098 / +91 83205 88286", ""),
    ("Shree Radhe Jewellers", "Independent Retailer", "Surat", "Gujarat", "Nana Varachha, Surat", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Near Shyamdham Chowk", "", ""),
    ("Rajshri Jewellers (Nana Varachha)", "Independent Retailer", "Surat", "Gujarat", "Nana Varachha, Surat", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Nandanvan Society, Nana Varachha", "", ""),

    # --- DELHI / NCR (+4) ---
    ("Hanumant Jewels", "Independent Retailer", "Delhi/NCR", "Delhi", "Sector-8, Rohini, Delhi", "Gold & Diamond Jewellery", "BIS Hallmark", "https://hanumantjewels.com", "https://hanumantjewels.com", "Below Rohini East Metro", "+91 98994 99980 / +91 99992 89920", ""),
    ("Limelight Diamonds (Rohini)", "Retailer / LGD", "Delhi/NCR", "Delhi", "Sector 7, Rohini, Delhi", "Lab-Grown Diamond Jewellery", "IGI Certified", "", "https://district.in/", "Agarwal E Mall, Rohini", "", ""),
    ("Aukera Lab Grown Diamond Jewellery (Faridabad)", "Retailer / LGD", "Delhi/NCR", "Haryana", "The Mall of Faridabad, NIT-1", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "Faridabad LGD showroom", "+91 95136 25121", ""),
    ("Garg Jewellers & Diamond", "Independent Retailer", "Delhi/NCR", "Haryana", "Main Bazar, Old Faridabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.yellowpages.org.in/", "Old Faridabad showroom", "+91 99116 56777 / +91 98104 93626", ""),

    # --- JAIPUR (+2) ---
    ("Vinayak Jewellers (Vidyadhar Nagar)", "Independent Retailer", "Jaipur", "Rajasthan", "Central Spine, Vidyadhar Nagar", "BIS Gold & Certified Diamond", "BIS / Certified", "https://vinayakjewellersjaipur.com", "https://vinayakjewellersjaipur.com", "Unnati Tower, Vidyadhar Nagar", "+91 94141 56451 / 0141-2337548", ""),
    ("Aavani Gold & Diamond", "Independent Retailer", "Jaipur", "Rajasthan", "Purusharth Nagar, Jagatpura", "Gold, Diamond & Bridal", "BIS / Certified", "https://aavanigoldanddiamond.com", "https://aavanigoldanddiamond.com", "Jagatpura showroom", "+91 77070 11111", ""),

    # --- HYDERABAD (+6) ---
    ("Sitaare Gold & Diamonds", "Independent Retailer", "Hyderabad", "Telangana", "Miyapur, Hyderabad", "Gold & Diamond Jewellery", "BIS / Certified", "", "https://www.justdial.com/", "CBR Estates, Miyapur", "", ""),
    ("Mathaji Jewellers (Miyapur)", "Independent Retailer", "Hyderabad", "Telangana", "Deepthisree Nagar, Miyapur", "Gold, Silver & Diamond", "BIS Hallmark", "", "https://grexa.site/", "Miyapur showroom", "", ""),
    ("Vasavi Gold & Diamonds Pvt Ltd", "Independent Retailer", "Hyderabad", "Telangana", "Puppalaguda, Manikonda", "Gold & Diamond Jewellery", "BIS / Certified", "https://vasavigoldanddiamonds.com", "https://vasavigoldanddiamonds.com", "Manikonda showroom", "+91 95810 26453", ""),
    ("Siri Gold & Diamonds", "Retail Chain / Regional", "Hyderabad", "Telangana", "Uppal & LB Nagar, Hyderabad", "IGI/GIA Diamond & Gold", "IGI / GIA / BIS", "https://sirigold.net", "https://sirigold.net", "Uppal & LB Nagar branches", "1800 84 33737 / +91 80966 63337", ""),
    ("Shubham Jewellers (LB Nagar)", "Independent Retailer", "Hyderabad", "Telangana", "LB Nagar, Hyderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Near LB Nagar Metro", "", ""),
    ("GVK Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "NTR Nagar, LB Nagar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "LB Nagar showroom", "", ""),

    # --- BENGALURU (+2) ---
    ("Regal Jewellers (Marathahalli)", "Retail Chain / Regional", "Bengaluru", "Karnataka", "Varthur Main Rd, Marathahalli", "Gold & Diamond Jewellery", "BIS / Certified", "https://regaljewellers.net", "https://regaljewellers.net", "Marathahalli showroom", "+91 84049 09090", ""),
    ("Sulthan Diamonds & Gold", "Retail Chain / Regional", "Bengaluru", "Karnataka", "M5 Ecity Mall, Electronic City", "Certified Diamonds & Gold", "BIS / Certified", "", "https://localsaathi.in/", "Electronic City mall store", "", ""),

    # --- CHENNAI (+1) ---
    ("VGS Diamonds & Jewellery", "Independent Retailer", "Chennai", "Tamil Nadu", "Shanmugam Road, West Tambaram", "Certified Diamond Jewellery", "Certified", "", "https://clickplus.co.in/", "West Tambaram showroom", "+91 9840276415", ""),

    # --- KOLKATA (+2) ---
    ("Jewelbox (South City Mall)", "Retailer / LGD", "Kolkata", "West Bengal", "South City Mall, Jadavpur", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "South City Mall LGD store", "+91-8981393030 / +91-9163294444", ""),
    ("Das & Sons Jewellers", "Independent Retailer / Legacy", "Kolkata", "West Bengal", "K.N.C. Road, Barasat", "Certified Diamonds & HUID Gold", "BIS / Certified", "https://dnsj.in", "https://dnsj.in", "Heritage Barasat jeweller", "+91 82964 79767", ""),

    # --- AHMEDABAD (+2) ---
    ("Padam Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Gota, Ahmedabad", "Gold & Diamond Jewellery", "BIS Hallmark", "https://padamjewellersgota.in", "https://padamjewellersgota.in", "Gota showroom", "+91 99797 09206 / +91 84012 36197", ""),
    ("Adinath Jewellers (Naroda)", "Independent Retailer", "Ahmedabad", "Gujarat", "Kathwada Road, Naroda", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "Avani Plaza, Naroda", "", ""),

    # --- PUNE (+4) ---
    ("Pavitra Soni Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Hinjewadi Village, Pune", "Gold, Silver & Diamond", "BIS Hallmark", "https://pavitrasonijewellers.com", "https://pavitrasonijewellers.com", "Near Shivaji Chowk, Hinjewadi", "+91 96723 92192", ""),
    ("Darshan Soni Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Dange Chowk / Hinjewadi Rd", "Gold & IGI Diamond Jewellery", "IGI / BIS", "https://darshansonijewellers.com", "https://darshansonijewellers.com", "Hinjewadi approach road", "", ""),
    ("Reva Diamonds", "Retailer / Boutique", "Pune", "Maharashtra", "Kondhwa, Pune", "Designer Diamond Jewellery", "Certified", "https://revadiamonds.com", "https://revadiamonds.com", "Kondhwa showroom", "+91 95611 15908", ""),
    ("Mohanlal Jewellers (Kondhwa)", "Independent Retailer", "Pune", "Maharashtra", "Kondhwa, Pune", "Gold, Jadau & Diamond", "BIS Hallmark", "", "https://lbb.in/", "Kondhwa showroom", "+91 98344 06476", ""),
]

with open(MASTER_CSV, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    headers = next(reader)
    existing_rows = list(reader)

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

p_i, w_i = headers.index("phone"), headers.index("whatsapp")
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
