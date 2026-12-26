import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 3 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+3) ---
    ("Farah Khan Fine Jewellery", "Designer / Luxury", "Mumbai", "Maharashtra", "Bandra / South Mumbai", "Bespoke Diamond & Gemstone", "Certified", "https://farahkhanworld.com", "https://farahkhanworld.com", "Celebrity designer diamond house", "+91 22 2651 8888 / +91 76850 00045", ""),
    ("Mahesh Notandass Fine Jewellery", "Luxury Retailer", "Mumbai", "Maharashtra", "Bandra West", "Diamond & Polki Bridal", "Certified", "", "https://www.justdial.com/", "Premier Bandra luxury jeweller", "", ""),
    ("Bherumal Shamandas Jewellers", "Independent Retailer / Legacy", "Mumbai", "Maharashtra", "Bandra / Linking Road", "Bridal Polki, Kundan & Diamond", "Certified", "", "https://www.justdial.com/", "Legacy Mumbai luxury jewellery house", "", ""),

    # --- SURAT (+5) ---
    ("Sanghvi & Sons", "Manufacturer / Exporter", "Surat", "Gujarat", "Galemandi / Ved Road", "Natural Polished Diamonds", "De Beers Sightholder", "https://www.sanghvisons.com", "https://www.sanghvisons.com", "Major Surat diamond manufacturer", "+91 261 242 0033 / +91 261 242 0055", ""),
    ("Star Rays", "Manufacturer / Exporter", "Surat", "Gujarat", "Khand Bazar, Varachha Road", "Natural Polished Diamonds", "De Beers Sightholder / GIA", "https://starrays.com", "https://starrays.com", "Global polished diamond Sightholder", "+91 261 403 0444 / +91 261 255 4444", ""),
    ("Shairu Gems", "Manufacturer / Exporter", "Surat", "Gujarat", "Vasta Devdi Road / SDB", "Natural Polished Diamonds", "GIA / De Beers Sightholder", "https://shairugems.net", "https://shairugems.net", "Established 1976 diamond supplier", "", ""),
    ("Ankit Gems Pvt. Ltd.", "Manufacturer / Exporter", "Surat", "Gujarat", "Gujarat Hira Bourse / SDB", "Rough & Polished Diamonds", "De Beers Sightholder", "https://www.ankitgems.com", "https://www.ankitgems.com", "Renowned Surat diamond export house", "", ""),
    ("R. Rajesh Exports (RR)", "Manufacturer / Exporter", "Surat", "Gujarat", "Surat", "Natural Diamonds", "Trade Certified", "https://www.rrajesh.co", "https://www.rrajesh.co", "Large-scale natural diamond processor", "", ""),

    # --- DELHI / NCR (+3) ---
    ("Soni Sapphire", "Retail Chain", "Delhi/NCR", "Delhi / UP / Haryana", "Rajouri Garden / South Ex / Noida / Gurugram", "Diamond, Polki & Bridal", "BIS / Certified", "https://sonisapphire.com", "https://sonisapphire.com", "Wide NCR showroom footprint", "+91 11 4100 9219", "+91 92181 86978"),
    ("Shri Ji Jewellers (Karol Bagh)", "Independent Retailer", "Delhi/NCR", "Delhi", "Karol Bagh", "Gold, Silver & Diamond", "BIS Hallmark", "https://shrijijewellers.in", "https://shrijijewellers.in", "Karol Bagh fine jeweller", "+91 98914 28000 / +91 97182 48000", "+91 98914 28000"),
    ("P.C. Jeweller (PCJ)", "Retail Chain", "Delhi/NCR", "Delhi / NCR", "Karol Bagh / South Ex / Noida / Gurugram", "Certified Diamond & Gold", "BIS / IGI", "https://www.pcjeweller.com", "https://www.pcjeweller.com", "Listed national retail chain", "", "+91 76693 89128"),

    # --- JAIPUR (+4) ---
    ("Silver Mountain", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "MI Road, Panch Batti", "925 Silver, Gemstone & Diamond", "Export Certified", "https://www.silvermountaininc.com", "https://www.silvermountaininc.com", "Established 1990 MI Road exporter", "+91 141 400 1603", "+91 98873 28499"),
    ("Brasilgo Jewels (Toshniwal)", "Manufacturer / OEM", "Jaipur", "Rajasthan", "Sitapura Industrial Area", "Gold & Diamond Jewellery", "Export Certified", "https://www.brasilgojewels.com", "https://www.brasilgojewels.com", "Private-label Sitapura manufacturer", "", ""),
    ("K. Gems", "Wholesaler / Exporter", "Jaipur", "Rajasthan", "Tonk Road / Johari Bazaar", "Gemstones & Diamond Beads", "Trade Certified", "https://kgems.in", "https://kgems.in", "Loose gemstone & bead supplier", "", ""),
    ("Jewels and Art Emporium", "Independent Retailer / Legacy", "Jaipur", "Rajasthan", "MI Road, Opp. GPO", "Kundan-Meena & Diamond", "Certified", "https://jewelsandartemporium.com", "https://jewelsandartemporium.com", "MI Road fine jewellery house", "+91 91666 66902", "+91 91666 66902"),

    # --- HYDERABAD (+3) ---
    ("Vasavi Gold & Diamonds", "Independent Retailer", "Hyderabad", "Telangana", "Puppalaguda-Manikonda", "Gold & Diamond Jewellery", "BIS / Certified", "https://vasavigoldanddiamonds.com", "https://vasavigoldanddiamonds.com", "Designer gold & diamond store", "+91 95810 26453", "+91 95810 26453"),
    ("Sheetal Zaveri by Vithaldas", "Designer / Boutique", "Hyderabad", "Telangana", "Nandagiri Hills, Jubilee Hills", "Heritage & Diamond-Accented", "Certified", "https://sheetalzaveri.com", "https://sheetalzaveri.com", "Legacy Vithaldas flagship boutique", "+91 63099 36663", "+91 63099 36663"),
    ("Sri Vasavi Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "Dilsukhnagar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Dilsukhnagar local jeweller", "", ""),

    # --- BENGALURU (+4) ---
    ("Sri Krishna Diamonds & Jewellery", "Independent Retailer / Chain", "Bengaluru", "Karnataka", "Commercial St / HRBR Layout", "Natural Diamond & Gold", "BIS / Certified", "https://www.srikrishnadiamonds.com", "https://www.srikrishnadiamonds.com", "Commercial Street landmark", "+91 80 4030 1111 / +91 96069 66633", "+91 96069 66633"),
    ("Neelkanth Gold & Diamonds", "Retail Chain", "Bengaluru", "Karnataka", "Richmond Rd / HSR / HRBR", "Gold & Diamond Jewellery", "BIS / Certified", "https://myneelkanth.com", "https://myneelkanth.com", "Multi-branch Bengaluru jeweller", "", ""),
    ("Prathibha Jewellery House", "Independent Retailer", "Bengaluru", "Karnataka", "Richmond Circle", "Fine Gold & Diamond", "Certified", "https://prathibhajewelleryhouse.com", "https://prathibhajewelleryhouse.com", "Richmond Circle showroom", "", ""),
    ("Bharathi Jewelleries", "Independent Retailer", "Bengaluru", "Karnataka", "Rajajinagar", "Gold & Diamond Jewellery", "BIS Hallmark", "https://www.bharathijewelleries.com", "https://www.bharathijewelleries.com", "Rajajinagar showroom", "+91 81519 90333", ""),

    # --- CHENNAI (+3) ---
    ("Mehta Jewellery", "Independent Retailer / Legacy", "Chennai", "Tamil Nadu", "Alwarpet", "Certified Diamond & Legacy Gold", "GIA / IGI / BIS", "https://www.mehtajewellery.com", "https://www.mehtajewellery.com", "Alwarpet fine diamond house", "+91 98840 56666", ""),
    ("Bhanu Collections", "Retailer / Boutique", "Chennai", "Tamil Nadu", "Santhome High Road", "Jadau Kundan & Fine Jewellery", "Varies", "https://www.bhanucollections.com", "https://www.bhanucollections.com", "Santhome jewellery store", "", ""),
    ("VBC Jewellery (VBC Jewellers)", "Independent Retailer / Legacy", "Chennai", "Tamil Nadu", "G.N. Chetty Road, T Nagar", "Gold, Silver & Diamond", "BIS / Certified", "http://www.vbcjewellery.com", "http://www.vbcjewellery.com", "T Nagar established jeweller", "+91 99621 18994", ""),

    # --- KOLKATA (+2) ---
    ("A. Sirkar Jewellers", "Independent Retailer / Legacy", "Kolkata", "West Bengal", "Rash Behari Avenue", "Handcrafted Bengali Gold & Diamond", "BIS / Certified", "https://www.asirkar.com", "https://www.asirkar.com", "Heritage South Kolkata brand", "+91 33 4030 1711", "+91 90513 95392"),
    ("R.R. Jewellers", "Wholesaler / Retailer", "Kolkata", "West Bengal", "Burrabazar / Canning St", "Diamond-Studded & Fashion", "Trade Listed", "", "https://www.tradeindia.com/", "Burrabazar wholesale trader", "", ""),

    # --- AHMEDABAD (+2) ---
    ("Vardhman Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Ghatlodiya / Vasna", "Gold, Diamond & Silver", "BIS Hallmark", "", "https://www.justdial.com/", "Ahmedabad neighborhood jeweller", "", ""),
    ("Shagun Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Sabarmati / Naroda / Vatva", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Multi-area Ahmedabad jeweller", "", ""),

    # --- PUNE (+1) ---
    ("M.B. Ashtekar Jewellers", "Independent Retailer / Legacy", "Pune", "Maharashtra", "Kasba Peth", "Gold & Diamond Jewellery", "BIS Hallmark", "https://mbashtekarjewellers.com", "https://mbashtekarjewellers.com", "Kasba Peth heritage jeweller", "+91 74474 43792", ""),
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
