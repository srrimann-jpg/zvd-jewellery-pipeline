import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 11 verified Batch 1 records (larger expansion)
NEW_RECORDS = [
    # --- MUMBAI (+14) ---
    ("Indigo Jewelry (I) Mfg. Pvt. Ltd.", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "SEEPZ, Andheri East", "Studded Diamond Jewellery", "Export Certified", "", "https://www.sgjma.org/", "SEEPZ diamond jewellery manufacturer", "", ""),
    ("Diagold (Roseate Jewells)", "Retailer / Manufacturer", "Mumbai", "Maharashtra", "Mumbai", "Certified Diamond Jewellery", "Certified", "https://diagoldjewellery.com", "https://diagoldjewellery.com", "Fine diamond jewellery brand", "", ""),
    ("Tiana Jewellery", "Retailer / Designer", "Mumbai", "Maharashtra", "Mumbai", "Diamond & Gold Jewellery", "Certified", "https://tianajewellery.com", "https://tianajewellery.com", "Designer diamond jewellery", "", ""),
    ("A K Diam", "Wholesaler / Manufacturer", "Mumbai", "Maharashtra", "BDB / Opera House, Mumbai", "Loose Natural Diamonds", "Trade Listed", "", "https://www.bdbindia.org/", "Diamond trader & supplier", "", ""),
    ("B G Platinum", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "Mumbai", "Platinum & Diamond Jewellery", "Trade Certified", "", "https://www.justdial.com/", "Platinum diamond specialist", "", ""),
    ("Unique Chains Pvt. Ltd.", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "Zaveri Bazaar, Mumbai", "Gold Chains & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Established Zaveri Bazaar manufacturer", "022-22420280", ""),
    ("Swarna Sarita Jewellers Pvt. Ltd.", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "Zaveri Bazaar, Mumbai", "Gold & Diamond Jewellery", "Trade Certified", "", "https://www.justdial.com/", "Zaveri Bazaar jewellery house", "", ""),
    ("Palak Jewellers Pvt. Ltd.", "Wholesaler / Manufacturer", "Mumbai", "Maharashtra", "Zaveri Bazaar, Mumbai", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Zaveri Bazaar B2B jeweller", "022-22403434", ""),
    ("Leo Jewels", "Wholesaler / Retailer", "Mumbai", "Maharashtra", "Mumbai", "Diamond & Fine Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Fine diamond jewellery supplier", "", ""),
    ("J S J Jewels", "Wholesaler / Manufacturer", "Mumbai", "Maharashtra", "Mumbai", "Diamond & Gold Jewellery", "Trade Listed", "", "https://www.justdial.com/", "B2B jewellery house", "", ""),
    ("Sangam Jewels N Gold LLP", "Wholesaler / Trader", "Mumbai", "Maharashtra", "Zaveri Bazaar, Mumbai", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Zaveri Bazaar bullion & diamond LLP", "022-23452745", ""),
    ("Antriksh Exim Diamond and Jewellery LLP", "Exporter / Wholesaler", "Mumbai", "Maharashtra", "Mumbai", "Diamond & Fine Jewellery", "Export Certified", "", "https://www.justdial.com/", "Diamond jewellery exporter", "", ""),
    ("Sundaram Chains Pvt. Ltd.", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "Zaveri Bazaar, Mumbai", "Gold Chains & Studded Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Established chain & jewellery supplier", "022-23414901", ""),
    ("Trident Corporation", "Wholesaler / Exporter", "Mumbai", "Maharashtra", "Mumbai", "Diamonds & Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Diamond trading house", "022-33527599", ""),

    # --- SURAT (+4) ---
    ("Shivam Jewels", "Manufacturer / Exporter", "Surat", "Gujarat", "Varachha / Surat", "Loose Natural Diamonds", "GIA / Trade Certified", "", "https://www.suratdiamondbourse.in/", "Surat diamond manufacturing house", "", ""),
    ("Ratilal Bechardas & Sons", "Manufacturer / Legacy", "Surat", "Gujarat", "Surat", "Diamonds & Fine Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Legacy Surat diamond & jewellery house", "+91 261 255 1241", ""),
    ("JB Diamonds Pvt. Ltd.", "Manufacturer / Exporter", "Surat", "Gujarat", "Surat / Mumbai", "Loose Natural Diamonds", "GIA / De Beers", "https://jbdiamonds.com", "https://jbdiamonds.com", "Major diamond manufacturer & exporter", "+91 22 2363 3633", ""),
    ("S. Vinodkumar Diamonds Pvt. Ltd.", "Manufacturer / Exporter", "Surat", "Gujarat", "Surat / BDB Mumbai", "Loose Natural Diamonds", "De Beers Sightholder / GIA", "", "https://www.suratdiamondbourse.in/", "Global diamond manufacturing house", "", ""),

    # --- DELHI / NCR (+4) ---
    ("Wadhwa Diamonds", "Wholesaler / Retailer", "Delhi/NCR", "Delhi", "Delhi", "Certified Natural Diamonds", "GIA / IGI", "https://wadhwadiamonds.com", "https://wadhwadiamonds.com", "Delhi diamond house", "", ""),
    ("Bansal & Sons Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "Delhi", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Established Delhi jeweller", "", ""),
    ("Jain Jewels (Kucha Mahajani)", "Wholesaler / Trader", "Delhi/NCR", "Delhi", "Kucha Mahajani, Chandni Chowk", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Historic Kucha Mahajani jeweller", "", ""),
    ("Jainam Jewels (Omaxe Mall)", "Retailer", "Delhi/NCR", "Delhi", "Omaxe Mall, Chandni Chowk", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Omaxe Mall Chandni Chowk showroom", "", ""),

    # --- JAIPUR (+12) ---
    ("Derewala Jewellery Industries Ltd.", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Sitapura Industrial Area, Jaipur", "Diamond, Gold & Silver Jewellery", "Export Certified", "https://derewala.com", "https://derewala.com", "Large-scale Jaipur jewellery exporter", "+91 141 409 9444", ""),
    ("Antriksh Exim Diamond and Jewellery LLP", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Sitapura, Jaipur", "Diamond & Gemstone Jewellery", "Export Certified", "", "https://www.justdial.com/", "Sitapura export unit", "", ""),
    ("Rajputana Beads Manufacturing Company", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Jaipur", "Gemstone Beads & Diamond Accents", "Trade Listed", "", "https://www.justdial.com/", "Established Jaipur gem manufacturer", "+91 141 266 0803", ""),
    ("Gem India Exports", "Exporter / Wholesaler", "Jaipur", "Rajasthan", "Johari Bazar, Jaipur", "Precious Stones & Diamond Jewellery", "Export Certified", "", "https://www.justdial.com/", "Johari Bazar gemstone exporter", "+91 141 256 7996", ""),
    ("K D Gems", "Wholesaler / Exporter", "Jaipur", "Rajasthan", "Johari Bazar, Jaipur", "Gemstones & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Johari Bazar gem house", "+91 141 256 8434", ""),
    ("Facet & Cabs International", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Johari Bazar, Jaipur", "Cut Gemstones & Diamonds", "Trade Listed", "", "https://www.justdial.com/", "International gem cutter & exporter", "+91 141 256 6194", ""),
    ("G.S. Enterprises", "Wholesaler / Trader", "Jaipur", "Rajasthan", "Jaipur", "Gemstones & Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Jaipur jewellery supplier", "", ""),
    ("PMKK Gems / Rashi Ratan Jaipur", "Wholesaler / Retailer", "Jaipur", "Rajasthan", "Jaipur", "Certified Gemstones & Diamonds", "Certified", "https://rashiratanjaipur.net", "https://rashiratanjaipur.net", "Online & wholesale gem house", "+91 99822 37222", "+91 99822 37222"),
    ("Gemjohri", "Retailer / Exporter", "Jaipur", "Rajasthan", "Jaipur", "Gemstones & Diamond Jewellery", "Certified", "https://gemjohri.com", "https://gemjohri.com", "Jaipur gem & jewellery brand", "", ""),
    ("AA Gems and Jewellery", "Manufacturer / Wholesaler", "Jaipur", "Rajasthan", "Jaipur", "Gemstones & Studded Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Jaipur gem & jewellery supplier", "", ""),
    ("Valentine Jewellery", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Jaipur", "Gold, Silver & Diamond Jewellery", "Export Certified", "", "https://www.justdial.com/", "Jaipur jewellery manufacturer", "+91 141 262 4441", ""),
    ("RS King Jewellers", "Independent Retailer", "Jaipur", "Rajasthan", "Jaipur", "Diamond & Gold Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Jaipur retail jeweller", "", ""),

    # --- HYDERABAD (+3) ---
    ("Kalasha Fine Jewels", "Retailer / Luxury", "Hyderabad", "Telangana", "Banjara Hills, Hyderabad", "Diamond, Jadau & Bridal Jewellery", "Certified", "https://kalashajewels.com", "https://kalashajewels.com", "Flagship Banjara Hills bridal showroom", "", ""),
    ("Chhaganlal Fine Jewellery", "Independent Retailer / Legacy", "Hyderabad", "Telangana", "Hyderabad", "Diamond, Gold & Antique Jewellery", "BIS / Certified", "https://chhaganlal.com", "https://chhaganlal.com", "Legacy Hyderabad fine jeweller", "", ""),
    ("Astro Gems & Sri Anuradha Diamonds", "Retailer / Wholesaler", "Hyderabad", "Telangana", "Abids, Hyderabad", "Certified Diamonds & Gemstones", "Certified", "", "https://www.justdial.com/", "Abids diamond & gemstone showroom", "", ""),

    # --- BENGALURU (+2) ---
    ("Prince Jewellery", "Retail Chain / Regional", "Bengaluru", "Karnataka", "Jayanagar, Bengaluru", "Diamond, Gold & Platinum Jewellery", "BIS / Certified", "https://princejewellery.com", "https://princejewellery.com", "Major South India jewellery chain", "+91 80 2663 8162", ""),
    ("Josco Jewellers", "Retail Chain / Regional", "Bengaluru", "Karnataka", "Jayanagar, Bengaluru", "Diamond, Gold & Platinum Jewellery", "BIS / Certified", "https://joscojewellers.com", "https://joscojewellers.com", "Leading South Indian retail chain", "+91 80 2657 0916", ""),

    # --- CHENNAI (+5) ---
    ("Kavitha Jewellers", "Independent Retailer", "Chennai", "Tamil Nadu", "Anna Nagar, Chennai", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Established Chennai jeweller", "+91 44 2626 1525", ""),
    ("Konika Jewellery Pvt Ltd", "Wholesaler / Retailer", "Chennai", "Tamil Nadu", "Sowcarpet, Chennai", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Sowcarpet jewellery house", "+91 44 2535 2333", ""),
    ("Panchratan Diamonds", "Wholesaler / Retailer", "Chennai", "Tamil Nadu", "Sowcarpet, Chennai", "Certified Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Sowcarpet diamond specialist", "+91 44 2539 3131", ""),
    ("Hiral Jewel", "Wholesaler / Retailer", "Chennai", "Tamil Nadu", "Chennai", "Diamond & Gold Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Chennai diamond supplier", "+91 99520 22522", "+91 99520 22522"),
    ("Bapalal & Co. Jewellers", "Independent Retailer / Legacy", "Chennai", "Tamil Nadu", "Cathedral Road, Chennai", "Natural Diamond & Heritage Jewellery", "Certified / Legacy", "https://bapalalandco.com", "https://bapalalandco.com", "Historic 1900+ Chennai diamond house", "+91 44 2811 3030", ""),

    # --- KOLKATA (+4) ---
    ("Satramdas Dhalamal Jewellers", "Independent Retailer / Legacy", "Kolkata", "West Bengal", "Park Street, Kolkata", "Diamond & Heritage Jewellery", "Certified", "", "https://www.justdial.com/", "Legacy Kolkata fine jeweller", "+91 33 2229 8132", ""),
    ("Diwansons Jewellers Pvt. Ltd.", "Independent Retailer", "Kolkata", "West Bengal", "Kolkata", "Diamond & Gold Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Kolkata retail jeweller", "", ""),
    ("Kar Jewellery House Pvt. Ltd.", "Independent Retailer", "Kolkata", "West Bengal", "Kolkata", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Established Kolkata jewellery house", "", ""),
    ("Swrnamayee Jewellers", "Independent Retailer", "Kolkata", "West Bengal", "Kolkata", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Kolkata jewellery showroom", "", ""),

    # --- AHMEDABAD (+7) ---
    ("Luire", "Retailer / Designer", "Ahmedabad", "Gujarat", "Ahmedabad", "Certified Diamond Jewellery", "Certified", "https://luire.in", "https://luire.in", "Modern diamond jewellery brand", "+91 79 4603 9169", ""),
    ("Kiah Diamond Jewellery", "Retailer / Brand", "Ahmedabad", "Gujarat", "CG Road / Satellite, Ahmedabad", "Certified Diamond Jewellery", "GIA / IGI / BIS", "", "https://www.justdial.com/", "Branded diamond jewellery showroom", "+91 79 2692 2011", ""),
    ("Amidhara Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Ahmedabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Ahmedabad fine jeweller", "+91 76240 22322", "+91 76240 22322"),
    ("Abhushan Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Ahmedabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Ahmedabad retail jeweller", "+91 98240 54311", "+91 98240 54311"),
    ("D Prattham Ornaments", "Wholesaler / Retailer", "Ahmedabad", "Gujarat", "Ahmedabad", "Gold & Diamond Ornaments", "Trade Listed", "", "https://www.justdial.com/", "Ahmedabad ornament supplier", "+91 98240 44211", "+91 98240 44211"),
    ("Nakoda Ornaments", "Wholesaler / Trader", "Ahmedabad", "Gujarat", "Manek Chowk, Ahmedabad", "Gold & Diamond Ornaments", "Trade Listed", "", "https://www.justdial.com/", "Manek Chowk jewellery house", "+91 79 2214 5322", ""),
    ("Agrawal Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Manek Chowk, Ahmedabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Manek Chowk jeweller", "+91 79 2214 8900", ""),

    # --- PUNE (+5) ---
    ("Rathod Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Camp / Pune", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Established Pune jeweller", "+91 20 2616 9700", ""),
    ("U.K. Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Pune", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Pune retail jeweller", "+91 20 2539 9898", ""),
    ("Rare Diamond Hub", "Wholesaler / Retailer", "Pune", "Maharashtra", "Camp, Pune", "Certified Diamonds & Jewellery", "Certified", "", "https://www.justdial.com/", "Camp diamond specialist", "+91 20 2605 0351", ""),
    ("Gold Mart Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Camp, Pune", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Camp retail showroom", "+91 20 2611 3881", ""),
    ("KRA Jewellers (K. Rajaram Ashtekar)", "Independent Retailer / Legacy", "Pune", "Maharashtra", "Pune", "Gold, Bridal & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Legacy Pune jewellery house", "+91 77220 99950", "+91 77220 99950"),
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
