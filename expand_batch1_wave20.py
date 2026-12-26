import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 20 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+6) ---
    ("Tiffany & Co. (Jio World Plaza)", "Retailer / Luxury", "Mumbai", "Maharashtra", "Jio World Plaza, BKC", "Luxury Diamond Jewellery", "GIA / Certified", "", "https://jioworldplaza.com/", "Global luxury flagship in BKC", "022-35706430 / 022-35706431", ""),
    ("A. Lallubhai & Bros", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "BDB, BKC, Bandra East", "Loose Natural Diamonds", "BDB Member", "", "https://www.bdbindia.org/", "BDB wholesale diamond firm", "", ""),
    ("PN Shah Diamonds", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "BDB, BKC, Bandra East", "Loose Natural Diamonds", "BDB Member", "", "https://www.bdbindia.org/", "BDB diamond trading house", "", ""),
    ("Mini Diamonds", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "BDB, BKC, Bandra East", "Cut & Polished Diamonds", "BDB Member", "https://minidiamonds.net", "https://minidiamonds.net", "Listed diamond exporter", "", ""),
    ("Shobha Asar Jewellery Pvt. Ltd.", "Retailer / Luxury", "Mumbai", "Maharashtra", "Dr. Annie Besant Road, Worli", "Diamond & Jadau Jewellery", "Certified", "", "https://www.justdial.com/", "Worli flagship boutique", "022-24933333", ""),
    ("Evermore Diamondz", "Retailer / Boutique", "Mumbai", "Maharashtra", "Lokhandwala Residency, Worli", "Fine Diamond Jewellery", "Certified", "https://evermorediamondz.com", "https://evermorediamondz.com", "Worli custom diamond studio", "+91 9920050057 / +91 9619613067", ""),

    # --- SURAT (+3) ---
    ("D N Jewellers", "Independent Retailer", "Surat", "Gujarat", "Dumas Road, Athwalines", "Certified Diamond Jewellery", "Certified", "", "https://idbf.in/", "Opp. Dhiraj Sons Mega", "+91 261 2666186", ""),
    ("Pachchigar Jewellers (Ashokbhai)", "Independent Retailer / Legacy", "Surat", "Gujarat", "Lal Bunglow, Athwalines", "Bridal Diamond, Gold & Polki", "BIS / Certified", "https://pachchigarjewellers.com", "https://pachchigarjewellers.com", "SNS House, Athwalines", "+91 9512500744 / +91 6359193000", ""),
    ("Patidar Jewellers", "Independent Retailer", "Surat", "Gujarat", "Majura Gate / Ghod Dod Rd", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Near Majura Fire Station", "", ""),

    # --- DELHI / NCR (+3) ---
    ("Hazoorilal Jewellers (GK-1 Flagship)", "Retailer / Luxury", "Delhi/NCR", "Delhi", "M-Block Market, Greater Kailash I", "Bridal Diamonds & Heritage", "GIA / Certified", "https://hazoorilaljewellers.com", "https://hazoorilaljewellers.com", "Flagship GK-1 showroom", "+91 11 4173 4567 / +91 98112 23344", ""),
    ("KK Jewels (Hauz Khas)", "Retailer / Designer", "Delhi/NCR", "Delhi", "Aurobindo Place Market, Hauz Khas", "Bespoke Diamond Jewellery", "Certified", "https://kkjewels.com", "https://kkjewels.com", "Hauz Khas boutique", "+91 98189 14000", "+91 98189 14000"),
    ("Vyasa Diamonds", "Retailer / Boutique", "Delhi/NCR", "Delhi", "Aurobindo Market, Hauz Khas", "Certified Diamond Jewellery", "Certified", "https://vyasadiamonds.com", "https://vyasadiamonds.com", "Hauz Khas diamond studio", "+91 88827 19412", ""),

    # --- JAIPUR (+2) ---
    ("Karana Jewels", "Retailer / Designer", "Jaipur", "Rajasthan", "M.D. Road, Adarsh Nagar", "Fine Diamond Jewellery", "Certified", "https://karanajewels.com", "https://karanajewels.com", "Adarsh Nagar boutique", "+91-9799848222", ""),
    ("Jewellery House", "Manufacturer / Wholesaler", "Jaipur", "Rajasthan", "Moti Dungri Road, Adarsh Nagar", "Fine Diamond Jewellery", "Trade Listed", "", "https://www.sulekha.com/", "Adarsh Nagar manufacturer", "", ""),

    # --- BENGALURU (+1) ---
    ("Aukera Lab Grown Diamond Jewellery (Sarjapur Road)", "Retailer / LGD", "Bengaluru", "Karnataka", "Kaikondrahalli, Sarjapur Road", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "Sarjapur Road LGD showroom", "+91 87220 22268", ""),

    # --- CHENNAI (+2) ---
    ("Sri Lakshmi Jewellers (Sholinganallur)", "Independent Retailer", "Chennai", "Tamil Nadu", "OMR, Sholinganallur", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "OMR Sholinganallur showroom", "", ""),
    ("Latha Gold House", "Independent Retailer", "Chennai", "Tamil Nadu", "OMR, Kandanchavadi", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Kandanchavadi showroom", "", ""),

    # --- KOLKATA (+3) ---
    ("Amiora Diamonds", "Retailer / LGD", "Kolkata", "West Bengal", "Chinar Park, New Town, Rajarhat", "Lab-Grown Diamond Jewellery", "IGI Certified", "", "https://www.youtube.com/", "New Town LGD showroom", "+91 90889 89888", ""),
    ("Raj Jewellers (Rajarhat)", "Independent Retailer", "Kolkata", "West Bengal", "Rajarhat Main Road, Hatiara", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Rajarhat showroom", "", ""),
    ("Vasundhara Fine Jewellery", "Retailer / Boutique", "Kolkata", "West Bengal", "New Alipore, Kolkata", "Fine Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "New Alipore boutique", "", ""),

    # --- AHMEDABAD (+2) ---
    ("Carbon Fine Jewellery", "Retailer / Brand", "Ahmedabad", "Gujarat", "Iscon Centre, Shivranjani, Satellite", "Contemporary Diamond Jewellery", "Certified", "https://carbonjewelery.com", "https://carbonjewelery.com", "Satellite showroom", "", ""),
    ("Zaveri Phulchandbhai Bapalal (Zanzar Jewellers)", "Independent Retailer", "Ahmedabad", "Gujarat", "100 Feet Ring Road, Satellite", "Certified Diamond & Gold", "BIS / Certified", "", "https://www.justdial.com/", "Near Shyamal Raw House", "", ""),

    # --- PUNE (+3) ---
    ("Videotron Gems & Jewellers", "Retailer / Boutique", "Pune", "Maharashtra", "North Main Road, Koregaon Park", "Gems & Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Koregaon Park showroom", "", ""),
    ("Manibhadra Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Centre Street, Camp, Pune", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.yellowpages.org.in/", "Camp showroom", "+91 94223 33762 / 020-26340033", ""),
    ("Motiwala and Company", "Independent Retailer", "Pune", "Maharashtra", "M.G. Road, Camp, Pune", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Next to Karachi Sweet Mart", "", ""),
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
