import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 14 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+3) ---
    ("True Diamond (Dadar West)", "Retailer / LGD", "Mumbai", "Maharashtra", "Kohinoor Square, Dadar West", "Lab-Grown Diamond Jewellery", "IGI / Certified", "https://truediamond.in", "https://truediamond.in", "Kohinoor Square showroom", "", ""),
    ("Vaman Shankar Marathe Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "Ram Maruti Road, Naupada, Thane West", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "Thane West established jeweller", "", ""),
    ("Kanchan Jewellers (Thane West)", "Independent Retailer", "Mumbai", "Maharashtra", "Gokhale Road, Naupada, Thane West", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "Thane West retail showroom", "", ""),

    # --- SURAT (+4) ---
    ("Claris Jewels", "Retailer / Boutique", "Surat", "Gujarat", "Katargam, Surat", "Diamond Engagement Rings & Jewellery", "Certified", "", "https://www.justdial.com/", "Katargam diamond showroom", "", ""),
    ("Shiv Krishna Diamond", "Wholesaler / Manufacturer", "Surat", "Gujarat", "Katargam, Surat", "Loose Diamonds", "Trade Listed", "", "https://www.justdial.com/", "Gayatri Nagar, Katargam", "", ""),
    ("VD House of Jewels", "Retailer / LGD", "Surat", "Gujarat", "VIP Road, Vesu, Surat", "Lab-Grown Diamonds & Solitaires", "IGI / Certified", "https://vdhouseofjewels.com", "https://vdhouseofjewels.com", "Vesu VIP Road LGD specialist", "+91 99044 66695", ""),
    ("Glitz The Diamond Jewellery", "Retailer / Boutique", "Surat", "Gujarat", "Kargil Chowk, Piplod, Surat", "Fine Diamond Jewellery", "Certified", "", "https://jewelsamrat.com/", "Indralok Complex, Piplod", "", ""),

    # --- DELHI / NCR (+6) ---
    ("Sirius Jewels (Rajouri Garden)", "Retailer / Brand", "Delhi/NCR", "Delhi", "Rajouri Garden, New Delhi", "Certified Diamond Jewellery", "Certified", "https://siriusjewels.com", "https://siriusjewels.com", "Rajouri Garden showroom", "+91-7567799299", ""),
    ("Sunaar The Jeweller (Rajouri Garden)", "Independent Retailer", "Delhi/NCR", "Delhi", "Vishal Enclave, Rajouri Garden", "Diamond & Gold Jewellery", "BIS / Certified", "https://sunaarbystj.com", "https://sunaarbystj.com", "Rajouri Garden showroom", "", ""),
    ("Diamond Jewel (Netaji Subhash Place)", "Retailer / Wholesaler", "Delhi/NCR", "Delhi", "Netaji Subhash Place, Pitampura", "Certified Diamond Jewellery", "Certified", "https://diamondjewelofficial.com", "https://diamondjewelofficial.com", "NSP Pitampura diamond store", "+91-9899600779", ""),
    ("Diamondiary Jewellery (NSP)", "Retailer / Boutique", "Delhi/NCR", "Delhi", "Netaji Subhash Place, Pitampura", "Diamond Jewellery", "Certified", "https://diamondiary.com", "https://diamondiary.com", "Aggarwal Corporate Heights, NSP", "+91-7056238193", ""),
    ("New Luxmi Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "Central Market, Lajpat Nagar-II", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://onlinepublicity.in/", "Central Market showroom", "011-41324138 / +91-9810035247", ""),
    ("True Diamond (Lajpat Nagar)", "Retailer / LGD", "Delhi/NCR", "Delhi", "Lajpat Nagar, New Delhi", "Lab-Grown & Natural Diamonds", "IGI / Certified", "https://truediamond.in", "https://truediamond.in", "Lajpat Nagar showroom", "+91-7039347746", "+91-9076009085"),

    # --- JAIPUR (+6) ---
    ("Sparkling Diamonds", "Retailer / Wholesaler", "Jaipur", "Rajasthan", "Lajpat Marg, C-Scheme", "Certified Diamond Jewellery", "Certified", "https://sparklingdiamonds.co.in", "https://sparklingdiamonds.co.in", "C-Scheme diamond showroom", "+91 98293 55553", ""),
    ("Taparia Jewels", "Retailer / Designer", "Jaipur", "Rajasthan", "Sarojini Marg, C-Scheme", "Diamond & Fine Jewellery", "Certified", "https://tapariajewels.com", "https://tapariajewels.com", "C-Scheme fine jeweller", "+91 99509 66382", ""),
    ("True Diamond (Mansarovar)", "Retailer / LGD", "Jaipur", "Rajasthan", "Pacific Mall, Mansarovar", "Lab-Grown & Natural Diamonds", "IGI / Certified", "https://truediamond.in", "https://truediamond.in", "Pacific Mall Mansarovar", "+91 70398 44190", "+91 90760 09085"),
    ("KRJ Jewellers", "Independent Retailer", "Jaipur", "Rajasthan", "Madhyam Marg, Mansarovar", "Gold & Diamond Jewellery", "BIS Hallmark", "https://krjjewellers.in", "https://krjjewellers.in", "Mansarovar showroom", "", ""),
    ("Jaishree Jewellers Pvt Ltd", "Independent Retailer", "Jaipur", "Rajasthan", "Madhyam Marg, Mansarovar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Mansarovar showroom", "", ""),
    ("Oswal Jewellery House", "Independent Retailer", "Jaipur", "Rajasthan", "Fashion Street, Raja Park", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.scribd.com/", "Raja Park showroom", "+91 94142 03111", ""),

    # --- HYDERABAD (+5) ---
    ("Anmol Jewellers (Abids)", "Wholesaler / Retailer", "Hyderabad", "Telangana", "Mayur Kushal Complex, Abids", "Diamond & Fine Jewellery", "Certified", "https://anmoljewellershyd.com", "https://anmoljewellershyd.com", "Abids diamond showroom", "+91-40-66682001 / +91-9848012001", ""),
    ("Sri Chimmanlal Jewels", "Retailer / Luxury", "Hyderabad", "Telangana", "Chirag Ali Lane, Abids", "Uncut Diamonds & Studded Jewellery", "Certified", "", "https://worldjewellerypages.net/", "Mahalakshmi Gems Mall, Abids", "+91-9705238404", ""),
    ("Kubera Akshi Gold & Diamonds", "Retailer", "Hyderabad", "Telangana", "Chirag Ali Lane, Abids", "Gold & Diamond Jewellery", "Certified", "https://kuberakshidiamonds.in", "https://kuberakshidiamonds.in", "Abids diamond showroom", "", ""),
    ("Sunil Diamond & Jewels", "Wholesaler / Retailer", "Hyderabad", "Telangana", "Mayur Kushal Complex, Abids", "Diamond Jewellery", "Trade Listed", "", "https://www.sulekha.com/", "Mayur Kushal Complex", "", ""),
    ("Divya Diamonds", "Retailer / Wholesaler", "Hyderabad", "Telangana", "Begumpet, Hyderabad", "Certified Diamond Jewellery", "Certified", "https://divyadiamonds.in", "https://divyadiamonds.in", "Adjacent to Airport Flyover", "+91-9866466499", ""),

    # --- BENGALURU (+5) ---
    ("Nivara (Commercial Street)", "Retailer / LGD", "Bengaluru", "Karnataka", "Kamaraj Road, Commercial Street", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://nivara.diamonds", "https://district.in/", "Commercial Street LGD store", "", ""),
    ("Aukera Lab Grown Diamond Jewellery (HSR Layout)", "Retailer / LGD", "Bengaluru", "Karnataka", "27th Main Rd, HSR Layout", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "HSR Layout LGD showroom", "+91 87220 22268", ""),
    ("True Diamond (HSR Layout)", "Retailer / LGD", "Bengaluru", "Karnataka", "17th Cross Road, HSR Layout", "Lab-Grown & Natural Diamonds", "IGI / Certified", "https://truediamond.in", "https://truediamond.in", "HSR Layout showroom", "+91 70399 48035", "+91 90760 09085"),
    ("Reia Diamonds", "Retailer / LGD", "Bengaluru", "Karnataka", "27th Main Road, HSR Layout", "Lab-Grown Diamond Rings", "IGI Certified", "https://reia.diamonds", "https://reia.diamonds", "HSR Layout ring studio", "+91 63605 80124", ""),
    ("Sri Laxmi Diamond & Jewellery", "Independent Retailer", "Bengaluru", "Karnataka", "Sankey Road, Sadashivanagar", "Diamond & Gold Jewellery", "Certified", "https://srilaxmidiamond.com", "https://srilaxmidiamond.com", "Lower Palace Orchards", "+91 98455 41235", ""),

    # --- CHENNAI (+4) ---
    ("Karishma Jewels", "Independent Retailer", "Chennai", "Tamil Nadu", "Purasawalkam High Road, Kilpauk", "Gold & Diamond Jewellery", "BIS Hallmark", "https://karishmajewels.in", "https://karishmajewels.in", "Kilpauk showroom", "080650 76924", ""),
    ("Bapalal Diamonds (Nungambakkam)", "Independent Retailer / Legacy", "Chennai", "Tamil Nadu", "Khader Nawaz Khan Road, Nungambakkam", "Certified Diamond Jewellery", "Certified", "", "https://hellochennai.in/", "KNK Road showroom", "044 2833 1664 / 044 2833 1665", ""),
    ("A R C Jewellers", "Independent Retailer", "Chennai", "Tamil Nadu", "Kodambakkam High Road, Nungambakkam", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://hellochennai.in/", "Nungambakkam showroom", "044 2817 3944", ""),
    ("Kantilal Diamonds", "Wholesaler / Retailer", "Chennai", "Tamil Nadu", "Nungambakkam High Road", "Certified Diamonds & Jewellery", "Certified", "", "https://www.sulekha.com/", "Near Taj Hotel, Nungambakkam", "", ""),

    # --- KOLKATA (+3) ---
    ("Benud Behari Dutt Jewellers", "Independent Retailer / Legacy", "Kolkata", "West Bengal", "Bidhan Sarani, Shyambazar", "Gold & Diamond Jewellery", "BIS Hallmark", "https://benudbehariduttonlinestore.com", "https://benudbehariduttonlinestore.com", "Shyambazar & Howrah branches", "033-25552225", ""),
    ("New Manikanchan Jewellers", "Independent Retailer", "Kolkata", "West Bengal", "Bidhan Sarani, Shyambazar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://lbb.in/", "Near Shyambazar Tram Depot", "", ""),
    ("Samanta Jewellers", "Independent Retailer", "Kolkata", "West Bengal", "Kadamtala, Howrah", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Howrah local jeweller", "", ""),

    # --- AHMEDABAD (+3) ---
    ("Better Half Jewellers", "Retailer / LGD", "Ahmedabad", "Gujarat", "Bopal & Vastrapur, Ahmedabad", "Natural & Lab-Grown Diamonds", "IGI / Certified", "https://betterhalfjewellers.com", "https://betterhalfjewellers.com", "Bopal & Vastrapur showrooms", "085119 19000", ""),
    ("Shriyam Jewels", "Retailer / Boutique", "Ahmedabad", "Gujarat", "South Bopal, Ahmedabad", "Diamond & Gold Jewellery", "Certified", "https://shriyamjewels.shop", "https://shriyamjewels.shop", "Saligram Prime, South Bopal", "", ""),
    ("Nivara Solitaires & Diamond Jewellery", "Retailer / LGD", "Ahmedabad", "Gujarat", "Vastrapur, Ahmedabad", "Solitaires & Lab-Grown Diamonds", "IGI Certified", "https://nivara.diamonds", "https://nivara.diamonds", "Near ITC Narmada, Vastrapur", "099042 40505", ""),

    # --- PUNE (+2) ---
    ("Bafna Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Laxmi Nagar Chowk, Wakad", "Gold & Diamond Jewellery", "BIS Hallmark", "https://bafnajewellers.co.in", "https://bafnajewellers.co.in", "Wakad showroom", "+91 81498 85548", ""),
    ("Indriya (Aundh)", "Retail Chain / National", "Pune", "Maharashtra", "Ozone Mall, ITI Road, Aundh", "Diamond & Gold Jewellery", "BIS / Certified", "https://indriya.com", "https://indriya.com", "Aditya Birla Group jewellery brand", "+91 80 3724 1117", ""),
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
