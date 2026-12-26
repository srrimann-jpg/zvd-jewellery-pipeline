import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 12 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+7) ---
    ("A. Zaveri Diamonds", "Wholesaler / Trader", "Mumbai", "Maharashtra", "BDB, BKC, Bandra East", "Loose Natural Diamonds", "BDB Member", "", "https://bdbindia.org/", "BDB registered office DC7110", "", ""),
    ("Zaveri & Company Pvt. Ltd. (BDB)", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "BDB, BKC, Bandra East", "Diamonds & Jewellery", "BDB Member", "", "https://bdbindia.org/", "BDB registered office JW6090", "", ""),
    ("AV Exports", "Exporter / Wholesaler", "Mumbai", "Maharashtra", "Tata Road, Opera House", "Loose Diamonds & Exports", "Trade Listed", "", "https://www.opendi.in/", "Opera House diamond exporter", "022-23676999", ""),
    ("Star Brillian Jewellery Ltd.", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "Parekh Market, Opera House", "Diamond Jewellery", "Trade Listed", "", "https://www.opendi.in/", "Parekh Market diamond house", "022-23855063", ""),
    ("Surat Diamond Jewellery Pvt. Ltd.", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "Dr. D.D. Sathe Marg, Opera House", "Diamond Jewellery", "Trade Listed", "", "https://www.opendi.in/", "Opera House diamond jewellery firm", "022-23826864", ""),
    ("Pace Diamonds Pvt. Ltd.", "Wholesaler / Trader", "Mumbai", "Maharashtra", "Prasad Chambers, Opera House", "Loose Diamonds", "GJC Member", "", "https://gjc.org.in/", "Prasad Chambers diamond merchant", "022-23697794", ""),
    ("Kadam & Kadam Jewellers", "Wholesaler / Retailer", "Mumbai", "Maharashtra", "Mumbadevi Chambers, Zaveri Bazaar", "Gold & Diamond Jewellery", "GJC Member", "", "https://gjc.org.in/", "Zaveri Bazaar jewellery house", "022-66345335", ""),

    # --- SURAT (+5) ---
    ("Navkar Diamonds", "Wholesaler / Exporter", "Surat", "Gujarat", "Mahidharpura, Surat", "Lab-Grown Diamonds & Jewellery", "IGI / Trade Certified", "https://navkardiamonds.com", "https://navkardiamonds.com", "Mahidharpura LGD wholesaler & exporter", "", ""),
    ("Hiyana Gems", "Wholesaler / Trader", "Surat", "Gujarat", "Mahidharpura, Surat", "Loose Diamonds", "Trade Listed", "", "https://www.justdial.com/", "Near LB Char Rasta, Mahidharpura", "", ""),
    ("S.M. Diamond", "Manufacturer / Exporter", "Surat", "Gujarat", "Mahidharpura, Surat", "CVD/HPHT & Rose-Cut Diamonds", "Trade Listed", "", "https://www.indiamart.com/", "Polished CVD/HPHT manufacturer", "", ""),
    ("N. H. Sales", "Manufacturer / Exporter", "Surat", "Gujarat", "Varachha Road, Surat", "Certified Lab-Grown / CVD Diamonds", "Certified", "https://nhdiam.com", "https://nhdiam.com", "Varachha CVD diamond exporter", "", ""),
    ("Milla Exports", "Exporter / Trader", "Surat", "Gujarat", "Varachha, Surat", "CVD Diamonds", "Trade Listed", "", "https://www.indianyellowpages.com/", "Varachha CVD diamond exporter", "", ""),

    # --- DELHI / NCR (+3) ---
    ("Raj Kumar Shreenath Diamonds", "Independent Retailer", "Delhi/NCR", "Delhi", "Gurudwara Rd, Karol Bagh", "Certified Diamond Jewellery", "Certified", "https://rajkumarshreenathdiamonds.com", "https://rajkumarshreenathdiamonds.com", "Karol Bagh diamond showroom", "+91-9873020382 / +91-11-28759840", ""),
    ("Dhirsons Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "Bank Street, Karol Bagh", "Certified Diamonds & Bridal", "BIS / Certified", "https://dhirsonsjewellersofficial.in", "https://dhirsonsjewellersofficial.in", "Bank Street Karol Bagh jeweller", "", ""),
    ("Indriya (South Extension)", "Retail Chain / National", "Delhi/NCR", "Delhi", "South Extension Part-1, New Delhi", "Diamond & Gold Jewellery", "BIS / Certified", "https://indriya.com", "https://indriya.com", "Aditya Birla Group jewellery brand", "+91-8071498399", ""),

    # --- JAIPUR (+5) ---
    ("D'Brilliance Jewels", "Manufacturer / Designer", "Jaipur", "Rajasthan", "M.S.B. Ka Rasta, Johari Bazar", "Diamond Jewellery", "Trade Certified", "https://dbrilliancejewels.com", "https://dbrilliancejewels.com", "Johari Bazar diamond manufacturer", "+91-9166244033 / +91-8890007929", ""),
    ("Jewelspire", "Retailer / Luxury", "Jaipur", "Rajasthan", "M.S.B. Ka Rasta, Johari Bazar", "Diamond & Gemstone Jewellery", "Certified", "https://jewelspire.com", "https://jewelspire.com", "Luxury Johari Bazar showroom", "+91-8890775923", "+91-8890775923"),
    ("DiamondSutra", "Manufacturer / Retailer", "Jaipur", "Rajasthan", "Johari Bazar, Jaipur", "14K/18K Gold & Diamond Jewellery", "Certified", "https://diamondsutra.in", "https://diamondsutra.in", "Daily-wear diamond jewellery maker", "", ""),
    ("Dhandia Jewellers Private Limited", "Manufacturer / Retailer", "Jaipur", "Rajasthan", "Kundigar Bharion Ka Rasta, Johari Bazar", "Diamond & Fine Jewellery", "Trade Listed", "", "https://www.scribd.com/", "Established Johari Bazar manufacturer", "+91-141-2575639", ""),
    ("JKJ Jewellers", "Independent Retailer / Legacy", "Jaipur", "Rajasthan", "Dugar Building, M.I. Road", "Diamond, Polki & Jadau Bridal", "BIS / Certified", "https://jkjjewellers.com", "https://jkjjewellers.com", "Flagship MI Road showroom", "+91-9001856666", ""),

    # --- HYDERABAD (+3) ---
    ("True Diamond (Banjara Hills)", "Retailer / LGD", "Hyderabad", "Telangana", "Road No. 2, Banjara Hills", "Natural & Lab-Grown Diamonds", "IGI / Certified", "https://truediamond.in", "https://truediamond.in", "Custom engagement rings & diamonds", "+91 98202 35875", "+91 90760 09085"),
    ("Aqua Diamond & Jewels", "Retailer / Luxury", "Hyderabad", "Telangana", "Green Valley, Banjara Hills", "Certified Diamond Jewellery", "Certified", "https://aquadiamonds.co", "https://aquadiamonds.co", "Banjara Hills & Jubilee Hills branches", "+91 91211 18881", ""),
    ("Nivara Lab-Grown Diamonds", "Retailer / LGD", "Hyderabad", "Telangana", "Road No. 92, Jubilee Hills", "IGI Lab-Grown Diamonds", "IGI Certified", "https://nivara.diamonds", "https://nivara.diamonds", "Flagship Jubilee Hills LGD showroom", "", ""),

    # --- BENGALURU (+2) ---
    ("True Diamond (Indiranagar)", "Retailer / LGD", "Bengaluru", "Karnataka", "12th Main Road, Indiranagar", "Solitaire & Lab-Grown Diamonds", "IGI / Certified", "https://truediamond.in", "https://truediamond.in", "Indiranagar diamond showroom", "+91 75063 78981", "+91 90760 09085"),
    ("Kanika Jewels", "Retailer / Boutique", "Bengaluru", "Karnataka", "80 Feet Rd, Indiranagar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://localsaathi.in/", "Indiranagar fine jeweller", "", ""),

    # --- CHENNAI (+4) ---
    ("K.K. Diamond", "Wholesaler / Trader", "Chennai", "Tamil Nadu", "N.S.C. Bose Road, Sowcarpet", "Loose Diamonds & Jewellery", "Trade Listed", "", "https://goldenchennai.com/", "Dhanalakshmi Complex, Sowcarpet", "044-25395772", ""),
    ("Shree Diamond & Gold", "Wholesaler / Retailer", "Chennai", "Tamil Nadu", "Mint Street, Sowcarpet", "Diamond & Gold Jewellery", "Trade Listed", "", "https://jewelsamrat.com/", "Nirmal Plaza, Sowcarpet", "", ""),
    ("Karaikudi Maganlal Mehta Corporation Ltd (KMCL Diamonds)", "Retailer / Legacy", "Chennai", "Tamil Nadu", "Dr. Radhakrishnan Salai, Mylapore", "Close-Setting Diamond Jewellery", "Certified", "https://kmcldiamonds.com", "https://kmcldiamonds.com", "Chettinadu diamond specialist", "", ""),
    ("Sri Karpagambal Jewellery (SKJ)", "Independent Retailer", "Chennai", "Tamil Nadu", "C.P. Koil Street, Mylapore", "Gold & Diamond Jewellery", "BIS Hallmark", "https://srikarpagambaljewellery.in", "https://srikarpagambaljewellery.in", "Near Kapaleeshwarar Temple", "+91 7299652747 / +91 7845317374", ""),

    # --- KOLKATA (+3) ---
    ("The Guinea Mansion", "Independent Retailer / Legacy", "Kolkata", "West Bengal", "B.B. Ganguly Street, Bowbazar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Traditional Bowbazar house", "", ""),
    ("Goenka Jewellers", "Independent Retailer / Luxury", "Kolkata", "West Bengal", "4/1 Camac Street, Kolkata", "Certified Diamond Jewellery", "Certified", "https://goenkajewellers.com", "https://goenkajewellers.com", "Camac Street luxury showroom", "+91 98300 96144", "+91 81001 26060"),
    ("Panna Diamond World", "Wholesaler / Retailer", "Kolkata", "West Bengal", "Camac Street, Kolkata", "Certified Diamond Jewellery", "Certified", "https://pannadiamonds.com", "https://pannadiamonds.com", "Beside Vardaan Market", "+91 93300 25172 / +91 83369 38177", ""),

    # --- AHMEDABAD (+4) ---
    ("Indriya (CG Road)", "Retail Chain / National", "Ahmedabad", "Gujarat", "Panchvati Circle, CG Road", "Diamond & Gold Jewellery", "BIS / Certified", "https://indriya.com", "https://indriya.com", "Aditya Birla Group jewellery brand", "08071498400", ""),
    ("Ayaani Diamonds", "Retailer / LGD", "Ahmedabad", "Gujarat", "CG Road / Satellite, Ahmedabad", "Lab-Grown Diamond Jewellery", "IGI / Certified", "https://ayaani.in", "https://ayaani.in", "Satellite & CG Road showrooms", "+91 99989 53845", ""),
    ("Keemti Jewels", "Retailer / LGD", "Ahmedabad", "Gujarat", "CG Road, Ahmedabad", "Certified Lab-Grown Diamonds", "IGI / Certified", "https://keemtijewels.com", "https://keemtijewels.com", "CG Road LGD specialist", "", ""),
    ("Ab Jewels", "Independent Retailer", "Ahmedabad", "Gujarat", "Shivranjani Cross Road, Satellite", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.sulekha.com/", "Satellite jewellery showroom", "", ""),

    # --- PUNE (+2) ---
    ("Designer Diamonds", "Wholesaler / Retailer", "Pune", "Maharashtra", "Karve Road, Deccan", "Certified Diamond Jewellery", "Certified", "https://designerdiamonds.in", "https://designerdiamonds.in", "Opposite Garware College", "+91 8087410003 / +91 8087410004", ""),
    ("C.G. Ashtekar Jewellers", "Independent Retailer / Legacy", "Pune", "Maharashtra", "Karve Road, Deccan", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Legacy Deccan jeweller", "", ""),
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
