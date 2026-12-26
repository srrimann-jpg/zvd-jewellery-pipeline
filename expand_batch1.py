import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# New verified Batch 1 expansion records
# Tuple: (business_name, business_type, city, state, hub_area, diamond_focus, certifications, website, source_url, notes, phone, whatsapp)
NEW_RECORDS = [
    # --- MUMBAI (+5) ---
    ("TBZ — The Original (Tribhovandas Bhimji Zaveri)", "Retail Chain / Legacy", "Mumbai", "Maharashtra", "Zaveri Bazaar / Borivali / Thane", "Bridal Gold & Lightweight Diamond", "BIS / GIA / IGI", "https://www.tbztheoriginal.com", "https://www.tbztheoriginal.com", "One of India's oldest legacy jewellers", "+91 22 4925 5000", ""),
    ("TBZ Sons (Opera House)", "Independent Retailer", "Mumbai", "Maharashtra", "Opera House", "Certified Diamond & Gold Coins", "BIS / Certified", "https://tbzsons.com", "https://tbzsons.com", "Opera House flagship branch", "+91 98207 55663", "+91 98207 55663"),
    ("Waman Hari Pethe (WHP Jewellers)", "Retail Chain / Legacy", "Mumbai", "Maharashtra", "Dadar / Goregaon / Thane", "Maharashtrian Gold & Diamond", "BIS / Certified", "https://www.whpjewellers.com", "https://www.whpjewellers.com", "Major Maharashtra heritage chain", "", ""),
    ("Renu Oberoi Luxury Jewellery", "Designer / Boutique", "Mumbai", "Maharashtra", "South Mumbai / Bandra", "Avant-Garde Designer Diamond", "Certified", "https://www.renuoberoi.com", "https://www.renuoberoi.com", "Luxury bespoke diamond studio", "", ""),
    ("Anmol Jewellers", "Luxury Retailer", "Mumbai", "Maharashtra", "Bandra West", "Bridal Diamond & Polki", "Certified", "https://www.anmoljewellers.in", "https://www.anmoljewellers.in", "Premier Bandra luxury diamond house", "", ""),

    # --- SURAT (+5) ---
    ("Sheetal Group (Sheetal Jewellery)", "Manufacturer / Exporter", "Surat", "Gujarat", "A.K. Road, Varachha", "Natural Diamonds & Jewellery", "De Beers Sightholder", "https://www.sheetal.co", "https://www.sheetal.co", "Major Surat diamond & jewellery group", "+91 261 250 7000", ""),
    ("Sanghavi Exports", "Manufacturer / Exporter", "Surat", "Gujarat", "Mahidharpura", "Loose Natural Diamonds", "Trade Listed", "", "https://www.justdial.com/", "Established Mahidharpura diamond exporter", "", ""),
    ("Karp Impex (KARP Group)", "Manufacturer / Exporter", "Surat", "Gujarat", "Lal Darwaja", "Polished Natural Diamonds", "De Beers Sightholder", "https://www.karpgroup.com", "https://www.karpgroup.com", "Global Sightholder diamond group", "+91 22 4060 8888", ""),
    ("Dimexon", "Manufacturer / Exporter", "Surat", "Gujarat", "Haripura, Surat", "Polished Diamonds & Jewellery", "De Beers Sightholder", "https://dimexon.com", "https://dimexon.com", "Global diamond manufacturer", "+91 22 6635 7777", ""),
    ("Rosy Blue (India) Pvt. Ltd.", "Manufacturer / Exporter", "Surat", "Gujarat", "Mahidharpura / Nanpura", "Rough & Polished Diamonds", "De Beers Sightholder", "https://rosyblue.in", "https://rosyblue.in", "One of the world's largest diamond groups", "+91 22 6665 0000", ""),

    # --- DELHI / NCR (+4) ---
    ("PP Jewellers", "Retail Chain / Legacy", "Delhi/NCR", "Delhi", "Pitampura / Karol Bagh", "Bridal Gold & Certified Diamond", "BIS / Certified", "https://www.theppjewellers.com", "https://www.theppjewellers.com", "Prominent North India jeweller", "+91 93113 47670 / +91 88002 06718", ""),
    ("Shri Ram Hari Ram Jewellers", "Independent Retailer / Legacy", "Delhi/NCR", "Delhi", "Dariba Kalan, Chandni Chowk", "Fine Diamond & Heritage Gold", "BIS / Certified", "https://shriramhariram.com", "https://shriramhariram.com", "Historic Chandni Chowk landmark house", "+91 98734 12587 / +91 11 2327 6156", ""),
    ("Mehrasons Jewellers", "Independent Retailer / Legacy", "Delhi/NCR", "Delhi", "South Ex / Janpath / Karol Bagh", "Certified Diamond & Polki", "BIS / Certified", "https://www.akm.co.in", "https://www.akm.co.in", "Legacy Delhi diamond & bridal brand", "+91 11 4164 6410", ""),
    ("Shubh Gems", "Retailer / Gemstone House", "Delhi/NCR", "Delhi", "Lajpat Nagar", "Diamond & Certified Gemstones", "Certified", "https://www.shubhgems.com", "https://www.shubhgems.com", "Lajpat Nagar gemstone & diamond store", "+91 8010 555 111", "+91 8010 555 111"),

    # --- JAIPUR (+4) ---
    ("Birdhichand Ghanshyamdas Jewellers", "Independent Retailer / Legacy", "Jaipur", "Rajasthan", "MI Road", "Luxury Diamond, Jadau & Bridal", "Certified", "https://www.bgjewellers.in", "https://www.bgjewellers.in", "Iconic MI Road luxury jeweller", "+91 141 237 9228", ""),
    ("Amrapali Jewels", "Manufacturer / Luxury Brand", "Jaipur", "Rajasthan", "Ashok Marg, C-Scheme", "Heritage & Diamond Jewellery", "Certified", "https://amrapalijewels.com", "https://amrapalijewels.com", "Global Indian luxury jewellery house", "+91 141 282 2700 / +91 98288 75550", "+91 72298 35888"),
    ("Rambhajos (Rambhajo's)", "Independent Retailer / Maker", "Jaipur", "Rajasthan", "C-Scheme, Jaipur", "Jadau, Polki & Diamond Bridal", "Certified", "https://rambhajo.com", "https://rambhajo.com", "Multi-generation Jaipur jewellery house", "+91 141 402 7333", "+91 91161 88502"),
    ("Sunita Shekhawat", "Designer / Boutique", "Jaipur", "Rajasthan", "Sardar Patel Marg, C-Scheme", "Meenakari & Diamond Couture", "Certified", "https://sunitashekhawat.com", "https://sunitashekhawat.com", "Haute couture diamond & enamel house", "+91 141 236 1385 / +91 99297 77005", ""),

    # --- HYDERABAD (+4) ---
    ("PMJ Jewels", "Retail Chain / Manufacturer", "Hyderabad", "Telangana", "Road No. 10, Jubilee Hills", "Fine Diamond & Bridal Jewellery", "BIS / IGI", "https://www.pmjjewels.com", "https://www.pmjjewels.com", "Major South India diamond brand", "+91 80088 86888 / +91 80080 19281", "+91 80088 33333"),
    ("Mangatrai (Darpan / Pearls)", "Retail Chain / Legacy", "Hyderabad", "Telangana", "Punjagutta / Banjara Hills / Jubilee Hills", "Pearls, Gold & Diamond Jewellery", "BIS / Certified", "https://mangatrai.com", "https://mangatrai.com", "Historic Hyderabad pearl & diamond brand", "+91 78936 53232 / +91 91000 09220", "+91 78936 53232"),
    ("Sri Jagdamba Pearls (Jpearls)", "Retail Chain / Legacy", "Hyderabad", "Telangana", "MG Road, Secunderabad / Gachibowli", "Pearls & Diamond Jewellery", "Certified", "https://www.jpearls.com", "https://www.jpearls.com", "Well-known Hyderabad pearl & diamond chain", "+91 9555 300 600", "+91 72077 74202"),
    ("GRT Jewellers (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Somajiguda / Kukatpally", "Certified & Uncut Diamonds", "BIS / IGI", "https://www.grtjewels.com", "https://www.grtjewels.com", "South India major retail chain", "1800-599-1515", "+91 73582 51515"),

    # --- BENGALURU (+5) ---
    ("Navrathan Jewellers", "Independent Retailer / Legacy", "Bengaluru", "Karnataka", "MG Road / Jayanagar", "Diamond, Polki, Kundan & Heritage", "BIS / Certified", "https://navrathan.com", "https://navrathan.com", "Legacy Bengaluru jewellery house", "+91 80 2558 4346 / +91 91087 01007", "+91 91087 01007"),
    ("Ganjam (Ganjam Nagappa & Son)", "Luxury Retailer / Maker", "Bengaluru", "Karnataka", "UB City / Infantry Road", "Luxury Handcrafted Diamond & Platinum", "Certified", "https://ganjam.com", "https://ganjam.com", "Heritage luxury diamond house", "", ""),
    ("Shree Sai Gold Palace", "Retail Chain", "Bengaluru", "Karnataka", "Basavanagudi / HSR / Yelahanka", "Gold & Certified Diamond Jewellery", "BIS / Certified", "https://saigoldpalace.com", "https://saigoldpalace.com", "Multi-branch Bengaluru jeweller", "+91 80 4353 3533 / +91 63669 29823", "+91 63669 29823"),
    ("Jos Alukkas (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Rajajinagar / Jayanagar / HSR", "Gold, Diamond & Platinum", "BIS / IGI", "https://www.josalukkasonline.com", "https://www.josalukkasonline.com", "Major South India retail chain", "+91 86060 83922", ""),
    ("Abaran Timeless Jewellery", "Independent Retailer / Chain", "Bengaluru", "Karnataka", "MG Road / JP Nagar / Mahalaxmi Layout", "Certified Diamond Jewellery", "IGI / SGL / BIS", "https://abaran.com", "https://abaran.com", "Trusted Bengaluru diamond house", "1800-425-1935 / +91 80 2359 8600", ""),

    # --- CHENNAI (+4) ---
    ("Lalithaa Jewellery", "Retail Chain", "Chennai", "Tamil Nadu", "T Nagar / Pan-South", "Gold & Diamond Jewellery", "BIS / Certified", "https://www.lalithaajewellery.com", "https://www.lalithaajewellery.com", "High-volume South India jewellery chain", "+91 90999 99916 / +91 44 2814 1155", ""),
    ("VBJ (Vummidi Bangaru Jewellers)", "Independent Retailer / Legacy", "Chennai", "Tamil Nadu", "Anna Salai / Anna Nagar", "Certified Diamond & Silver/Gold", "BIS / GIA / IGI", "https://www.vummidi.com", "https://www.vummidi.com", "Iconic Chennai heritage jeweller", "+91 44 4903 3300 / +91 44 4288 8600", ""),
    ("Prince Jewellery", "Retail Chain / Legacy", "Chennai", "Tamil Nadu", "Cathedral Road / T Nagar", "Traditional & Diamond Jewellery", "BIS / Certified", "https://www.princejewellery.com", "https://www.princejewellery.com", "Established Chennai jewellery brand", "+91 44 4347 1900 / +91 44 4203 6000", ""),
    ("Khazana Jewellery", "Retail Chain", "Chennai", "Tamil Nadu", "T Nagar / Pan-South", "Certified Diamond & Gold", "BIS / IGI", "https://www.khazanajewellery.com", "https://www.khazanajewellery.com", "Major South India retail chain", "1800-571-7979 / +91 44 4229 7700", "+91 73051 46664"),

    # --- KOLKATA (+5) ---
    ("P.C. Chandra Jewellers", "Retail Chain / Legacy", "Kolkata", "West Bengal", "Bowbazar / Gariahat / Pan-India", "Gold & Certified Diamond Jewellery", "BIS / IGI", "https://pcchandraindia.com", "https://pcchandraindia.com", "Iconic Eastern India jewellery brand", "+91 80107 00400", ""),
    ("M.P. Jewellers (MPJ Jewellers)", "Retail Chain / Legacy", "Kolkata", "West Bengal", "Gariahat / Behala", "Gold & Diamond Jewellery", "BIS / Certified", "https://mpjjewellers.com", "https://mpjjewellers.com", "Well-known Kolkata regional chain", "+91 33 4001 4856 / +91 62923 38763", ""),
    ("B.C. Sen Jewellers", "Independent Retailer / Legacy", "Kolkata", "West Bengal", "Lee Road, Kolkata", "Bridal Gold & Certified Diamond", "BIS / Certified", "https://www.bcsenjewellers.com", "https://www.bcsenjewellers.com", "Historic Kolkata heritage jeweller", "+91 33 2290 1125", ""),
    ("Nemichand Bamalwa & Sons (NCB)", "Independent Retailer / Luxury", "Kolkata", "West Bengal", "Park Street / Middleton Row", "Fine Diamond & Bridal Jewellery", "Certified", "https://www.bamalwa.com", "https://www.bamalwa.com", "Upscale Park Street diamond atelier", "+91 33 2229 2222 / +91 99035 42222", "+91 99035 42222"),
    ("Sawansukha Jewellers", "Independent Retailer / Maker", "Kolkata", "West Bengal", "Camac Street / Circus Avenue", "Diamond, Jadau & Bridal", "Certified", "https://www.sawansukha.com", "https://www.sawansukha.com", "Established Kolkata diamond house", "+91 33 2289 5281", ""),

    # --- AHMEDABAD (+4) ---
    ("AB Jewels (Arvindbhai Bechardas)", "Independent Retailer / Legacy", "Ahmedabad", "Gujarat", "C.G. Road / Shivranjani", "Gold, Silver, Platinum & Diamond", "BIS / Certified", "https://www.abjewels.com", "https://www.abjewels.com", "Major Ahmedabad legacy showroom", "+91 79 4040 2525", ""),
    ("Kalamandir Jewellers", "Retail Chain / Regional", "Ahmedabad", "Gujarat", "Ahmedabad / Gujarat", "Bridal & Certified Diamond", "BIS / IGI", "https://www.kalamandirjewellers.com", "https://www.kalamandirjewellers.com", "Prominent Gujarat retail chain", "+91 95109 70230 / +91 79 2677 9900", "+91 95109 70230"),
    ("Ratan Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Ahmedabad", "BIS Gold & Certified Diamond", "BIS / Certified", "https://www.ratanjewellers.com", "https://www.ratanjewellers.com", "Trusted regional diamond jeweller", "+91 90335 88123", ""),
    ("Shree Ganesh Jewellers", "Independent Retailer / Trade", "Ahmedabad", "Gujarat", "Manek Chowk", "Gold, Silver & Diamond Studded", "BIS Hallmark", "", "https://www.indiamart.com/", "Generational Manek Chowk jeweller", "+91 95587 44169 / +91 79 3558 6470", "+91 95587 44169"),

    # --- PUNE (+1) ---
    ("Chandukaka Saraf (CS Jewels)", "Retail Chain / Legacy", "Pune", "Maharashtra", "Hadapsar / Kothrud / Raviwar Peth", "Gold & Certified Diamond Jewellery", "BIS / Certified", "https://csjewels.com", "https://csjewels.com", "Major Maharashtra jewellery chain", "1800-267-8555", "+91 92710 87500 / +91 77450 66066"),
]

