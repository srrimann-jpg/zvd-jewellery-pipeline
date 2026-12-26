import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 8 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+5) ---
    ("Jos Alukkas (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Mumbai (Online & Pan-India)", "Gold, Diamond & Platinum", "BIS / IGI", "https://www.josalukkasonline.com", "https://www.josalukkasonline.com", "Major South India retail chain", "1800-212-4558", ""),
    ("Bhima Jewellers (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Mumbai (Online & Pan-India)", "Certified Diamond & Gold", "BIS / IGI", "https://www.bhimagold.com", "https://www.bhimagold.com", "Century-old heritage chain", "1800-121-9076", "+91 70229 81870"),
    ("Aukera Jewellery (Mumbai)", "Retail Chain / LGD", "Mumbai", "Maharashtra", "Mumbai (Online & Metro)", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "High-clarity LGD specialist", "+91 87220 22268 / +91 90354 54656", "+91 95136 25121"),
    ("PMJ Jewels (Mumbai)", "Retail Chain / Manufacturer", "Mumbai", "Maharashtra", "Mumbai (Online & Bridal)", "Handcrafted Diamond Bridal", "BIS / IGI", "https://www.pmjjewels.com", "https://www.pmjjewels.com", "Major diamond bridal brand", "+91 80080 19281", "+91 80080 19281"),
    ("GRT Jewellers (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Mumbai (Online & Live Video)", "Certified Diamond & Gold", "BIS / IGI", "https://www.grtjewels.com", "https://www.grtjewels.com", "South India major institution", "1800-599-1515", "+91 73582 51515"),

    # --- SURAT (+1) ---
    ("Reliance Jewels (Surat)", "Retail Chain", "Surat", "Gujarat", "Adajan, Surat", "Certified Diamond & Gold", "BIS / IGI", "https://www.reliancejewels.com", "https://www.reliancejewels.com", "Adajan retail showroom", "1800-891-0001", ""),

    # --- DELHI / NCR (+4) ---
    ("Khazana Jewellery (Delhi/NCR)", "Retail Chain", "Delhi/NCR", "Delhi", "Preet Vihar, Vikas Marg", "Certified Diamond & Gold", "BIS / IGI", "https://www.khazanajewellery.com", "https://www.khazanajewellery.com", "Preet Vihar flagship showroom", "+91 11 4367 5900 / +91 44 4229 7700", "+91 73051 46664"),
    ("Joyalukkas (Delhi/NCR)", "Retail Chain", "Delhi/NCR", "Delhi / UP / Haryana", "South Ex / Pusa Rd / Noida Sec 18 / Gurugram", "Diamond & Gold Jewellery", "BIS / Certified", "https://www.joyalukkas.in", "https://www.joyalukkas.in", "4 major NCR showrooms", "+91 11 2433 3343 / +91 120 251 0916", "+91 99954 15000"),
    ("Bhima Jewellery (Delhi/NCR)", "Retail Chain", "Delhi/NCR", "Uttar Pradesh", "Sector 18, Noida", "Certified Diamond & Gold", "BIS / IGI", "https://www.bhimagold.com", "https://www.bhimagold.com", "Noida Sector 18 showroom", "1800-121-9076", "+91 70229 81870"),
    ("Jos Alukkas (Delhi/NCR)", "Retail Chain", "Delhi/NCR", "Delhi / NCR", "NCR (Online & Delivery)", "Gold, Diamond & Platinum", "BIS / IGI", "https://www.josalukkasonline.com", "https://www.josalukkasonline.com", "Pan-India online diamond retail", "1800-212-4558", ""),

    # --- JAIPUR (+5) ---
    ("True Diamond (Jaipur)", "Retail Chain / LGD", "Jaipur", "Rajasthan", "Pacific Mall, Mansarovar", "Lab-Grown & Natural Diamond", "IGI / GIA", "https://truediamond.in", "https://truediamond.in", "Mansarovar mall showroom", "+91 70398 44190", "+91 90760 09085"),
    ("Limelight Diamonds (Jaipur)", "Retail Chain / LGD", "Jaipur", "Rajasthan", "Jaipur", "CVD Lab-Grown Solitaires", "IGI Certified", "https://limelightdiamonds.com", "https://limelightdiamonds.com", "Jaipur store presence", "+91 81694 69023", ""),
    ("Aukera Jewellery (Jaipur)", "Retail Chain / LGD", "Jaipur", "Rajasthan", "Pacific Mall, Jaipur", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "Pacific Mall showroom", "+91 87220 22268", "+91 95136 25121"),
    ("Fiona Diamonds (Jaipur)", "Retail Chain / LGD", "Jaipur", "Rajasthan", "Jaipur (Online & Consults)", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://www.fionadiamonds.com", "https://www.fionadiamonds.com", "LGD solitaire specialist", "+91 89560 89560", "+91 89560 89560"),
    ("Jewelbox (Jaipur)", "Retail Chain / LGD", "Jaipur", "Rajasthan", "Jaipur (Online & Pan-India)", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "D2C LGD brand", "+91 91632 94444", "+91 91570 41191"),

    # --- HYDERABAD (+2) ---
    ("Thangamayil Jewellery (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Hyderabad (Online & Delivery)", "Gold & Certified Diamond", "BIS / Certified", "https://www.thangamayil.com", "https://www.thangamayil.com", "Listed Tamil Nadu chain", "1800-889-7080", "+91 93846 99886"),
    ("Sree Kumaran Thangamaligai (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Hyderabad (Online & South)", "Gold & Diamond Jewellery", "BIS / Certified", "https://www.sktmonline.com", "https://www.sktmonline.com", "South India retail group", "+91 75400 56747", "+91 99949 81888"),

    # --- BENGALURU (+5) ---
    ("PMJ Jewels (Bengaluru)", "Retail Chain / Manufacturer", "Bengaluru", "Karnataka", "Marathahalli / Exhibitions", "Handcrafted Diamond Bridal", "BIS / IGI", "https://www.pmjjewels.com", "https://www.pmjjewels.com", "Regional touchpoint & shows", "+91 80080 19281", "+91 80080 19281"),
    ("Mangatrai Neeraj (Bengaluru)", "Retail Chain / Legacy", "Bengaluru", "Karnataka", "Bengaluru Showroom", "Diamond, Polki & Pearls", "Certified", "https://www.mangatraineeraj.com", "https://www.mangatraineeraj.com", "Certified diamond & pearl brand", "+91 97045 40000 / +91 91000 09220", "+91 97045 40000"),
    ("TBZ — The Original (Bengaluru)", "Retail Chain / Legacy", "Bengaluru", "Karnataka", "Bengaluru (Online & Retail)", "Bridal Gold & Lightweight Diamond", "BIS / GIA / IGI", "https://www.tbztheoriginal.com", "https://www.tbztheoriginal.com", "National legacy brand", "+91 22 4925 5000", "+91 91000 94099"),
    ("PNG Jewellers (Bengaluru)", "Retail Chain / Legacy", "Bengaluru", "Karnataka", "Banashankari / Online", "Certified Diamond & Bridal", "BIS / IGI", "https://www.pngjewellers.com", "https://www.pngjewellers.com", "Maharashtra heritage brand", "1800-233-5005", "+91 92265 32904"),
    ("Thangamayil Jewellery (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Bengaluru (Online & Delivery)", "Gold & Certified Diamond", "BIS / Certified", "https://www.thangamayil.com", "https://www.thangamayil.com", "South India retail chain", "1800-889-7080", "+91 93846 99886"),

    # --- CHENNAI (+3) ---
    ("PMJ Jewels (Chennai)", "Retail Chain / Manufacturer", "Chennai", "Tamil Nadu", "Anna Nagar, Chennai", "Handcrafted Diamond Bridal", "BIS / IGI", "https://www.pmjjewels.com", "https://www.pmjjewels.com", "Anna Nagar showroom", "+91 80080 19281", "+91 80080 19281"),
    ("TBZ — The Original (Chennai)", "Retail Chain / Legacy", "Chennai", "Tamil Nadu", "Chennai (Online & Retail)", "Bridal Gold & Lightweight Diamond", "BIS / GIA / IGI", "https://www.tbztheoriginal.com", "https://www.tbztheoriginal.com", "National legacy brand", "+91 22 4925 5000", "+91 91000 94099"),
    ("Senco Gold & Diamonds (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "Chennai", "Certified Diamond & Gold", "BIS / IGI", "https://sencogoldanddiamonds.com", "https://sencogoldanddiamonds.com", "National retail chain", "1800-103-0017", "+91 89815 30033"),

    # --- KOLKATA (+1) ---
    ("Limelight Diamonds (Kolkata — Acropolis)", "Retail Chain / LGD", "Kolkata", "West Bengal", "Acropolis Mall / Kankurgachi / Gariahat", "CVD Lab-Grown Solitaires", "IGI Certified", "https://limelightdiamonds.com", "https://limelightdiamonds.com", "Three Kolkata showrooms", "+91 73045 18485 / +91 81694 69023", ""),

    # --- AHMEDABAD (+2) ---
    ("Aukera Jewellery (Ahmedabad)", "Retail Chain / LGD", "Ahmedabad", "Gujarat", "Ahmedabad (Online & Retail)", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "IGI-certified LGD specialist", "+91 87220 22268", "+91 95136 25121"),
    ("Indriya (Aditya Birla — Satellite)", "Retail Chain", "Ahmedabad", "Gujarat", "Vivan Square, Shivranjani, Satellite", "Bridal & Everyday Diamond", "BIS / Certified", "https://www.indriya.com", "https://www.indriya.com", "Satellite flagship store", "+91 79 4938 7488 / 1800-210-8383", ""),

    # --- PUNE (+2) ---
    ("GRT Jewellers (Pune)", "Retail Chain", "Pune", "Maharashtra", "Pune (Online & Video)", "Certified Diamond & Gold", "BIS / IGI", "https://www.grtjewels.com", "https://www.grtjewels.com", "South India major institution", "1800-599-1515", "+91 73582 51515"),
    ("Bhima Jewellers (Pune)", "Retail Chain", "Pune", "Maharashtra", "Pune (Online & Delivery)", "Certified Diamond & Gold", "BIS / IGI", "https://www.bhimagold.com", "https://www.bhimagold.com", "Heritage jewellery brand", "1800-121-9076", "+91 70229 81870"),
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
