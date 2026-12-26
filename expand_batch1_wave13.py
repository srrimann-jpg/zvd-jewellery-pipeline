import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 13 verified Batch 1 records (pushing past 600!)
NEW_RECORDS = [
    # --- MUMBAI (+5) ---
    ("Jet Gems Fine Jewellery", "Retailer / Luxury", "Mumbai", "Maharashtra", "Turner Road, Bandra West", "Certified Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Bandra West fine diamond boutique", "", ""),
    ("Fiona Solitaires Pvt Ltd", "Retailer / LGD", "Mumbai", "Maharashtra", "Waterfield Road, Bandra West", "Solitaire & Lab-Grown Diamonds", "IGI / GIA", "", "https://www.justdial.com/", "Bandra West solitaire showroom", "", ""),
    ("Manubhai Jewellers (Borivali)", "Independent Retailer / Legacy", "Mumbai", "Maharashtra", "L.T. Road, Borivali West", "Diamond & Gold Bridal Jewellery", "BIS / Certified", "https://manubhai.in", "https://manubhai.in", "Flagship Borivali West showroom", "+91 92402 33333", ""),
    ("Indriya (Borivali East)", "Retail Chain / National", "Mumbai", "Maharashtra", "Sky City Mall, Borivali East", "Diamond & Gold Jewellery", "BIS / Certified", "https://indriya.com", "https://indriya.com", "Aditya Birla Group jewellery brand", "080-71500068", ""),
    ("Sheth Jagjivandas Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "Factory Lane, Borivali West", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://mazhimumbai.com/", "Mini Zaveri Bazaar, Borivali West", "+91 97695 05111", ""),

    # --- SURAT (+2) ---
    ("Diamond Elements Pvt. Ltd.", "Manufacturer / Retailer", "Surat", "Gujarat", "City Light, Surat", "Certified Diamond Jewellery", "Certified", "https://diamondelements.com", "https://diamondelements.com", "Opp. Science Center, City Light", "+91 9909003806 / +91 9727777616", ""),
    ("Divera Diamond Jewellery", "Retailer / Designer", "Surat", "Gujarat", "Athwalines-Ghod Dod Road, Surat", "Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Athwalines-Ghod Dod corridor", "", ""),

    # --- DELHI / NCR (+6) ---
    ("Emori Jewellery (Gurugram)", "Retailer / LGD", "Delhi/NCR", "Haryana", "AIPL Joy Street, Sector 66, Gurugram", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://emori.in", "https://emori.in", "Modern LGD jewellery brand", "+91-9667217998", ""),
    ("True Diamond (Noida Sector 18)", "Retailer / LGD", "Delhi/NCR", "Uttar Pradesh", "Wave One Mall, Sector 18, Noida", "Natural & Lab-Grown Diamonds", "IGI / Certified", "https://truediamond.in", "https://truediamond.in", "Noida Wave One Mall showroom", "+91-90760 46985", "+91-90760 09085"),
    ("Emori Jewellery (Noida Sector 18)", "Retailer / LGD", "Delhi/NCR", "Uttar Pradesh", "Wave One, Sector 18, Noida", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://emori.in", "https://emori.in", "Noida Sector 18 showroom", "+91-9311920194", ""),
    ("Indriya (Noida Sector 18)", "Retail Chain / National", "Delhi/NCR", "Uttar Pradesh", "Wave One Mall, Sector 18, Noida", "Diamond & Gold Jewellery", "BIS / Certified", "https://indriya.com", "https://indriya.com", "Aditya Birla Group jewellery brand", "08071 500073", ""),
    ("Prem Ji Jewellers", "Independent Retailer", "Delhi/NCR", "Uttar Pradesh", "Jagat Farm, Greater Noida", "Certified Diamond & Gold", "BIS / Certified", "https://premjijewellers.com", "https://premjijewellers.com", "Greater Noida bridal showroom", "", ""),
    ("RJ Jewellers (Greater Noida)", "Independent Retailer", "Delhi/NCR", "Uttar Pradesh", "Jagat Farm, Gamma I, Greater Noida", "Diamond & Gold Jewellery", "BIS Hallmark", "https://rjjewellers.in", "https://rjjewellers.in", "Local Greater Noida jeweller", "", ""),

    # --- JAIPUR (+4) ---
    ("Sirius Jewels (Vaishali Nagar)", "Retailer / Brand", "Jaipur", "Rajasthan", "Vaishali Marg, Vaishali Nagar", "Certified Diamond Jewellery", "Certified", "https://siriusjewels.com", "https://siriusjewels.com", "Vaishali Nagar showroom", "+91 87589 99399", ""),
    ("Kala Johare", "Retailer / Designer", "Jaipur", "Rajasthan", "Pradhan Marg, Malviya Nagar", "Polki & Diamond Jewellery", "Certified", "https://kalajohare.com", "https://kalajohare.com", "Malviya Nagar fine jeweller", "", ""),
    ("Jagdamba Jewellers (Malviya Nagar)", "Independent Retailer", "Jaipur", "Rajasthan", "Main Market, Malviya Nagar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Malviya Nagar showroom", "", ""),
    ("Ganpati Jewels & Art", "Retailer / Exporter", "Jaipur", "Rajasthan", "Apex Mall, Tonk Road", "Gemstones & Diamond Jewellery", "Trade Listed", "", "https://www.scribd.com/", "Apex Mall Tonk Road showroom", "+91 141 2388675", ""),

    # --- HYDERABAD (+3) ---
    ("True Diamond (Kukatpally)", "Retailer / LGD", "Hyderabad", "Telangana", "Lakeshore Mall, Kukatpally", "Natural & Lab-Grown Diamonds", "IGI / Certified", "https://truediamond.in", "https://truediamond.in", "Lakeshore Mall showroom", "+91 9820030838", "+91 9076009085"),
    ("Sri Mahalaxmi Gold & Diamond Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "Mahankali Street, Secunderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "https://srimahalaxmijewellers.in", "https://srimahalaxmijewellers.in", "Secunderabad showroom", "", ""),
    ("Chanda Brothers Jewellers", "Independent Retailer / Legacy", "Hyderabad", "Telangana", "General Bazaar, Secunderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "Legacy Secunderabad jeweller", "", ""),

    # --- BENGALURU (+2) ---
    ("Aukera Lab Grown Diamond Jewellery (Whitefield)", "Retailer / LGD", "Bengaluru", "Karnataka", "Whitefield Main Road, Bengaluru", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "Whitefield LGD showroom", "+91 87220 22268", ""),
    ("Aurya Diamonds", "Retailer / LGD", "Bengaluru", "Karnataka", "100 Feet Road, Koramangala", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://auryadiamonds.com", "https://auryadiamonds.com", "Koramangala LGD boutique", "+91 91872 34784", ""),

    # --- CHENNAI (+2) ---
    ("Sitaram Jewels", "Independent Retailer", "Chennai", "Tamil Nadu", "Karpagam Gardens, Adyar", "Diamond & Gold Jewellery", "Certified", "https://sitaramjewelsindia.com", "https://sitaramjewelsindia.com", "Adyar fine jeweller", "", ""),
    ("Orange Smith (Diamond Showroom)", "Retailer / Designer", "Chennai", "Tamil Nadu", "Velachery Main Road, Chennai", "Certified Diamond Jewellery", "Certified", "https://orangesmith.in", "https://orangesmith.in", "Velachery diamond showroom", "", ""),

    # --- KOLKATA (+2) ---
    ("Jewelbox (Salt Lake)", "Retailer / LGD", "Kolkata", "West Bengal", "City Centre 1, Salt Lake", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "City Centre 1 LGD store", "", ""),
    ("MPJ Jewellers (GB) Pvt. Ltd.", "Independent Retailer", "Kolkata", "West Bengal", "Leela Roy Sarani, Gariahat", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.webindia123.com/", "Gariahat jewellery house", "", ""),

    # --- AHMEDABAD (+3) ---
    ("Rashmi's Diamond Jewellery", "Retailer / Boutique", "Ahmedabad", "Gujarat", "Jodhpur Char Rasta, Satellite", "Diamond Jewellery", "Certified", "", "https://magicpin.in/", "Satellite/Prahlad Nagar boutique", "+91 92650 81981", ""),
    ("Diamond Jewels (Super Mall)", "Retailer / Wholesaler", "Ahmedabad", "Gujarat", "Super Mall, C.G. Road, Navrangpura", "Certified Diamond Jewellery", "Certified", "", "https://magicpin.in/", "Super Mall CG Road", "+91 79 2642 4653", ""),
    ("Vajra Jewels", "Wholesaler / Custom", "Ahmedabad", "Gujarat", "GCP Business Centre, Navrangpura", "Custom Diamond Jewellery", "Certified", "https://vajrajewels.in", "https://vajrajewels.in", "Wholesale & retail custom studio", "+91 98799 55110", ""),

    # --- PUNE (+3) ---
    ("Fiona Diamonds (Koregaon Park)", "Retailer / LGD", "Pune", "Maharashtra", "Jewel Square Mall, Koregaon Park", "Lab-Grown & Natural Diamonds", "IGI / GIA", "https://fionadiamonds.com", "https://fionadiamonds.com", "Koregaon Park showroom", "+91 98929 56723", ""),
    ("Origem (Koregaon Park)", "Retailer / LGD", "Pune", "Maharashtra", "Lane No. 6, Koregaon Park", "Lab-Grown Diamond Jewellery", "IGI Certified", "", "https://district.in/", "Koregaon Park LGD boutique", "", ""),
    ("Ivana Jewels (Kopa Mall)", "Retailer / LGD", "Pune", "Maharashtra", "Kopa Mall, Koregaon Park", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://ivanajewels.com", "https://ivanajewels.com", "Kopa Mall showroom", "+91 63582 35467", ""),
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