# Read existing CSV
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
    row = list(rec) + [TODAY]
    existing_rows.append(row)
    added += 1

# Sort cleanly by city order then name
CITY_ORDER = ["Mumbai", "Surat", "Delhi/NCR", "Jaipur", "Hyderabad", "Bengaluru", "Chennai", "Kolkata", "Ahmedabad", "Pune"]
order_map = {c: i for i, c in enumerate(CITY_ORDER)}
existing_rows.sort(key=lambda r: (order_map.get(r[2], 99), r[0].lower()))

# Write Master CSV
with open(MASTER_CSV, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(headers)
    w.writerows(existing_rows)

# Per-city CSVs
city_groups = {}
for r in existing_rows:
    city_groups.setdefault(r[2], []).append(r)

for city, city_rows in city_groups.items():
    slug = city.lower().replace("/", "_").replace(" ", "_")
    with open(os.path.join(CITIES_DIR, f"{slug}.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(city_rows)

# Write sync_sheet.json for RAW Google Sheets upload (zero #ERROR!)
sheet_data = [headers] + existing_rows
with open(os.path.join(OUT_DIR, "sync_sheet.json"), "w", encoding="utf-8") as f:
    json.dump([{"op": "write", "range": f"'Master Database'!A1:M{len(sheet_data)}", "data": sheet_data}], f)

p_i, w_i = headers.index("phone"), headers.index("whatsapp")
with_phone = sum(1 for r in existing_rows if r[p_i])
with_wa = sum(1 for r in existing_rows if r[w_i])
print(f"Added: {added} | Total rows: {len(existing_rows)} | With phone: {with_phone} | With WhatsApp: {with_wa}")
for c in CITY_ORDER:
    cr = city_groups.get(c, [])
    cp = sum(1 for r in cr if r[p_i])
    cw = sum(1 for r in cr if r[w_i])
    print(f"  {c}: {len(cr)} total ({cp} phone, {cw} WA)")

# Rebuild Excel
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
