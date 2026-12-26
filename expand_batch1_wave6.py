import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 6 verified Batch 1 records (Lab-Grown, Modern D2C & Omnichannel Diamond Brands)
NEW_RECORDS = [
    # --- MUMBAI (+6) ---
    ("Senco Gold & Diamonds (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Andheri West / Andheri East", "Certified Diamond & Gold", "BIS / IGI", "https://sencogoldanddiamonds.com", "https://sencogoldanddiamonds.com", "National retail chain", "1800-103-0017", "+91 76050 23222 / +91 89815 30033"),
    ("Indriya (Aditya Birla — Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Bandra Turner Rd / Oshiwara", "Bridal & Everyday Diamond", "BIS / Certified", "https://www.indriya.com", "https://www.indriya.com", "Aditya Birla flagship stores", "1800-210-8383", ""),
    ("Mia by Tanishq (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Andheri West / 20+ Mumbai stores", "Lightweight Everyday Diamond", "BIS / IGI", "https://www.miabytanishq.com", "https://www.miabytanishq.com", "20+ standalone Mumbai stores", "1800-266-0123", "+91 81473 49478"),
    ("KISNA Diamond & Gold (Mumbai)", "Retail Chain / Corporate", "Mumbai", "Maharashtra", "BKC / Santacruz / Vile Parle", "Natural & Lab-Grown Diamond", "IGI / BIS", "https://www.kisna.com", "https://www.kisna.com", "BKC corporate office & partner stores", "+91 81694 40000", "+91 89768 74310"),
    ("Limelight Lab Grown Diamonds (Mumbai)", "Retail Chain / HQ", "Mumbai", "Maharashtra", "Andheri West / Parsi Colony", "Type IIA CVD Lab-Grown Diamond", "IGI Certified", "https://limelightdiamonds.com", "https://limelightdiamonds.com", "Corporate HQ & experience stores", "+91 81694 69023 / +91 91363 13988", ""),
    ("GIVA (Mumbai)", "Retail Chain / D2C", "Mumbai", "Maharashtra", "Goregaon / Vashi / Dombivli", "Lab-Grown Diamond & Silver", "IGI Certified", "https://www.giva.co", "https://www.giva.co", "Multiple Mumbai & Navi Mumbai stores", "+91 92288 37724", "+91 92288 37724"),

    # --- SURAT (+5) ---
    ("Greenlab Diamonds", "Manufacturer / Exporter", "Surat", "Gujarat", "Gujarat Hira Bourse, Ichchhapore", "Lab-Grown CVD Diamonds", "IGI / GIA", "https://greenlab.diamonds", "https://greenlab.diamonds", "India's largest LGD grower/manufacturer", "+91 22 4073 0730", ""),
    ("Fiona Diamonds (Fiona Jewells — Surat)", "Manufacturer / Retail", "Surat", "Gujarat", "Balaji Road, Surat", "Lab-Grown Diamond & Moissanite", "IGI Certified", "https://www.fionadiamonds.com", "https://fionalabdiamond.com", "Surat operations & enquiries", "+91 99099 17788", "+91 99099 17788"),
    ("Limelight Lab Grown Diamonds (Surat)", "Retail Chain / B2B", "Surat", "Gujarat", "Surat", "Type IIA CVD Lab-Grown Diamond", "IGI Certified", "https://limelightdiamonds.com", "https://limelightdiamonds.com", "Leading CVD diamond brand", "+91 81694 69023", ""),
    ("Anjali LabTech (Anjali Diamonds)", "Manufacturer / Exporter", "Surat", "Gujarat", "Varachha Road, Surat", "Lab-Grown Diamonds", "IGI Certified", "https://anjalilabtech.com", "https://anjalilabtech.com", "Surat LGD manufacturer", "+91 261 255 4152", ""),
    ("Sonani Jewels", "Manufacturer / Exporter", "Surat", "Gujarat", "RJD Textile Park, Ichchhapore", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://sonanijewels.com", "https://sonanijewels.com", "Surat LGD jewellery manufacturer", "+91 99090 03578", "+91 99090 03578"),

    # --- DELHI / NCR (+3) ---
    ("Fiona Diamonds (Delhi/NCR)", "Retail Chain / LGD", "Delhi/NCR", "Delhi", "M Block Market, GK-1", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://www.fionadiamonds.com", "https://www.fionadiamonds.com", "GK-1 flagship showroom", "+91 89560 89560 / +91 85910 97501", "+91 89560 89560"),
    ("Limelight Diamonds (Delhi/NCR)", "Retail Chain / LGD", "Delhi/NCR", "Delhi", "Lajpat Nagar II / Rajouri Garden", "CVD Lab-Grown Solitaires", "IGI Certified", "https://limelightdiamonds.com", "https://limelightdiamonds.com", "Central Market & Rajouri stores", "+91 81694 69023 / +91 91363 13988", ""),
    ("KISNA Diamond & Gold (Delhi/NCR)", "Retail Chain / Brand", "Delhi/NCR", "Delhi / UP", "Dwarka Vegas Mall / Noida / Shahdara", "Natural & Lab-Grown Diamond", "IGI / BIS", "https://www.kisna.com", "https://www.kisna.com", "NCR mall & partner stores", "+91 81694 40000", "+91 89768 74310"),

    # --- JAIPUR (+5) ---
    ("GIVA (Jaipur)", "Retail Chain / D2C", "Jaipur", "Rajasthan", "Mall of Jaipur / Vaishali Nagar", "Lab-Grown Diamond & Silver", "IGI Certified", "https://www.giva.co", "https://www.giva.co", "Fine silver & LGD retail", "+91 92288 37724", "+91 92288 37724"),
    ("KISNA Diamond & Gold (Jaipur)", "Retail Chain / Brand", "Jaipur", "Rajasthan", "Vaishali Nagar / MI Road", "Natural & Lab-Grown Diamond", "IGI / BIS", "https://www.kisna.com", "https://www.kisna.com", "Jaipur retail footprint", "+91 81694 40000", "+91 89768 74310"),
    ("BlueStone (Jaipur)", "Retail Chain", "Jaipur", "Rajasthan", "Vaishali Nagar / Pacific Mall", "Certified Diamond Jewellery", "IGI / BIS", "https://www.bluestone.com", "https://www.bluestone.com", "Omnichannel fine jewellery", "1800-419-0066 / +91 89284 93562", ""),
    ("Senco Gold & Diamonds (Jaipur)", "Retail Chain", "Jaipur", "Rajasthan", "Pratap Nagar / MI Road", "Certified Diamond & Gold", "BIS / IGI", "https://sencogoldanddiamonds.com", "https://sencogoldanddiamonds.com", "National retail chain", "1800-103-0017", "+91 89815 30033"),
    ("Indriya (Aditya Birla — Jaipur)", "Retail Chain", "Jaipur", "Rajasthan", "Vaishali Nagar / Pacific Mall", "Bridal & Everyday Diamond", "BIS / Certified", "https://www.indriya.com", "https://www.indriya.com", "Aditya Birla jewellery brand", "1800-210-8383", ""),

    # --- HYDERABAD (+6) ---
    ("Limelight Diamonds (Hyderabad)", "Retail Chain / LGD", "Hyderabad", "Telangana", "Gachibowli, Old Mumbai Hwy", "CVD Lab-Grown Diamond", "IGI Certified", "https://limelightdiamonds.com", "https://limelightdiamonds.com", "Gachibowli showroom", "+91 81694 69023", ""),
    ("Fiona Diamonds (Hyderabad)", "Retail Chain / LGD", "Hyderabad", "Telangana", "Banjara Hills", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://www.fionadiamonds.com", "https://www.fionadiamonds.com", "Banjara Hills store", "+91 89560 89560", "+91 89560 89560"),
    ("GIVA (Hyderabad)", "Retail Chain / D2C", "Hyderabad", "Telangana", "Himayatnagar / Kondapur", "Lab-Grown Diamond & Silver", "IGI Certified", "https://www.giva.co", "https://www.giva.co", "Multiple Hyderabad stores", "+91 92288 37724", "+91 92288 37724"),
    ("KISNA Diamond & Gold (Hyderabad)", "Retail Chain / Brand", "Hyderabad", "Telangana", "Somajiguda / Sarath City / Inorbit", "Natural & Lab-Grown Diamond", "IGI / BIS", "https://www.kisna.com", "https://www.kisna.com", "Multiple Hyderabad mall stores", "+91 81694 40000", "+91 89768 74310"),
    ("Indriya (Aditya Birla — Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Kondapur / Dilsukhnagar", "Bridal & Everyday Diamond", "BIS / Certified", "https://www.indriya.com", "https://www.indriya.com", "Aditya Birla jewellery brand", "1800-210-8383", ""),
    ("Kushal's Fashion Jewellery (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Hyderabad Malls & High Streets", "Fashion, Silver & Ethnic", "Hallmarked Silver", "https://www.kushals.com", "https://www.kushals.com", "National fashion jewellery chain", "+91 95913 21696", "+91 95913 21696"),

    # --- BENGALURU (+5) ---
    ("Limelight Diamonds (Bengaluru)", "Retail Chain / LGD", "Bengaluru", "Karnataka", "Yeshwanthpur / Bengaluru", "CVD Lab-Grown Diamond", "IGI Certified", "https://limelightdiamonds.com", "https://limelightdiamonds.com", "Regional office & stores", "+91 81694 69023 / +91 70191 32151", ""),
    ("Fiona Diamonds (Bengaluru)", "Retail Chain / LGD", "Bengaluru", "Karnataka", "Indiranagar / Yelahanka Galleria", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://www.fionadiamonds.com", "https://www.fionadiamonds.com", "Two Bengaluru showrooms", "+91 91108 47263 / +91 90044 50137", "+91 89560 89560"),
    ("GIVA (Bengaluru HQ)", "Retail Chain / HQ", "Bengaluru", "Karnataka", "Kanakapura Rd / Brigade Rd / Marathahalli", "Lab-Grown Diamond & Silver", "IGI Certified", "https://www.giva.co", "https://www.giva.co", "GIVA corporate headquarters", "+91 92288 37724", "+91 92288 37724"),
    ("KISNA Diamond & Gold (Bengaluru)", "Retail Chain / Brand", "Bengaluru", "Karnataka", "Phoenix Marketcity / Mall of Asia", "Natural & Lab-Grown Diamond", "IGI / BIS", "https://www.kisna.com", "https://www.kisna.com", "Major mall stores", "+91 81694 40000", "+91 89768 74310"),
    ("True Diamond (Bengaluru)", "Retail Chain / LGD", "Bengaluru", "Karnataka", "12th Main, Indiranagar", "Lab-Grown & Natural Diamond", "IGI / GIA", "https://truediamond.in", "https://truediamond.in", "Indiranagar experience store", "+91 75063 78981", "+91 90760 09085"),

    # --- CHENNAI (+6) ---
    ("Limelight Diamonds (Chennai)", "Retail Chain / LGD", "Chennai", "Tamil Nadu", "Anna Nagar East / VR Chennai", "CVD Lab-Grown Diamond", "IGI Certified", "https://limelightdiamonds.com", "https://limelightdiamonds.com", "VR Chennai & Anna Nagar", "+91 81694 69023", ""),
    ("Fiona Diamonds (Chennai)", "Retail Chain / LGD", "Chennai", "Tamil Nadu", "Chennai (Online & Consults)", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://www.fionadiamonds.com", "https://www.fionadiamonds.com", "LGD solitaire specialist", "+91 89560 89560", "+91 89560 89560"),
    ("GIVA (Chennai)", "Retail Chain / D2C", "Chennai", "Tamil Nadu", "T Nagar / VR Chennai / Marina Mall", "Lab-Grown Diamond & Silver", "IGI Certified", "https://www.giva.co", "https://www.giva.co", "Multiple Chennai stores", "+91 92288 37724", "+91 92288 37724"),
    ("KISNA Diamond & Gold (Chennai)", "Retail Chain / Brand", "Chennai", "Tamil Nadu", "Nexus Vijaya Mall / T Nagar", "Natural & Lab-Grown Diamond", "IGI / BIS", "https://www.kisna.com", "https://www.kisna.com", "Vadapalani & T Nagar", "+91 81694 40000", "+91 89768 74310"),
    ("Indriya (Aditya Birla — Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "Chennai", "Bridal & Everyday Diamond", "BIS / Certified", "https://www.indriya.com", "https://www.indriya.com", "Aditya Birla jewellery brand", "1800-210-8383", ""),
    ("Kushal's Fashion Jewellery (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "VR Chennai Mall, Anna Nagar", "Fashion & Zircon Jewellery", "Hallmarked Silver", "https://www.kushals.com", "https://www.kushals.com", "VR Chennai showroom", "+91 95913 21696", "+91 95913 21696"),

    # --- KOLKATA (+4) ---
    ("GIVA (Kolkata)", "Retail Chain / D2C", "Kolkata", "West Bengal", "Camac St / Park St / Lake Mall", "Lab-Grown Diamond & Silver", "IGI Certified", "https://www.giva.co", "https://www.giva.co", "Multiple Kolkata stores", "+91 92288 37724", "+91 92288 37724"),
    ("KISNA Diamond & Gold (Kolkata)", "Retail Chain / Brand", "Kolkata", "West Bengal", "Kankurgachi / VIP Rd / Raghunathpur", "Natural & Lab-Grown Diamond", "IGI / BIS", "https://www.kisna.com", "https://www.kisna.com", "Kolkata retail footprint", "+91 81694 40000", "+91 89768 74310"),
    ("Kushal's Fashion Jewellery (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Kolkata", "Fashion & Ethnic Jewellery", "Hallmarked Silver", "https://www.kushals.com", "https://www.kushals.com", "National fashion chain", "+91 95913 21696", "+91 95913 21696"),
    ("Bhima Jewellery (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Kolkata (Online & Delivery)", "Gold & Certified Diamond", "BIS / IGI", "https://www.mybhima.com", "https://www.mybhima.com", "South India major chain", "1800-891-0916", "+91 74182 38636"),

    # --- AHMEDABAD (+4) ---
    ("Limelight Diamonds (Ahmedabad)", "Retail Chain / LGD", "Ahmedabad", "Gujarat", "Ahmedabad", "CVD Lab-Grown Diamond", "IGI Certified", "https://limelightdiamonds.com", "https://limelightdiamonds.com", "Ahmedabad store presence", "+91 81694 69023", ""),
    ("Fiona Diamonds (Ahmedabad)", "Retail Chain / LGD", "Ahmedabad", "Gujarat", "Ahmedabad (Online & Consults)", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://www.fionadiamonds.com", "https://www.fionadiamonds.com", "LGD solitaire specialist", "+91 89560 89560", "+91 89560 89560"),
    ("GIVA (Ahmedabad)", "Retail Chain / D2C", "Ahmedabad", "Gujarat", "South Bopal / Satellite / Gota", "Lab-Grown Diamond & Silver", "IGI Certified", "https://www.giva.co", "https://www.giva.co", "Multiple Ahmedabad outlets", "+91 92288 37724", "+91 92288 37724"),
    ("Jewelbox (Ahmedabad)", "Retail Chain / LGD", "Ahmedabad", "Gujarat", "Ahmedabad (Online & Pan-India)", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "Laser-engraved LGD brand", "+91 91632 94444", "+91 91632 94444"),

    # --- PUNE (+5) ---
    ("Limelight Diamonds (Pune)", "Retail Chain / LGD", "Pune", "Maharashtra", "Bund Garden / Balewadi / Amanora", "CVD Lab-Grown Diamond", "IGI Certified", "https://limelightdiamonds.com", "https://limelightdiamonds.com", "Three Pune showrooms", "+91 81694 69023", ""),
    ("Fiona Diamonds (Pune)", "Retail Chain / LGD", "Pune", "Maharashtra", "Jewel Square Mall, Koregaon Park", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://www.fionadiamonds.com", "https://www.fionadiamonds.com", "Koregaon Park showroom", "+91 98929 56723 / +91 89560 89560", "+91 89560 89560"),
    ("True Diamond (Pune)", "Retail Chain / LGD", "Pune", "Maharashtra", "Phoenix Marketcity, Viman Nagar", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://truediamond.in", "https://truediamond.in", "Viman Nagar showroom", "+91 70399 84361", "+91 90760 09085"),
    ("GIVA (Pune)", "Retail Chain / D2C", "Pune", "Maharashtra", "Pune Malls & High Streets", "Lab-Grown Diamond & Silver", "IGI Certified", "https://www.giva.co", "https://www.giva.co", "Multiple Pune stores", "+91 92288 37724", "+91 92288 37724"),
    ("Jewelbox (Pune)", "Retail Chain / LGD", "Pune", "Maharashtra", "Pune (Online & Pan-India)", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "LGD retail & D2C", "+91 91632 94444", "+91 91632 94444"),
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
