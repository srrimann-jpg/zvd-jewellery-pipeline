import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 5 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+5) ---
    ("Zoya (House of Tata — Mumbai)", "Luxury Boutique", "Mumbai", "Maharashtra", "South Mumbai / Bandra", "Bespoke Luxury Diamond", "GIA / IGI / BIS", "https://www.zoya.in", "https://www.zoya.in", "Tata luxury diamond boutique", "1800-266-0123", "+91 81473 49461"),
    ("Kalyan Jewellers (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Bandra / Thane / Andheri", "Certified Diamond Jewellery", "BIS / IGI", "https://www.kalyanjewellers.net", "https://www.kalyanjewellers.net", "National retail chain", "1800-425-7333", ""),
    ("Malabar Gold & Diamonds (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Zaveri Bazaar / Vashi / Bandra", "Mine Diamond Collection", "IGI / GIA / BIS", "https://www.malabargoldanddiamonds.com", "https://www.malabargoldanddiamonds.com", "Global retail chain", "1800-572-0916 / +91 95629 16916", "+91 91677 80916"),
    ("CaratLane (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Bandra / Thane / Malad / Powai", "Lightweight Everyday Diamond", "IGI / BIS", "https://www.caratlane.com", "https://www.caratlane.com", "Tata-backed omnichannel brand", "+91 44 6607 5200 / 1800-102-0103", "+91 73580 65888"),
    ("BlueStone (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Mumbai / MMR", "Certified Diamond Jewellery", "IGI / BIS", "https://www.bluestone.com", "https://www.bluestone.com", "Omnichannel fine jewellery", "1800-419-0066", ""),

    # --- SURAT (+2) ---
    ("Paladiya Brothers", "Manufacturer / Exporter", "Surat", "Gujarat", "Vasta Devdi Rd, Katargam", "Natural Polished Diamonds", "De Beers Sightholder", "https://www.pb.diamonds", "https://www.pb.diamonds", "Established Katargam manufacturer", "+91 261 253 1091 / +91 261 253 1092", ""),
    ("Bhavani Gems", "Manufacturer / Exporter", "Surat", "Gujarat", "Surat", "Natural Diamonds", "Trade Certified", "", "https://www.scribd.com/", "Registered Surat diamond house", "", ""),

    # --- DELHI / NCR (+4) ---
    ("Zoya (House of Tata — Delhi/NCR)", "Luxury Boutique", "Delhi/NCR", "Delhi", "South Extension I", "Bespoke Luxury Diamond", "GIA / IGI / BIS", "https://www.zoya.in", "https://www.zoya.in", "South Ex luxury boutique", "1800-266-0123", "+91 81473 49461"),
    ("GIVA (Delhi/NCR)", "Retail Chain / D2C", "Delhi/NCR", "Delhi", "Karol Bagh / Vasant Kunj / Dwarka", "Lab-Grown Diamond & Silver", "IGI Certified", "https://www.giva.co", "https://www.giva.co", "Popular D2C fine jewellery", "+91 92288 37724", "+91 92288 37724"),
    ("Kushal's Fashion Jewellery (Delhi)", "Retail Chain", "Delhi/NCR", "Delhi", "Moti Nagar / Shahpur Jat", "Fashion, Silver & Ethnic", "Hallmarked Silver", "https://www.kushals.com", "https://www.kushals.com", "National fashion jewellery chain", "+91 95913 21696", "+91 95913 21696"),
    ("Manohar Lal Jewellers", "Retail Chain / Legacy", "Delhi/NCR", "Delhi / UP / Haryana", "South Ex / Noida Sec 18 / Pitampura", "Diamond & Heritage Gold", "BIS / Certified", "https://manoharlaljewellers.in", "https://manoharlaljewellers.in", "Wide NCR heritage chain", "+91 80769 05999 / +91 98998 45554", "+91 80769 05999"),

    # --- JAIPUR (+2) ---
    ("Malabar Gold & Diamonds (Jaipur)", "Retail Chain", "Jaipur", "Rajasthan", "Tonk Road / Vaishali Nagar", "Mine Diamond Collection", "IGI / GIA / BIS", "https://www.malabargoldanddiamonds.com", "https://www.malabargoldanddiamonds.com", "Global retail chain", "+91 95629 16916 / 1800-572-0916", "+91 91677 80916"),
    ("J.K. Gems & Jewellers (Jaipur)", "Independent Retailer", "Jaipur", "Rajasthan", "Vaishali Nagar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Vaishali Nagar showroom", "", ""),

    # --- HYDERABAD (+5) ---
    ("Zoya (House of Tata — Hyderabad)", "Luxury Boutique", "Hyderabad", "Telangana", "Jubilee Hills", "Bespoke Luxury Diamond", "GIA / IGI / BIS", "https://www.zoya.in", "https://www.zoya.in", "Jubilee Hills luxury boutique", "1800-266-0123 / +91 80 4590 1111", "+91 87218 82424"),
    ("Bhima Jewellery (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Kukatpally / Hyderabad", "Gold & Certified Diamond", "BIS / IGI", "https://www.bhimajewellery.com", "https://www.bhimajewellery.com", "Major South India chain", "1800-121-9076 / 1800-891-0916", "+91 70229 81870"),
    ("Jos Alukkas (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "KPHB Colony, Kukatpally", "Gold, Diamond & Platinum", "BIS / IGI", "https://www.josalukkasonline.com", "https://www.josalukkasonline.com", "Major South India chain", "+91 40 2305 3916 / +91 93945 55916", ""),
    ("PC Jeweller (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Punjagutta", "Certified Diamond & Gold", "BIS / IGI", "https://www.pcjeweller.com", "https://www.pcjeweller.com", "Listed national retail chain", "1800-120-1434", "+91 76693 89128"),
    ("Mia by Tanishq (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Jubilee Hills / Inorbit Madhapur", "Lightweight Everyday Diamond", "BIS / IGI", "https://www.miabytanishq.com", "https://www.miabytanishq.com", "Modern diamond brand", "1800-266-0123", "+91 81473 49478"),

    # --- BENGALURU (+4) ---
    ("Zoya (House of Tata — Bengaluru)", "Luxury Boutique", "Bengaluru", "Karnataka", "Vittal Mallya / Lavelle Rd", "Bespoke Luxury Diamond", "GIA / IGI / BIS", "https://www.zoya.in", "https://www.zoya.in", "Luxury diamond boutique", "+91 63833 17577 / 1800-266-0123", "+91 81473 49461"),
    ("Kushal's Fashion Jewellery (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar / Malleswaram / Basavanagudi", "Fashion, Silver & Ethnic", "Hallmarked Silver", "https://www.kushals.com", "https://www.kushals.com", "Bengaluru-HQ fashion chain", "+91 95913 21696", "+91 95913 21696"),
    ("PC Jeweller (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar 3rd Block", "Certified Diamond & Gold", "BIS / IGI", "https://www.pcjeweller.com", "https://www.pcjeweller.com", "National retail chain", "1800-120-1434", "+91 76693 89128"),
    ("Indriya (Aditya Birla — Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar / Koramangala / Dickenson Rd", "Bridal & Everyday Diamond", "BIS / Certified", "https://www.indriya.com", "https://www.indriya.com", "Aditya Birla jewellery brand", "1800-210-8383", ""),

    # --- CHENNAI (+5) ---
    ("Zoya (House of Tata — Chennai)", "Luxury Boutique", "Chennai", "Tamil Nadu", "Taj Coromandel, Nungambakkam", "Bespoke Luxury Diamond", "GIA / IGI / BIS", "https://www.zoya.in", "https://www.zoya.in", "Luxury hotel boutique", "+91 95660 82195 / 1800-266-0123", "+91 81473 49461"),
    ("Bhima Jewellery (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "North Usman Road, T Nagar", "Gold & Certified Diamond", "BIS / IGI", "https://www.bhimagold.com", "https://www.bhimagold.com", "T Nagar flagship store", "+91 44 4277 4069 / 1800-121-9076", "+91 70229 81870"),
    ("Jos Alukkas (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "Chennai", "Gold, Diamond & Platinum", "BIS / IGI", "https://www.josalukkasonline.com", "https://www.josalukkasonline.com", "South India retail chain", "1800-212-4558", ""),
    ("Mia by Tanishq (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "Anna Nagar / Adyar", "Lightweight Everyday Diamond", "BIS / IGI", "https://www.miabytanishq.com", "https://www.miabytanishq.com", "Modern diamond brand", "+91 73050 36165 / 1800-266-0123", "+91 81473 49478"),
    ("PC Jeweller (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "Chennai", "Certified Diamond & Gold", "BIS / IGI", "https://www.pcjeweller.com", "https://www.pcjeweller.com", "National retail chain", "1800-120-1434", "+91 76693 89128"),

    # --- KOLKATA (+5) ---
    ("Zoya (House of Tata — Kolkata)", "Luxury Boutique", "Kolkata", "West Bengal", "Kolkata", "Bespoke Luxury Diamond", "GIA / IGI / BIS", "https://www.zoya.in", "https://www.zoya.in", "Virtual & boutique luxury diamond", "1800-266-0123", "+91 81473 49461"),
    ("Joyalukkas (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Azimganj House, Camac Street", "Diamond & Gold Jewellery", "BIS / Certified", "https://www.joyalukkas.in", "https://www.joyalukkas.in", "Camac Street showroom", "+91 33 2281 1555 / +91 96745 00916", ""),
    ("Indriya (Aditya Birla — Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "VIP Road, Raghunathpur", "Bridal & Everyday Diamond", "BIS / Certified", "https://www.indriya.com", "https://www.indriya.com", "Aditya Birla jewellery brand", "+91 80 3783 8739 / 1800-210-8383", ""),
    ("Jos Alukkas (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Kolkata", "Gold, Diamond & Platinum", "BIS / IGI", "https://www.josalukkasonline.com", "https://www.josalukkasonline.com", "South India major chain", "+91 86060 83922 / 1800-212-4558", ""),
    ("PC Jeweller (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Kolkata", "Certified Diamond & Gold", "BIS / IGI", "https://www.pcjeweller.com", "https://www.pcjeweller.com", "National retail chain", "1800-120-1434", "+91 76693 89128"),

    # --- AHMEDABAD (+4) ---
    ("Zoya (House of Tata — Ahmedabad)", "Luxury Boutique", "Ahmedabad", "Gujarat", "Palladium Mall, SG Highway", "Bespoke Luxury Diamond", "GIA / IGI / BIS", "https://www.zoya.in", "https://www.zoya.in", "Palladium Mall luxury boutique", "+91 81306 44600 / 1800-266-0123", "+91 81473 49461"),
    ("PC Jeweller (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "Panchvati Circle, C.G. Road", "Certified Diamond & Gold", "BIS / IGI", "https://www.pcjeweller.com", "https://www.pcjeweller.com", "C.G. Road showroom", "1800-120-1434", "+91 76693 89128"),
    ("TBZ — The Original (Ahmedabad)", "Retail Chain / Legacy", "Ahmedabad", "Gujarat", "C.G. Road / Shivranjani Cross Rd", "Bridal Gold & Lightweight Diamond", "BIS / GIA / IGI", "https://www.tbztheoriginal.com", "https://www.tbztheoriginal.com", "Major Ahmedabad TBZ stores", "+91 22 4925 5000", "+91 91000 94099"),
    ("KISNA Diamond & Gold (Ahmedabad)", "Retail Chain / Brand", "Ahmedabad", "Gujarat", "Maninagar, Ahmedabad", "Natural & Lab-Grown Diamond", "IGI / BIS", "https://www.kisna.com", "https://www.kisna.com", "Hari Krishna Group retail arm", "+91 81694 40000", "+91 89768 74310"),

    # --- PUNE (+5) ---
    ("Zoya (House of Tata — Pune)", "Luxury Boutique", "Pune", "Maharashtra", "Aundh, Pune", "Bespoke Luxury Diamond", "GIA / IGI / BIS", "https://www.zoya.in", "https://www.zoya.in", "Aundh luxury boutique", "1800-266-0123", "+91 81473 49461"),
    ("TBZ — The Original (Pune)", "Retail Chain / Legacy", "Pune", "Maharashtra", "Bund Garden Rd / Swargate", "Bridal Gold & Lightweight Diamond", "BIS / GIA / IGI", "https://www.tbztheoriginal.com", "https://www.tbztheoriginal.com", "Two major Pune showrooms", "+91 22 4925 5000", "+91 91000 94099"),
    ("PC Jeweller (Pune)", "Retail Chain", "Pune", "Maharashtra", "Vision 9 Mall, Pimple Saudagar", "Certified Diamond & Gold", "BIS / IGI", "https://www.pcjeweller.com", "https://www.pcjeweller.com", "PCMC showroom", "1800-120-1434", "+91 76693 89128"),
    ("Mia by Tanishq (Pune)", "Retail Chain", "Pune", "Maharashtra", "Viman Nagar / JM Rd / Shivaji Nagar", "Lightweight Everyday Diamond", "BIS / IGI", "https://www.miabytanishq.com", "https://www.miabytanishq.com", "8+ Pune outlets", "1800-266-0123", "+91 81473 49478"),
    ("KISNA Diamond & Gold (Pune)", "Retail Chain / Brand", "Pune", "Maharashtra", "Wakad / Hadapsar / Viman Nagar", "Natural & Lab-Grown Diamond", "IGI / BIS", "https://www.kisna.com", "https://www.kisna.com", "Multiple Pune retail stores", "+91 81694 40000", "+91 89768 74310"),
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
