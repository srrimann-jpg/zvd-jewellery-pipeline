import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 19 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+4) ---
    ("Aadi Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "Linking Road, Khar West", "Gold & Diamond Jewellery", "BIS / Certified", "https://aadijewellers.com", "https://aadijewellers.com", "Khar West showroom", "022 2648 8604 / +91 98202 93596", ""),
    ("Bhawri Diamond", "Retailer / Wholesaler", "Mumbai", "Maharashtra", "4th Road, Khar West", "Certified Diamond Jewellery", "Certified", "", "https://www.yellowpages.org.in/", "Khar West diamond house", "+91 98674 29295 / 022 2648 3974", ""),
    ("Pavitram Diamond Jewellery", "Retailer / Boutique", "Mumbai", "Maharashtra", "Juhu / Andheri West", "Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Near Hotel Sea Princess", "", ""),
    ("Fiona Diamonds (Lokhandwala)", "Retailer / LGD", "Mumbai", "Maharashtra", "Lokhandwala Complex, Andheri West", "Lab-Grown & Natural Diamonds", "IGI / GIA", "https://fionadiamonds.com", "https://fionadiamonds.com", "Lokhandwala showroom", "+91 77188 90374", ""),

    # --- SURAT (+5) ---
    ("K L Diamond", "Manufacturer / Wholesaler", "Surat", "Gujarat", "Ved Road, Surat", "Loose Diamonds", "Trade Listed", "", "https://www.sulekha.com/", "Ved Road diamond unit", "", ""),
    ("Goodluck Gems", "Manufacturer / Trader", "Surat", "Gujarat", "Ved Road, Surat", "Loose Diamonds", "Trade Listed", "", "https://www.sulekha.com/", "Ved Road gem firm", "", ""),
    ("KP Diamond Jewellery", "Retailer / Boutique", "Surat", "Gujarat", "Pal, Adajan, Surat", "Certified Diamond Jewellery", "Certified", "https://kpdiamondjewellery.com", "https://kpdiamondjewellery.com", "The Boulevard, Pal-Adajan", "+91 88662 34517", ""),
    ("Shivay Diamonds & Jewellery Manufacturers", "Manufacturer / Wholesaler", "Surat", "Gujarat", "Varachha Road, Kapodra", "Diamond Jewellery", "Trade Certified", "https://shivaydiamondsjewellery.com", "https://shivaydiamondsjewellery.com", "Kapodra manufacturing unit", "+91 91555 92555", ""),
    ("Vraj Diamonds", "Manufacturer / Exporter", "Surat", "Gujarat", "Varachha Road, Kapodra", "Loose Diamonds", "Trade Listed", "https://vrajdiamond.com", "https://vrajdiamond.com", "Saurashtra Diamond Estate", "+91 96645 17078", ""),

    # --- DELHI / NCR (+3) ---
    ("Diamondtree (Vasant Kunj)", "Retailer / Luxury", "Delhi/NCR", "Delhi", "Ambience Mall, Vasant Kunj", "Certified Diamond Jewellery", "Certified", "https://diamondtree.co.in", "https://diamondtree.co.in", "Ambience Mall showroom", "+91-9999307570", ""),
    ("Gandaram Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "Central Market, Lajpat Nagar II", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Central Market showroom", "", ""),
    ("Gold and Silver Palace", "Independent Retailer", "Delhi/NCR", "Delhi", "Kailash Colony Market, New Delhi", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Kailash Colony showroom", "", ""),

    # --- JAIPUR (+7) ---
    ("Gallant Jewelry", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "SEZ-II, Sitapura Industrial Area", "Gold & Diamond Jewellery", "Export Certified", "https://gallantjewelry.com", "https://gallantjewelry.com", "Sitapura SEZ manufacturer", "+91-9571073377", ""),
    ("Ashok Jewels", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "SEZ-II, Sitapura Industrial Area", "Diamond & Gemstone Jewellery", "Export Certified", "https://ashokjewels.com", "https://ashokjewels.com", "Sitapura SEZ unit", "+91-141-2957777", ""),
    ("K.L. Tambi & Sons", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "SEZ-1, Sitapura Industrial Area", "Diamond & Gemstone Jewellery", "Export Certified", "", "https://siajaipur.com/", "Sitapura SEZ member", "+91-9828111002", ""),
    ("Symphony Jewels Pvt. Ltd.", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "SEZ-II, Sitapura Industrial Area", "Diamond Jewellery", "Export Certified", "", "https://www.justdial.com/", "Sitapura SEZ exporter", "", ""),
    ("Pradeep Jewellers", "Independent Retailer", "Jaipur", "Rajasthan", "Haldiyon Ka Rasta, Johari Bazar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.yellowpages.org.in/", "Johari Bazar showroom", "+91-8233343888 / +91-9828363803", ""),
    ("M.S. Jewellers (Haldiyon Ka Rasta)", "Wholesaler / Retailer", "Jaipur", "Rajasthan", "Kanota Market, Haldiyon Ka Rasta", "Diamond & Gemstone Jewellery", "Trade Listed", "", "https://jaipurmedicaldirectory.com/", "Johari Bazar gem house", "+91-141-2575224 / +91-9829056224", ""),
    ("Bikaner Jewels", "Retailer / Wholesaler", "Jaipur", "Rajasthan", "MSB Ka Rasta, Johari Bazar", "Diamond & Polki Jewellery", "Trade Listed", "", "https://www.scribd.com/", "Panchratna, MSB Ka Rasta", "", ""),

    # --- HYDERABAD (+5) ---
    ("Shree Jewellers Eximp Pvt. Ltd.", "Exporter / Retailer", "Hyderabad", "Telangana", "Basheerbagh, Hyderabad", "Diamond & Gold Jewellery", "Certified", "https://shreejewellers.com", "https://shreejewellers.com", "Basheerbagh showroom", "+91 40 2322 2551", ""),
    ("Ridhi Sidhi Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "Basheerbagh, Hyderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.yellowpages.org.in/", "Opp. Hotel Veg Park", "+91 40 2322 2501", ""),
    ("Brinda Gold And Diamonds", "Independent Retailer", "Hyderabad", "Telangana", "Liberty Rd, Basheerbagh", "Gold & Diamond Jewellery", "BIS / Certified", "", "https://onlin.in/", "Hill Fort, Basheerbagh", "+91 92816 21024", ""),
    ("Venus Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "Chikkadpally Main Road", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Chikkadpally showroom", "", ""),
    ("Jagadamba Jewellers (Ram Nagar)", "Independent Retailer", "Hyderabad", "Telangana", "Ram Nagar, Chikkadpally", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Near Chikkadpally", "", ""),

    # --- BENGALURU (+3) ---
    ("Gāmi Diamonds", "Retailer / Boutique", "Bengaluru", "Karnataka", "RT Nagar, Bengaluru", "Certified Diamond Jewellery", "Certified", "", "https://localsaathi.in/", "RT Nagar diamond studio", "", ""),
    ("Pragati Jewels & Diamonds", "Independent Retailer", "Bengaluru", "Karnataka", "Vijayanagar, Bengaluru", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://localsaathi.in/", "Near Shri Maruthi Mandira", "", ""),
    ("Jewel House (Bannerghatta Road)", "Independent Retailer", "Bengaluru", "Karnataka", "Arakere Main Road, Bannerghatta Rd", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Bannerghatta Road showroom", "", ""),

    # --- CHENNAI (+3) ---
    ("Laxmi Jewellers (Guindy)", "Independent Retailer", "Chennai", "Tamil Nadu", "Ambal Nagar Main Road, Guindy", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.livechennai.com/", "Guindy showroom", "044-22251990 / +91 9444452704", ""),
    ("Chennai Diamonds", "Retailer / Boutique", "Chennai", "Tamil Nadu", "Gopalapuram / Royapettah", "Handmade Natural Diamond Jewellery", "Certified", "https://chennaidiamonds.in", "https://chennaidiamonds.in", "Royapettah bespoke studio", "+91 7788993142 / +91 8248879850", ""),
    ("Limelight Diamonds (Express Avenue)", "Retailer / LGD", "Chennai", "Tamil Nadu", "Express Avenue Mall, Royapettah", "Lab-Grown Diamond Jewellery", "IGI Certified", "", "https://district.in/", "Express Avenue Mall store", "", ""),

    # --- KOLKATA (+4) ---
    ("Rupashree Jewellers", "Independent Retailer", "Kolkata", "West Bengal", "Rashbehari Avenue, Kolkata", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://kaam.com/", "Near Deshapriya Park", "+91 98308 82821", "+91 98308 82821"),
    ("Sun Point Jewellers", "Retailer / Wholesaler", "Kolkata", "West Bengal", "Zakaria Street, Burrabazar", "Certified Gemstones & Diamonds", "Certified", "https://sunpointjewellers.in", "https://sunpointjewellers.in", "Burrabazar showroom", "", ""),
    ("Narayans Jewellers", "Independent Retailer", "Kolkata", "West Bengal", "Near Simpark Mall, New Market", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "New Market showroom", "", ""),
    ("Sen & Sen Jewellers", "Independent Retailer", "Kolkata", "West Bengal", "Madge Lane, New Market", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Near New Market", "", ""),

    # --- AHMEDABAD (+8) ---
    ("Sphinx Luxury", "Retailer / LGD", "Ahmedabad", "Gujarat", "Sindhu Bhavan Road, Thaltej", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://sphinxluxury.com", "https://sphinxluxury.com", "SBR Thaltej showroom", "+91 93162 81243", ""),
    ("Izora India", "Retailer / LGD", "Ahmedabad", "Gujarat", "Sindhu Bhavan Marg, Bodakdev", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://izoraindia.com", "https://izoraindia.com", "Stellar, SBR Bodakdev", "+91 92655 37407", ""),
    ("Pramukh Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Science City Road, Sola", "Diamond, Antique & Polki", "Certified", "https://pramukhjeweller.com", "https://pramukhjeweller.com", "Fortune Business Hub, Sola", "+91 99044 50916", ""),
    ("Sarkar Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Science City Road, Sola", "Jadtar, Polki & Diamond", "Certified", "https://sarkarjewellers.com", "https://sarkarjewellers.com", "Saga Enstin, Sola", "+91 79 2692 5678", ""),
    ("Shreerang Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Science City Road, Sola", "Real Diamond, Gold & Silver", "Certified", "https://shreerangjewellers.in", "https://shreerangjewellers.in", "The Capital 2, Sola", "+91 98981 14799", ""),
    ("Priti Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Science City Road, Ahmedabad", "Gold & Diamond Jewellery", "BIS Hallmark", "https://pritijewellers.co.in", "https://pritijewellers.co.in", "Shafalya Elegance", "+91 99982 77925 / +91 84010 52943", ""),
    ("Shree Chamunda Ornaments", "Wholesaler / Retailer", "Ahmedabad", "Gujarat", "Manek Chowk, Ahmedabad", "Gold & Diamond Ornaments", "Trade Listed", "", "https://www.yellowpages.org.in/", "M.G. Haveli Rd, Manek Chowk", "+91 79 22141535 / +91 98240 17753", ""),
    ("Choksi Jewellers (Manek Chowk)", "Wholesaler / Retailer", "Ahmedabad", "Gujarat", "Manek Chowk, Ahmedabad", "Diamond Sets & Necklaces", "Trade Listed", "", "https://www.indiamart.com/", "Manek Chowk diamond house", "+91 80482 04055", ""),

    # --- PUNE (+2) ---
    ("Candere by Kalyan Jewellers (Pimple Saudagar)", "Retailer / Brand", "Pune", "Maharashtra", "Pimple Saudagar, Pune", "Certified Natural Diamonds", "BIS / Certified", "", "https://promanage.biz/", "Pimple Saudagar store", "", ""),
    ("Gargi by PNG (Pimple Saudagar)", "Retailer / Brand", "Pune", "Maharashtra", "Kunal Icon Road, Pimple Saudagar", "Fashion & Diamond Jewellery", "Certified", "", "https://district.in/", "Near Shivar Chowk", "", ""),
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
