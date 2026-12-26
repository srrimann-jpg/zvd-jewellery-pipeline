import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 22 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+5) ---
    ("Divya Aishwarya Jewels", "Retailer / Designer", "Mumbai", "Maharashtra", "Sheikh Memon Street, Zaveri Bazaar", "Designer Diamond & Antique", "Certified", "https://dajewels.com", "https://dajewels.com", "Giriraj Building, Zaveri Bazaar", "+91 8097008070", ""),
    ("Alankar Jewellers (Kalbadevi)", "Retailer / Wholesaler", "Mumbai", "Maharashtra", "Kalbadevi Road, Mumbai", "Fine & Diamond Jewellery", "GJC Member", "", "https://gjc.org.in/", "Abhinandan Building, Kalbadevi", "022-62688121", ""),
    ("Anand Shah Jewels", "Designer / Wholesaler", "Mumbai", "Maharashtra", "Sheikh Memon Street, Zaveri Bazaar", "Designer Gold & Diamond", "GJC Member", "", "https://gjc.org.in/", "Zaveri Bazaar office", "022-23421272", ""),
    ("Alankar International Pvt. Ltd.", "Wholesaler / Exporter", "Mumbai", "Maharashtra", "Kalbadevi / Zaveri Bazaar", "Gems & Jewellery", "GJC Member", "", "https://gjc.org.in/", "Raja Bhawan, Kalbadevi", "022-22424812", ""),
    ("A. Mahendra Jewellers", "Wholesaler / Retailer", "Mumbai", "Maharashtra", "Raja Bhawan, Kalbadevi", "Precious Stones & Diamonds", "GJC Member", "", "https://gjc.org.in/", "Zaveri Bazaar hub", "022-22435000", ""),

    # --- SURAT (+5) ---
    ("Harekrishna Gems", "Manufacturer / Wholesaler", "Surat", "Gujarat", "Dalagiya Mohallo, Mahidharpura", "Loose Diamonds", "Trade Listed", "", "https://www.scribd.com/", "Navkar Building, Mahidharpura", "0261-2609777", ""),
    ("Yogiji LGD LLP", "Manufacturer / LGD", "Surat", "Gujarat", "Shaligram, Dalagiya Mohallo, Mahidharpura", "Lab-Grown Diamonds", "Trade Listed", "", "https://www.zaubacorp.com/", "Mahidharpura LGD LLP", "", ""),
    ("Takshila Exim Pvt. Ltd.", "Exporter / Wholesaler", "Surat", "Gujarat", "Raj Ratna Diamond Palace, Mahidharpura", "Diamonds & Exports", "Trade Listed", "", "https://www.zaubacorp.com/", "Dalagiya Street, Mahidharpura", "", ""),
    ("Forevery Jewels LLP", "Manufacturer / LGD", "Surat", "Gujarat", "Diamond Village, Mahidharpura", "Lab-Grown Diamond Jewellery", "Trade Listed", "", "https://www.zaubacorp.com/", "Jadakhadi, Mahidharpura", "", ""),
    ("Hari Haraye Diamond Private Limited", "Manufacturer / Wholesaler", "Surat", "Gujarat", "Diamond Village-A, Mahidharpura", "Loose Diamonds", "Trade Listed", "", "https://www.zaubacorp.com/", "Dalagiya Sheri, Mahidharpura", "", ""),

    # --- DELHI / NCR (+5) ---
    ("BG Jewellers", "Wholesaler / Retailer", "Delhi/NCR", "Delhi", "Kucha Mahajani, Chandni Chowk", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.yellowpages.org.in/", "Kucha Mahajani & Karol Bagh", "+91-9868929878 / 011-39908353", ""),
    ("Jewel Affaire", "Wholesaler / Retailer", "Delhi/NCR", "Delhi", "Kucha Mahajani, Chandni Chowk", "Diamond & Gold Jewellery", "Trade Listed", "https://jewelaffaire.com", "https://jewelaffaire.com", "Kucha Mahajani showroom", "+91-9625857611", ""),
    ("Adinath Diamonds", "Wholesaler / Retailer", "Delhi/NCR", "Delhi", "Maliwara, Nai Sarak / Karol Bagh", "Certified Diamonds & Jewellery", "DJA Member", "", "https://delhijewellersassociation.org/", "Maliwara & Karol Bagh offices", "+91-9811538331 / +91-9811270999", ""),
    ("Jain Abhushan (Kamal Jain)", "Wholesaler / Bullion", "Delhi/NCR", "Delhi", "Kucha Mahajani, Chandni Chowk", "Gold & Diamond Jewellery", "IBJA Member", "", "https://ibja.co/", "Kucha Mahajani trader", "+91-9810190835", ""),
    ("Bholanath Zaveri Jewellers Pvt. Ltd.", "Independent Retailer / Legacy", "Delhi/NCR", "Delhi", "Bank Street, Karol Bagh", "Gold & Diamond Jewellery", "GJC Member", "", "https://gjc.org.in/", "Bank Street Karol Bagh", "", ""),

    # --- JAIPUR (+4) ---
    ("Agarwal Diamond Jewellery", "Retailer / Wholesaler", "Jaipur", "Rajasthan", "Johari Bazar, Jaipur", "Diamond & Gemstone Jewellery", "Certified", "https://jaipurgemsdiamond.com", "https://jaipurgemsdiamond.com", "Johari Bazar showroom", "", ""),
    ("Maitre Bijoutier", "Retailer / Designer", "Jaipur", "Rajasthan", "Tripolia Bazar, Choti Chopad", "Handcrafted Diamond Jewellery", "Certified", "https://maitrebijoutier.com", "https://maitrebijoutier.com", "Kishore Niwas, Tripolia Bazar", "+91 98293 72317 / +91 78771 41993", ""),
    ("Unique Jewellers (Tripolia Bazar)", "Wholesaler / Trader", "Jaipur", "Rajasthan", "Hanuman Ji Ka Rasta, Tripolia Bazar", "Gemstones & Diamond Beads", "Trade Listed", "", "https://dialmenow.in/", "Tripolia Bazar gem house", "", ""),
    ("K.K. Jewellers (Kishanpole Bazar)", "Independent Retailer", "Jaipur", "Rajasthan", "Kishanpole Bazar, Jaipur", "Kundan, Polki & Bridal", "Certified", "https://kkjewellersjaipur.com", "https://kkjewellersjaipur.com", "K.K. House, Kishanpole Bazar", "+91 80477 64386", "+91 80477 64386"),

    # --- HYDERABAD (+6) ---
    ("Sree Uttam Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "Pot Market, Secunderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "Pot Market showroom", "040-27713799", ""),
    ("F Lalchand Jewellery", "Independent Retailer / Legacy", "Hyderabad", "Telangana", "Pot Market, Monda Market, Secunderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "F Lalchand Complex", "", ""),
    ("Sree Bohra Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "Pot Market, Secunderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Beside Panna Complex", "", ""),
    ("Prem Jewellery Mart", "Independent Retailer", "Hyderabad", "Telangana", "Market Street, Pot Market, Secunderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "Pot Market showroom", "", ""),
    ("Ramesh Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "Market Street, Pot Market, Secunderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "Pot Market showroom", "", ""),
    ("Saksham Gems & Diamonds", "Retailer / Wholesaler", "Hyderabad", "Telangana", "Pot Market, Ghasmandi, Secunderabad", "Diamonds & Gemstones", "Certified", "", "https://www.justdial.com/", "Secunderabad gem specialist", "", ""),

    # --- BENGALURU (+5) ---
    ("Padmavathi Diamonds and Jewells", "Wholesaler / Retailer", "Bengaluru", "Karnataka", "Opposite Raja Market, Avenue Road", "Diamond & Traditional Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Avenue Road showroom", "", ""),
    ("Ananjanadri Jewellers", "Independent Retailer", "Bengaluru", "Karnataka", "Raja Market, Avenue Road, Nagarathpet", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.tradeindia.com/", "Raja Market, Nagarathpet", "", ""),
    ("Rishabh Gold Palace", "Independent Retailer", "Bengaluru", "Karnataka", "Nagarathpet Main Road, Medarpet", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://chickpet.co.in/", "Nagarathpet showroom", "", ""),
    ("Sreevaari Jewellers", "Retailer / Designer", "Bengaluru", "Karnataka", "Shiva Plaza, Avenue Road, Chickpet", "Bespoke & Diamond Jewellery", "Certified", "", "https://chickpet.co.in/", "Opp. Rice Memorial Church", "", ""),
    ("Ravi Jewellers (Raja Market)", "Independent Retailer", "Bengaluru", "Karnataka", "Raja Market, Chickpet", "Gold & Diamond Jewellery", "Trade Listed", "", "https://magicpin.in/", "Raja Market, Chickpet", "", ""),

    # --- CHENNAI (+4) ---
    ("Mukesh Diamond Co.", "Wholesaler / Trader", "Chennai", "Tamil Nadu", "Mint Street, Sowcarpet", "Loose Diamonds & Jewellery", "Trade Listed", "", "https://goldenchennai.com/", "Sowcarpet diamond merchant", "044-25386481 / +91 9444715656", ""),
    ("Sri Sidh Diamonds", "Wholesaler / Retailer", "Chennai", "Tamil Nadu", "NSC Bose Road, Sowcarpet", "Certified Diamonds & Jewellery", "Certified", "https://srisidhdiamonds.in", "https://srisidhdiamonds.in", "Aadhinath Complex, Sowcarpet", "", ""),
    ("Jain Jewellers (Sowcarpet)", "Independent Retailer", "Chennai", "Tamil Nadu", "NSC Bose Road, Sowcarpet", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.sulekha.com/", "Rajendra Complex, Sowcarpet", "", ""),
    ("Ashok Diamonds", "Wholesaler / Trader", "Chennai", "Tamil Nadu", "Sowcarpet, Chennai", "Loose Diamonds & Jewellery", "Trade Listed", "", "https://goldenchennai.com/", "Sowcarpet diamond house", "044-25386567", ""),

    # --- KOLKATA (+5) ---
    ("Jalan Jewels", "Wholesaler / Retailer", "Kolkata", "West Bengal", "Manohar Das Street, Sonapatti", "Gold & Diamond Jewellery", "Trade Listed", "https://jalanjewels.com", "https://jalanjewels.com", "Sonapatti wholesale house", "+91-9831046111 / +91-8100046111", ""),
    ("Paras Jewellers", "Manufacturer / Wholesaler", "Kolkata", "West Bengal", "Manohar Das Street, Sonapatti", "Diamond & Precious Jewellery", "Trade Listed", "", "https://www.exportersindia.com/", "Sonapatti Burrabazar", "", ""),
    ("Sanghvi Jewellers (Sonapatti)", "Wholesaler / Trader", "Kolkata", "West Bengal", "Manohar Das Street, Sonapatti", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Sonapatti Burrabazar", "", ""),
    ("Rasik Lal Brothers", "Wholesaler / Trader", "Kolkata", "West Bengal", "Manohar Das Street, Sonapatti", "Gold & Diamond Jewellery", "Trade Listed", "", "https://deldure.com/", "Sonapatti Burrabazar", "", ""),
    ("D.K. Basak Jewellers Pvt Ltd", "Independent Retailer", "Kolkata", "West Bengal", "Bowbazar, Kolkata", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Bowbazar showroom", "", ""),

    # --- AHMEDABAD (+2) ---
    ("BERA Jewels", "Wholesaler / Retailer", "Ahmedabad", "Gujarat", "Zaveri Wad, Relief Road", "Fine & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Near Lehariya Pole, Relief Rd", "", ""),
    ("Shreeji Gems & Jewellers (Manek Chowk)", "Retailer / Wholesaler", "Ahmedabad", "Gujarat", "Chandla Ole, Manek Chowk", "Gemstone & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Manek Chowk showroom", "", ""),

    # --- PUNE (+2) ---
    ("Amrale Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Kunte Chowk, Laxmi Road, Sadashiv Peth", "Gold, Silver & Diamond", "BIS Hallmark", "", "https://www.justdial.com/", "Beside Jaihind Collection", "", ""),
    ("Pandit Waman Ashtekar Jewellers", "Independent Retailer / Legacy", "Pune", "Maharashtra", "Sadashiv Peth, Laxmi Road", "Traditional & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Near Gokhale Hall", "", ""),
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
