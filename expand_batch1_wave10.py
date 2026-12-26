import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 10 verified Batch 1 records (pushing past 500!)
NEW_RECORDS = [
    # --- MUMBAI (+4) ---
    ("Sanghavi Diamonds (Nagdevi)", "Retailer / LGD", "Mumbai", "Maharashtra", "Nagdevi Street, Mumbai", "IGI Lab-Grown Diamond Jewellery", "IGI Certified", "https://sanghavidiamond.com", "https://sanghavidiamond.com", "Certified LGD gold jewellery", "+91 83690 34659", "+91 83690 34659"),
    ("Sanghvi & Sons (BDB Mumbai)", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "BDB, BKC, Bandra East", "Loose Natural Diamonds", "De Beers Sightholder", "https://sanghvisons.com", "https://sanghvisons.com", "BDB corporate headquarters", "+91 22 4030 9999", ""),
    ("S.K. Jewellers (Zaveri Bazaar)", "Wholesaler / Trader", "Mumbai", "Maharashtra", "Zaveri Bazaar, Mumbai", "Gold & Diamond Jewellery", "Trade Certified", "https://skjewellers.com", "https://skjewellers.com", "Zaveri Bazaar wholesaler", "+91 98200 98722", "+91 98200 98722"),
    ("S.R. Jewellers (Zaveri Bazaar)", "Wholesaler / Retailer", "Mumbai", "Maharashtra", "Zaveri Bazaar, Kalbadevi", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Zaveri Bazaar trader", "", ""),

    # --- SURAT (+2) ---
    ("D. Khushalbhai Jewellers", "Independent Retailer / Legacy", "Surat", "Gujarat", "Parle Point, Athwalines", "Diamond, Gold & Platinum", "BIS / Certified", "https://dkhushalbhai.com", "https://www.khushalbhaijewellers.com", "Surat's iconic heritage mall", "+91 98241 30007", "+91 98241 30007"),
    ("S.B. Group (Surat)", "Manufacturer / LGD", "Surat", "Gujarat", "A.K. Road, Surat", "Lab-Grown & Natural Diamonds", "Trade Certified", "https://www.sb-group.co.in", "https://www.sb-group.co.in", "A.K. Road diamond group", "+91 87996 07181", "+91 87996 07181"),

    # --- DELHI / NCR (+4) ---
    ("M.M. Jewellers", "Manufacturer / Retailer", "Delhi/NCR", "Delhi", "Karol Bagh / Dariba Kalan", "Diamond & Gold Jewellery", "Certified", "http://www.mmjewellers.in", "https://www.justdial.com/", "Karol Bagh diamond maker", "+91 88266 52199 / +91 98914 02963", "+91 88266 52199"),
    ("Lala Purshottam Das Jewellers", "Independent Retailer / Legacy", "Delhi/NCR", "Delhi", "Delhi / North India", "Solitaires, Diamond & Jadau", "Certified", "https://lpdjewellers.com", "https://lpdjewellers.com", "Legacy diamond & jadau house", "", ""),
    ("Lala Dalchand Jewellers", "Independent Retailer", "Delhi/NCR", "Haryana", "Sadar Bazar / Basai Rd, Gurugram", "Diamond & Gold Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Established Gurugram jeweller", "", ""),
    ("Sita Ram Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "Kotla Mubarakpur / Chandni Chowk", "Certified Diamond & Gold", "BIS Hallmark", "", "https://www.justdial.com/", "South Delhi legacy jeweller", "", ""),

    # --- JAIPUR (+3) ---
    ("Mahaveer Jewellers (Jaipur)", "Independent Retailer", "Jaipur", "Rajasthan", "Tripolia Bazar / Vidhyadhar Nagar", "Diamond, Kundan-Polki & Gemstones", "Certified", "https://mahaveerjeweller.com", "https://mahaveerjeweller.com", "Jaipur diamond showroom", "", ""),
    ("R.K. Jewellers (Jaipur)", "Independent Retailer", "Jaipur", "Rajasthan", "Johari Bazar / Jhotwara", "Gold, Bridal & Diamond", "BIS Hallmark", "", "https://goldjewellers.in/", "Johari Bazar showroom", "+91 77423 88800", ""),
    ("Vardhman Jewels and Arts", "Manufacturer / Wholesaler", "Jaipur", "Rajasthan", "Haldiyon Ka Rasta, Jaipur", "Diamond Necklaces & Gems", "Trade Certified", "", "https://www.indiamart.com/", "Wholesale diamond & gem art", "+91 79425 37297", ""),

    # --- HYDERABAD (+3) ---
    ("Sri Sai Jewellers (Hyderabad)", "Retail Chain / Regional", "Hyderabad", "Telangana", "Vanasthalipuram / Dilsukhnagar / Bowenpally", "Certified Diamond & Gold", "BIS / Certified", "https://www.srisaijeweller.com", "https://www.srisaijeweller.com", "Est. 2000 multi-branch jeweller", "+91 40 2424 5455", ""),
    ("LNS Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "Karmanghat, Hyderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "https://lnsjewellers.com", "https://lnsjewellers.com", "Karmanghat local jeweller", "", ""),
    ("SV Jewellery (Kukatpally)", "Retailer / Boutique", "Hyderabad", "Telangana", "Alwin Colony, Kukatpally", "Designer Gold & Fashion", "Varies", "https://www.svjewellery.com", "https://svjewellerys.shop", "Kukatpally showroom", "+91 86865 42921", "+91 86865 42921"),

    # --- BENGALURU (+2) ---
    ("S.R. Jewellers (Chickpet)", "Wholesaler / Retailer", "Bengaluru", "Karnataka", "Chickpet / Jayanagar", "Gold, Silver & Diamond", "BIS Hallmark", "https://srjewellery.in", "https://srjewellery.in", "Chickpet wholesale/retail", "", ""),
    ("K.S. Jewels Wholesale", "Wholesaler / Trader", "Bengaluru", "Karnataka", "Bengaluru / Wholesale", "Designer Gold & Diamond", "Trade Listed", "https://ksjewelswholesale.com", "https://ksjewelswholesale.com", "B2B wholesale supplier", "", ""),

    # --- CHENNAI (+2) ---
    ("Sri Balaji Jewellers (Tambaram)", "Independent Retailer", "Chennai", "Tamil Nadu", "Tambaram West, Chennai", "Gold & Diamond Jewellery", "BIS Hallmark", "https://sribalajijewellerstambaram.in", "https://sribalajijewellerstambaram.in", "Tambaram West showroom", "+91 86101 31618 / +91 93427 43346", "+91 86101 31618"),
    ("SK Bridal Jewellery", "Retailer / Bridal", "Chennai", "Tamil Nadu", "Venkatapuram, Ambattur", "Bridal Gold & Diamond", "BIS Hallmark", "https://skbridaljewels.com", "https://skbridaljewels.com", "Ambattur bridal jeweller", "+91 98654 57687", "+91 98654 57687"),

    # --- KOLKATA (+2) ---
    ("S.P. Jewellers", "Independent Retailer / Luxury", "Kolkata", "West Bengal", "Kolkata", "Certified Uncut Diamond & Polki", "Certified", "https://www.spjeweller.in", "https://www.spjeweller.in", "Natural uncut & polki specialist", "", ""),
    ("M.K. Jewellers (Burrabazar)", "Wholesaler / Trader", "Kolkata", "West Bengal", "Bagree Market, Canning St", "American Diamond & Fashion", "Trade Listed", "https://madfashions.in", "https://madfashions.in", "Canning Street B2B supplier", "+91 74392 02321", "+91 74392 02321"),

    # --- AHMEDABAD (+2) ---
    ("KK Jewels (Satellite)", "Independent Retailer / Luxury", "Ahmedabad", "Gujarat", "Iscon Centre, Shivranjani, Satellite", "Luxury Diamond & Antique", "Certified", "https://kkjewels.com", "https://kkjewels.com", "Satellite luxury showroom", "", ""),
    ("MRM Jewels (Maharaja Jewellers)", "Independent Retailer", "Ahmedabad", "Gujarat", "Gopal Tower, Maninagar", "IGI/GIA Diamond & Platinum", "IGI / GIA / BIS", "https://mrmjewels.com", "https://mrmjewels.com", "Maninagar showroom", "+91 90991 00066", "+91 90991 00066"),

    # --- PUNE (+3) ---
    ("New R.K. Jewellers (Kothrud)", "Independent Retailer", "Pune", "Maharashtra", "Suraj Nagar, Kothrud", "Gold, Silver & Diamond", "BIS Hallmark", "", "https://www.justdial.com/", "30+ yrs Kothrud jeweller", "", ""),
    ("R.M. Jewellers (Raviwar Peth)", "Wholesaler / Retailer", "Pune", "Maharashtra", "Raviwar Peth, Pune", "Bullion, Gold & Diamond", "Trade Listed", "", "https://www.sulekha.com/", "Core Pune market trader", "", ""),
    ("Kalkata Jewels (Pune)", "Wholesaler / B2B", "Pune", "Maharashtra", "Raviwar Peth, Pune", "Gold & Diamond B2B Supply", "Trade Listed", "https://kalkatajewels.com", "https://kalkatajewels.com", "B2B sourcing network", "", ""),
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
