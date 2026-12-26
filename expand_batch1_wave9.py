import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 9 verified Batch 1 independent jewellers, wholesalers & exporters
NEW_RECORDS = [
    # --- MUMBAI (+5) ---
    ("Vama Jewels (Glitz Mall)", "Independent Retailer / Wholesale", "Mumbai", "Maharashtra", "Glitz Mall, Kalbadevi", "Fine Diamond & Gold Jewellery", "Certified", "https://vamajewels.co.in", "https://vamajewels.co.in", "Kalbadevi & MIDC Andheri", "+91 93243 30941 / +91 99208 97971", "+91 93243 30941"),
    ("Vaima Jewels", "Retailer / Online", "Mumbai", "Maharashtra", "Mumbai", "Fine Diamond & Gold Jewellery", "Certified", "https://vaimajewels.com", "https://vaimajewels.com", "Direct diamond & gold retail", "+91 83697 60775", "+91 83697 60775"),
    ("Prakash Jewellers & Co.", "Independent Retailer", "Mumbai", "Maharashtra", "Abdul Rehman St / Santacruz East", "Diamond Jewellery & Bullion", "BIS Hallmark", "", "https://www.justdial.com/", "Established Mumbai jeweller", "+91 98209 35226 / +91 22 2341 2998", ""),
    ("Mehta Brothers Gems Pvt. Ltd.", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "GW-3010, BDB, BKC", "Diamonds & Gemstones", "BDB Member", "https://mehtasons1931.com", "https://www.zaubacorp.com/", "Bharat Diamond Bourse exporter", "", ""),
    ("Sagar Diamonds Ltd.", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "Nariman Point / BDB BKC", "Polished Diamonds & Jewellery", "Export Listed", "https://www.sagardiamonds.com", "https://www.sagardiamonds.com", "Listed diamond exporter", "+91 22 4976 4730", ""),

    # --- SURAT (+3) ---
    ("Mohit Diamonds Pvt. Ltd.", "Manufacturer / Exporter", "Surat", "Gujarat", "Princess Plaza, Varachha Rd", "Natural Polished Diamonds", "De Beers Sightholder", "https://www.mohitdiamonds.com", "https://www.debeersgroup.com/", "Global Sightholder manufacturer", "+91 261 256 2999 / +91 22 2672 5757", ""),
    ("Shraddha Gems", "Manufacturer / Exporter", "Surat", "Gujarat", "Kohinoor Rd, Varachha", "Natural & Lab-Grown Diamonds", "Certified", "https://www.shradhhagems.com", "https://www.shradhhagems.com", "Manufacturer & exporter", "+91 99300 98181 / +91 22 3392 8319", "+91 99300 98181"),
    ("Patel Sparkles", "Wholesaler / Online", "Surat", "Gujarat", "Surat", "Certified Loose & Solitaire Diamonds", "IGI / GIA", "https://patelsparkles.com", "https://patelsparkles.com", "Online certified diamond source", "+91 91632 94444", "+91 91632 94444"),

    # --- DELHI / NCR (+5) ---
    ("Jain Sons Jewellers", "Wholesaler / Retailer", "Delhi/NCR", "Delhi", "Dariba Kalan, Chandni Chowk", "Gold, Diamond & Polki", "BIS Hallmark", "https://jainsonsjewellers.in", "https://www.indiamart.com/", "Established Chandni Chowk jeweller", "+91 80478 04500", ""),
    ("Goel Jewels / Goel Sons", "Independent Retailer / Legacy", "Delhi/NCR", "Delhi", "Karol Bagh / Uttam Nagar", "Diamond Solitaires & Bridal", "BIS / Certified", "https://goelsonsjewellers.com", "https://goeljewels.com", "Est. 1935 Karol Bagh house", "", ""),
    ("Aggarwal Jewels", "Wholesaler / Retailer", "Delhi/NCR", "Delhi", "Ajmal Khan Rd, Karol Bagh", "IGI/GIA Diamond & Gold", "IGI / GIA / BIS", "https://aggarwaljewels.com", "https://aggarwaljewels.com", "Karol Bagh diamond showroom", "", ""),
    ("Mittal Diamonds", "Independent Retailer / LGD", "Delhi/NCR", "Delhi", "Bank Street, Karol Bagh", "Natural & Lab-Grown Diamonds", "Certified", "https://mittaldiamonds.in", "https://mittaldiamonds.in", "Sarafa Bazaar diamond jeweller", "+91 97171 34306", "+91 97171 34306"),
    ("Gupta Jewellers Pvt. Ltd.", "Independent Retailer / Legacy", "Delhi/NCR", "Delhi", "Dariba Kalan / Uttam Nagar", "Certified Diamond & Gold", "BIS / Certified", "https://guptajewellers.co.in", "https://www.indiamart.com/", "Legacy Delhi diamond jeweller", "", ""),

    # --- JAIPUR (+3) ---
    ("GR Silver Designs (GR Gems)", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Shastri Nagar, Jaipur", "Silver, Gemstone & Custom Jewellery", "Export Certified", "https://grsilverdesigns.com", "https://grsilverdesigns.com", "Custom gemstone manufacturer", "+91 98295 65256", "+91 98295 65256"),
    ("Jaipur Gems", "Luxury Retailer / Legacy", "Jaipur", "Rajasthan", "Jaipur / Mumbai / Chennai", "Fine Diamond & Gemstone", "Certified", "https://jaipurgems.com", "https://jaipurgems.com", "Renowned luxury diamond brand", "", ""),
    ("Soni Jewellers (Chandpole)", "Independent Retailer", "Jaipur", "Rajasthan", "Chandpole Bazar, Jaipur", "Gold, Polki & Gemstone", "BIS Hallmark", "", "https://www.scribd.com/", "Traditional Chandpole jeweller", "", ""),

    # --- HYDERABAD (+3) ---
    ("Sri Balaji Jewellers", "Independent Retailer / Legacy", "Hyderabad", "Telangana", "Abids / Banjara Hills", "Natural & Lab-Grown Diamond", "BIS / Certified", "https://sribalajijewelers.com", "https://sribalajijewelers.com", "Established Hyderabad jeweller", "", ""),
    ("P. Satyanarayan Sons Jewellers", "Independent Retailer / Legacy", "Hyderabad", "Telangana", "Hyderabad", "Bullion, Gold & Diamond", "BIS / Certified", "https://psatyanarayansons.com", "https://psatyanarayansons.com", "Est. 1949 legacy house", "", ""),
    ("Sri Laxmi Narasimha Jewellery Works", "Manufacturer / Retailer", "Hyderabad", "Telangana", "Alwal / Kukatpally / Uppal", "Custom Gold & Diamond", "Custom", "https://slnsjewelleryworks.com", "https://slnsjewelleryworks.com", "Custom ornament fabricator", "", ""),

    # --- BENGALURU (+1) ---
    ("Mahalakshmi Jewellers (Bengaluru)", "Independent Retailer", "Bengaluru", "Karnataka", "Bengaluru", "Gold & Diamond Jewellery", "BIS Hallmark", "https://mahalakshmijewellers.co.in", "https://mahalakshmijewellers.co.in", "Regional retail showroom", "", ""),

    # --- CHENNAI (+2) ---
    ("Shree Diamond (Nungambakkam)", "Independent Retailer / Trader", "Chennai", "Tamil Nadu", "Nungambakkam / T Nagar", "Loose & Studded Diamonds", "Certified", "https://shreediamond.co.in", "https://shreediamond.co.in", "Specialized diamond merchant", "+91 99627 98728", ""),
    ("Kerala Jewellers", "Retail Chain / Regional", "Chennai", "Tamil Nadu", "Pondy Bazaar T Nagar / Purasawalkam", "Gold & Diamond Jewellery", "BIS / Certified", "https://keralajewellers.in", "https://keralajewellers.in", "Three Chennai showrooms", "+91 44 2815 6711 / +91 98400 88324", "+91 93810 11742"),

    # --- KOLKATA (+4) ---
    ("A.K. Jewellers", "Manufacturer / Retailer", "Kolkata", "West Bengal", "Kolkata", "Natural Diamond & Gold", "Certified", "https://akjewellersindia.com", "https://akjewellersindia.com", "Kolkata diamond manufacturer", "+91 98746 10036 / +91 89104 29903", "+91 98746 10036"),
    ("R.B. Jewellers Pvt. Ltd.", "Wholesaler / Retailer", "Kolkata", "West Bengal", "Burrabazar, Kolkata", "Gold & Diamond Jewellery", "Trade Certified", "https://www.rbjeweller.in", "https://www.rbjeweller.in", "Burrabazar wholesale/retail", "+91 81674 95756 / +91 33 7964 3544", ""),
    ("M.P.P. Jewellers", "Independent Retailer / Legacy", "Kolkata", "West Bengal", "Kankurgachi, Kolkata", "Gold & Diamond Jewellery", "BIS Hallmark", "https://www.mppjewellerscal.com", "https://www.mppjewellerscal.com", "Kankurgachi showroom", "+91 33 2355 1223 / +91 89026 98983", ""),
    ("Iraa by MPJ", "Designer / Boutique", "Kolkata", "West Bengal", "Leela Roy Sarani, Kolkata", "Contemporary Diamond Jewellery", "Certified", "https://iraabympj.com", "https://iraabympj.com", "Modern diamond line by MPJ", "+91 62923 21232 / +91 98302 31494", "+91 62923 21232"),

    # --- AHMEDABAD (+2) ---
    ("Shreeji Jewellers (Ahmedabad)", "Retail Chain / Regional", "Ahmedabad", "Gujarat", "Chandlodiya / Gota / Bopal / Manek Chowk", "Certified Diamond & Bridal", "BIS / Certified", "https://www.shreejijewell.com", "https://www.shreejijewell.com", "Multi-branch Ahmedabad jeweller", "+91 98799 31296", "+91 98799 31296"),
    ("Bhagwati Jewellers", "Independent Retailer / Legacy", "Ahmedabad", "Gujarat", "Satellite Rd / Maninagar", "Natural & Lab-Grown Diamond", "BIS / Certified", "http://www.bhagwatijewellersjz.com", "https://bhagwatijewellerss.com", "Century-old heritage jeweller", "+91 79 2676 0015 / +91 94260 15416", "+91 94260 15416"),

    # --- PUNE (+3) ---
    ("Oswal Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Kasture Chowk, Ganj Peth", "Gold, Silver & Diamond", "BIS Hallmark", "https://www.oswaljeweller.com", "https://www.oswaljeweller.com", "Ganj Peth showroom", "+91 97673 51211 / +91 93717 04222", ""),
    ("Marathe Jewellers", "Independent Retailer / Legacy", "Pune", "Maharashtra", "Paud Road / Narayan Peth", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Established Pune jeweller", "+91 98221 14629 / +91 20 2545 7900", ""),
    ("Shinde Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Aundh / Manik Baug, Sinhagad Rd", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Local Pune jeweller", "+91 96734 34267", ""),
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
