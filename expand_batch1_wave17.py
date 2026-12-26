import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 17 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+5) ---
    ("The Diamond Factory (TDF Andheri)", "Retailer / Brand", "Mumbai", "Maharashtra", "New Link Rd, Andheri West", "Certified Diamond Jewellery", "Certified", "https://tdfjewellery.com", "https://tdfjewellery.com", "Opp. Laxmi Industrial Estate", "+91 9321792675", ""),
    ("House of Diamonds (Shaurya Jewels LLP)", "Retailer / Boutique", "Mumbai", "Maharashtra", "Sundervan Complex, Andheri West", "Certified Diamond Jewellery", "Certified", "https://houseofdiamonds.in", "https://houseofdiamonds.in", "Off New Link Rd, Andheri West", "+91 8879110099", ""),
    ("True Diamond (Oberoi Mall)", "Retailer / LGD", "Mumbai", "Maharashtra", "Oberoi Mall, Goregaon East", "Lab-Grown & Natural Diamonds", "IGI / Certified", "https://truediamond.in", "https://truediamond.in", "Oberoi Mall showroom", "", ""),
    ("Vinod Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "Gandhi Road, Santacruz West", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.scribd.com/", "Opp. Santacruz Railway Station", "+91 8369209798", ""),
    ("Aarti Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "6th Road, Santacruz East", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.scribd.com/", "Santacruz East showroom", "+91 9969650807", ""),

    # --- SURAT (+2) ---
    ("Kanunga Jewellers", "Independent Retailer", "Surat", "Gujarat", "Bhatar Road, Surat", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Bhatar Road showroom", "", ""),
    ("J J Jewellers (Bhatar)", "Independent Retailer", "Surat", "Gujarat", "Bhatar Road, Surat", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Ashirwad Complex, Bhatar Road", "", ""),

    # --- DELHI / NCR (+3) ---
    ("Prince Diamond Jewellers Pvt. Ltd.", "Independent Retailer", "Delhi/NCR", "Delhi", "Vikas Marg, Preet Vihar", "Certified Diamond Jewellery", "Certified", "", "https://www.ibphub.com/", "Main Vikas Marg, Preet Vihar", "+91-11-22447733 / +91-9811057642", ""),
    ("Samaira Jewels Pvt. Ltd.", "Independent Retailer", "Delhi/NCR", "Delhi", "Janakpuri District Centre", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Opp. Metro Pillar No. 586", "", ""),
    ("P K Diamonds", "Wholesaler / Retailer", "Delhi/NCR", "Delhi", "Paschim Vihar, New Delhi", "Certified Diamonds & Jewellery", "Certified", "https://pkdiamonds.in", "https://pkdiamonds.in", "Paschim Vihar diamond house", "", ""),

    # --- JAIPUR (+3) ---
    ("Chandani Jewellers", "Independent Retailer", "Jaipur", "Rajasthan", "Khatipura Road, Jhotwara", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.scribd.com/", "Jhotwara showroom", "+91-9828164022", ""),
    ("Ishi Diamonds", "Retailer / Wholesaler", "Jaipur", "Rajasthan", "Kalwar Road, Jhotwara", "Certified Diamond Jewellery", "Certified", "https://ishidiamonds.com", "https://ishidiamonds.com", "Bal Vihar Colony, Jhotwara", "+91-8875757575", ""),
    ("Shiv Jewellers (Jhotwara)", "Independent Retailer", "Jaipur", "Rajasthan", "Khatipura Road, Jhotwara", "Gold & Diamond Jewellery", "BIS Hallmark", "https://shivjeweller.in", "https://shivjeweller.in", "Safayar Complex, Jhotwara", "+91-7073186603", ""),

    # --- HYDERABAD (+3) ---
    ("Avira Diamonds (Madhapur)", "Retailer / LGD", "Hyderabad", "Telangana", "Madhapur, Hyderabad", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://aviradiamonds.com", "https://aviradiamonds.com", "Near Durgam Cheruvu Metro", "+91 76749 76266", ""),
    ("Masood Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "Tolichowki, Hyderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Tolichowki showroom", "", ""),
    ("Urooj Gold & Diamonds", "Independent Retailer", "Hyderabad", "Telangana", "Mehdipatnam, Hyderabad", "BIS Gold & Certified Diamonds", "BIS / Certified", "https://uroojgolddiamonds.com", "https://uroojgolddiamonds.com", "Mehdipatnam showroom", "", ""),

    # --- BENGALURU (+2) ---
    ("Mahalakshmi Jewellers (BTM Layout)", "Independent Retailer", "Bengaluru", "Karnataka", "BTM Layout 2nd Stage", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Opp. Mahadeshwara Temple", "", ""),
    ("Devi Bankers & Jewellers", "Independent Retailer", "Bengaluru", "Karnataka", "20th Main, BTM Layout 1st Stage", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "BTM Layout 1st Stage", "", ""),

    # --- CHENNAI (+5) ---
    ("Kavitha Jewellers (Madipakkam)", "Independent Retailer", "Chennai", "Tamil Nadu", "Madipakkam, Chennai", "BIS Gold & Stone-Studded Jewellery", "BIS Hallmark", "https://kavithajewellers.com", "https://kavithajewellers.com", "Madipakkam showroom", "", ""),
    ("Bhagyalakshmi Jewellers", "Independent Retailer", "Chennai", "Tamil Nadu", "Medavakkam Main Road, Madipakkam", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.livechennai.com/", "Madipakkam showroom", "044-22478634 / 044-22478635", ""),
    ("Sharma Jewellery (Madipakkam)", "Independent Retailer", "Chennai", "Tamil Nadu", "Medavakkam Main Road, Madipakkam", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.livechennai.com/", "Madipakkam showroom", "044-22478445", ""),
    ("Shanthi Jewellers (Pallavaram)", "Independent Retailer", "Chennai", "Tamil Nadu", "Indira Gandhi Road, Pallavaram", "Gold, Silver & Diamond", "BIS Hallmark", "https://shanthijewellers.com", "https://shanthijewellers.com", "Heritage Pallavaram jeweller", "", ""),
    ("Sri Ambaal Gold House", "Independent Retailer", "Chennai", "Tamil Nadu", "Indira Gandhi Road, Pallavaram", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.kalanjiammatrimony.com/", "Pallavaram showroom", "044-22641414 / +91 9444012922", ""),

    # --- KOLKATA (+2) ---
    ("Sen Jewellers & Co.", "Independent Retailer", "Kolkata", "West Bengal", "Arabinda Sarani, Hatibagan", "Gold & Diamond Jewellery", "BIS Hallmark", "https://senjewellers.com", "https://senjewellers.com", "Hatibagan Junction showroom", "033 2555 9538 / +91 91432 77593", ""),
    ("Khusi Jewellers", "Independent Retailer", "Kolkata", "West Bengal", "Hatibagan, Manicktala, Kolkata", "Gold & Diamond Jewellery", "BIS Hallmark", "https://khusijewellers.com", "https://khusijewellers.com", "Hatibagan showroom", "", ""),

    # --- AHMEDABAD (+3) ---
    ("Zanzar Jewellers (Gurukul)", "Independent Retailer", "Ahmedabad", "Gujarat", "Gurukul Road, Ahmedabad", "Gold, Diamond & Bridal", "BIS / Certified", "https://zanzarjewellersgurukul.com", "https://zanzarjewellersgurukul.com", "Gurukul Road showroom", "", ""),
    ("Shangar Jewellers (Gurukul)", "Independent Retailer", "Ahmedabad", "Gujarat", "Gurukul Road, Memnagar", "Gold, Silver & Diamond", "BIS Hallmark", "https://shangarjewellers.com", "https://shangarjewellers.com", "Memnagar showroom", "+91 94260 08194", ""),
    ("Diamond & Dreams LLP", "Retailer / Boutique", "Ahmedabad", "Gujarat", "Gurukul Road, Ahmedabad", "Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Gurukul Road diamond store", "", ""),

    # --- PUNE (+3) ---
    ("Adorné (Exquisite Jewels)", "Retailer / LGD", "Pune", "Maharashtra", "Hyatt Pune, Kalyani Nagar", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://adorneexquisitejewels.com", "https://adorneexquisitejewels.com", "Hyatt Pune Business Center", "+91 86986 66555", ""),
    ("Tyaani Jewellery (Kalyani Nagar)", "Retailer / Luxury", "Pune", "Maharashtra", "East Avenue, Kalyani Nagar", "Uncut Diamond (Polki) & Gold", "Certified", "", "https://www.justdial.com/", "Kalyani Nagar boutique", "", ""),
    ("Siiddhika Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Upper Indira Nagar, Bibwewadi", "Diamond & Gold Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Near VIT College, Bibwewadi", "", ""),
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
