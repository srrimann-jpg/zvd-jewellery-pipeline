import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 7 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+5) ---
    ("Fiona Diamonds (Mumbai HQ)", "Retail Chain / HQ", "Mumbai", "Maharashtra", "Opera House / Lokhandwala Andheri West", "Lab-Grown Diamond & Solitaires", "IGI Certified", "https://www.fionadiamonds.com", "https://www.fionadiamonds.com", "Head office & Lokhandwala store", "+91 89560 89560", "+91 89560 89560"),
    ("True Diamond (Mumbai)", "Retail Chain / LGD", "Mumbai", "Maharashtra", "Kohinoor Square Dadar / Oberoi Mall Goregaon", "Lab-Grown & Natural Diamond", "IGI / GIA", "https://truediamond.in", "https://truediamond.in", "Two Mumbai experience stores", "+91 90760 09085", "+91 90760 09085"),
    ("Jewelbox (Mumbai)", "Retail Chain / LGD", "Mumbai", "Maharashtra", "Borivali West, Mumbai", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "Mumbai showroom", "+91 91570 41191 / +91 91632 94444", "+91 91632 94444"),
    ("Kushal's Fashion Jewellery (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "R City Mall Ghatkopar / Malls", "Fashion & Zircon Jewellery", "Hallmarked Silver", "https://www.kushals.com", "https://www.kushals.com", "Mumbai mall outlets", "+91 95913 21696", "+91 95913 21696"),
    ("Joyalukkas (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Andheri West / Borivali", "Diamond & Gold Jewellery", "BIS / Certified", "https://www.joyalukkas.in", "https://www.joyalukkas.in", "Global retail chain", "+91 6827 422 224", "+91 99954 15000"),

    # --- SURAT (+6) ---
    ("Kalamandir Jewellers (Surat)", "Retail Chain / Regional", "Surat", "Gujarat", "Ghod Dod Rd / VIP Rd Vesu", "Bridal & Certified Diamond", "BIS / IGI", "https://www.kalamandirjewellers.com", "https://www.kalamandirjewellers.com", "Major Surat regional chain", "+91 95109 70230 / +91 261 229 5000", "+91 95109 70230"),
    ("Zaveri & Co. (Surat)", "Retail Chain / Regional", "Surat", "Gujarat", "Gujarat Regional Network", "Gold & Diamond Jewellery", "BIS / Certified", "https://www.zaveriandco.com", "https://www.zaveriandco.com", "Gujarat heritage brand", "+91 99252 38000", "+91 99252 38000"),
    ("Kalyan Jewellers (Surat)", "Retail Chain", "Surat", "Gujarat", "Ghod Dod Rd / Varachha / Dumas Rd", "Certified Diamond Jewellery", "BIS / IGI", "https://www.kalyanjewellers.net", "https://www.kalyanjewellers.net", "Three Surat showrooms", "+91 94091 98883 / +91 92288 42034", ""),
    ("Malabar Gold & Diamonds (Surat)", "Retail Chain", "Surat", "Gujarat", "Athwa Lines, Surat", "Mine Diamond Collection", "IGI / GIA / BIS", "https://www.malabargoldanddiamonds.com", "https://www.malabargoldanddiamonds.com", "Athwa Lines showroom", "+91 22 6230 0916", "+91 91677 80916"),
    ("CaratLane (Surat)", "Retail Chain", "Surat", "Gujarat", "Ghod Dod Road, Surat", "Lightweight Everyday Diamond", "IGI / BIS", "https://www.caratlane.com", "https://www.caratlane.com", "Ghod Dod Road store", "+91 44 6607 5200", "+91 73580 65888"),
    ("Mia by Tanishq (Surat)", "Retail Chain", "Surat", "Gujarat", "Ram Chowk, Ghod Dod Road", "Lightweight Everyday Diamond", "BIS / IGI", "https://www.miabytanishq.com", "https://www.miabytanishq.com", "Ghod Dod Road store", "1800-266-0123", "+91 81473 49478"),

    # --- DELHI / NCR (+3) ---
    ("Jewelbox (Gurugram)", "Retail Chain / LGD", "Delhi/NCR", "Haryana", "Ambience Mall, Gurugram", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "Ambience Mall store", "+91 62923 29443 / +91 91632 94444", "+91 91632 94444"),
    ("Mia by Tanishq (Delhi/NCR)", "Retail Chain", "Delhi/NCR", "Delhi / UP / Haryana", "Noida / Gurugram / South Delhi", "Lightweight Everyday Diamond", "BIS / IGI", "https://www.miabytanishq.com", "https://www.miabytanishq.com", "Multiple NCR outlets", "1800-266-0123", "+91 81473 49478"),
    ("Kushal's Fashion Jewellery (Noida/Gurugram)", "Retail Chain", "Delhi/NCR", "UP / Haryana", "Noida & Gurugram Malls", "Fashion & Zircon Jewellery", "Hallmarked Silver", "https://www.kushals.com", "https://www.kushals.com", "NCR mall stores", "+91 95913 21696", "+91 95913 21696"),

    # --- JAIPUR (+5) ---
    ("Kalyan Jewellers (Jaipur)", "Retail Chain", "Jaipur", "Rajasthan", "Tonk Road / Vaishali Nagar", "Certified Diamond Jewellery", "BIS / IGI", "https://www.kalyanjewellers.net", "https://www.kalyanjewellers.net", "Two Jaipur showrooms", "+91 92400 30950 / +91 92288 46977", ""),
    ("Joyalukkas (Jaipur)", "Retail Chain", "Jaipur", "Rajasthan", "Cosmo Colony, Jaipur", "Diamond & Gold Jewellery", "BIS / Certified", "https://www.joyalukkas.in", "https://www.joyalukkas.in", "Jaipur showroom", "+91 98184 44916", "+91 99954 15000"),
    ("Reliance Jewels (Jaipur)", "Retail Chain", "Jaipur", "Rajasthan", "Man Upasana, C-Scheme", "Certified Diamond & Gold", "BIS / IGI", "https://www.reliancejewels.com", "https://www.reliancejewels.com", "C-Scheme showroom", "1800-891-0001", ""),
    ("PC Jeweller (Jaipur)", "Retail Chain", "Jaipur", "Rajasthan", "Jaipur", "Certified Diamond & Gold", "BIS / IGI", "https://www.pcjeweller.com", "https://www.pcjeweller.com", "National retail chain", "1800-120-1434", "+91 76693 89128"),
    ("TBZ — The Original (Jaipur)", "Retail Chain / Legacy", "Jaipur", "Rajasthan", "Vaishali Nagar / Girnar Colony", "Bridal Gold & Lightweight Diamond", "BIS / GIA / IGI", "https://www.tbztheoriginal.com", "https://www.tbztheoriginal.com", "Jaipur showroom", "+91 22 4925 5000", "+91 91000 94099"),

    # --- HYDERABAD (+2) ---
    ("Aukera Jewellery (Hyderabad)", "Retail Chain / LGD", "Hyderabad", "Telangana", "Jubilee Hills / Banjara Hills / Inorbit", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "6+ Hyderabad showrooms", "+91 87220 22268", "+91 95136 25121"),
    ("Jewelbox (Hyderabad)", "Retail Chain / LGD", "Hyderabad", "Telangana", "Hyderabad (Online & Pan-India)", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "D2C LGD brand", "+91 91632 94444", "+91 91632 94444"),

    # --- CHENNAI (+2) ---
    ("Aukera Jewellery (Chennai)", "Retail Chain / LGD", "Chennai", "Tamil Nadu", "Anna Nagar, Chennai", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "Anna Nagar store", "+91 90354 54656 / +91 87220 22268", "+91 95136 25121"),
    ("Jewelbox (Chennai)", "Retail Chain / LGD", "Chennai", "Tamil Nadu", "VR Chennai Mall, Anna Nagar", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "VR Chennai showroom", "+91 91632 94444", "+91 91632 94444"),

    # --- KOLKATA (+3) ---
    ("Fiona Diamonds (Kolkata)", "Retail Chain / LGD", "Kolkata", "West Bengal", "Jodhpur Park, Kolkata", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://www.fionadiamonds.com", "https://www.fionadiamonds.com", "Jodhpur Park presence", "+91 89560 89560", "+91 89560 89560"),
    ("Aukera Jewellery (Kolkata)", "Retail Chain / LGD", "Kolkata", "West Bengal", "Kolkata (Online & Delivery)", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "LGD solitaire specialist", "+91 87220 22268", "+91 95136 25121"),
    ("True Diamond (Kolkata)", "Retail Chain / LGD", "Kolkata", "West Bengal", "Kolkata (Online & Delivery)", "Lab-Grown & Natural Diamond", "IGI / GIA", "https://truediamond.in", "https://truediamond.in", "Custom LGD rings & studio", "+91 90760 09085", "+91 90760 09085"),

    # --- AHMEDABAD (+1) ---
    ("Kushal's Fashion Jewellery (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "Nexus Ahmedabad One Mall", "Fashion & Zircon Jewellery", "Hallmarked Silver", "https://www.kushals.com", "https://www.kushals.com", "Alpha One Mall store", "+91 95913 21696", "+91 95913 21696"),

    # --- PUNE (+2) ---
    ("Kushal's Fashion Jewellery (Pune)", "Retail Chain", "Pune", "Maharashtra", "Westend Mall / Wakad", "Fashion & Zircon Jewellery", "Hallmarked Silver", "https://www.kushals.com", "https://www.kushals.com", "Pune mall outlets", "+91 95913 21696", "+91 95913 21696"),
    ("Senco Gold & Diamonds (Pune — Narayan Peth)", "Retail Chain", "Pune", "Maharashtra", "Narayan Peth, Pune", "Certified Diamond & Gold", "BIS / IGI", "https://sencogoldanddiamonds.com", "https://sencogoldanddiamonds.com", "Narayan Peth showroom", "1800-103-0017", "+91 76050 23222"),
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
