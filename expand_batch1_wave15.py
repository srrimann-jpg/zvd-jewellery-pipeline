import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 15 verified Batch 1 records (pushing past 700!)
NEW_RECORDS = [
    # --- MUMBAI (+7) ---
    ("Maniratna The Jewel Paradise", "Independent Retailer", "Mumbai", "Maharashtra", "S.V. Road & Marve Road, Malad West", "Certified Diamond, Gold & Platinum", "BIS / Certified", "https://maniratnajewel.com", "https://maniratnajewel.com", "Malad West showroom", "+91 98200 22401", ""),
    ("Rising Diamonds", "Wholesaler / Manufacturer", "Mumbai", "Maharashtra", "M.G. Cross Road 4, Kandivali West", "Certified Diamond Jewellery", "Certified", "https://risingdiamonds.in", "https://risingdiamonds.in", "Wholesale diamond merchant", "+91-9892278897 / +91-8692012444", ""),
    ("Pritam Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "Maturadas Road, Kandivali West", "Gold, Diamond & Platinum", "BIS Hallmark", "", "https://www.justdial.com/", "Kandivali West showroom", "", ""),
    ("Narenkumar Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "Thakur Village, Kandivali East", "Certified Diamonds & Bridal", "Certified", "https://narenkumar.co.in", "https://narenkumar.co.in", "Thakur Village showroom", "+91 95949 86371", "+91 95949 86371"),
    ("Parekh Ornaments", "Independent Retailer", "Mumbai", "Maharashtra", "Nehru Road, Vile Parle East", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Vile Parle East showroom", "", ""),
    ("Shiv Kirti Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "Hanuman Road, Vile Parle East", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Vile Parle East showroom", "", ""),
    ("Vakadkar Jewellers", "Independent Retailer", "Mumbai", "Maharashtra", "M.G. Road, Vile Parle East", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://townparle.in/", "Vile Parle East showroom", "022-26144630", ""),

    # --- SURAT (+8) ---
    ("Kalamandir Jewellers Limited", "Retail Chain / Regional", "Surat", "Gujarat", "Ghod Dod Road, Surat", "Diamond, Gold & Bridal Jewellery", "BIS / Certified", "", "https://www.scribd.com/", "Kalamandir House, Ghod Dod Rd", "0261-2295000", ""),
    ("Indriya (Ghod Dod Road)", "Retail Chain / National", "Surat", "Gujarat", "Arihant Mall, Ghod Dod Road", "Diamond & Gold Jewellery", "BIS / Certified", "https://indriya.com", "https://indriya.com", "Aditya Birla Group jewellery brand", "08071498398", ""),
    ("Aagam Jewellers", "Independent Retailer", "Surat", "Gujarat", "Classic Complex, Ghod Dod Road", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "Near Parle Point, Ghod Dod Rd", "", ""),
    ("Amar Jewellers Limited", "Wholesaler / Manufacturer", "Surat", "Gujarat", "Mini Bazar, Varachha Road", "Diamonds & Jewellery", "Trade Listed", "", "https://idbf.in/", "Varachha Mini Bazar", "", ""),
    ("Anadi Jewellers", "Manufacturer / Retailer", "Surat", "Gujarat", "Hirabag, Varachha, Surat", "Diamond & Gold Jewellery", "Trade Listed", "", "https://idbf.in/", "Anadi House, Varachha", "+91 9925423182", ""),
    ("Rocks Diamond", "Wholesaler / Trader", "Surat", "Gujarat", "Varachha Mini Bazar, Surat", "Loose Diamonds", "Trade Listed", "", "https://www.justdial.com/", "Rajhans Height, Mini Bazar", "", ""),
    ("Jsquare Diamond", "Wholesaler / Trader", "Surat", "Gujarat", "Kodiyar Nagar, Mini Bazar, Surat", "Loose Diamonds", "Trade Listed", "", "https://www.justdial.com/", "Mini Bazar diamond trader", "", ""),
    ("Maa Diam", "Manufacturer / Supplier", "Surat", "Gujarat", "Chokshi Bazar, Varachha Road", "Loose Diamonds", "Trade Listed", "https://maadiam.co.in", "https://maadiam.co.in", "Panchratna Diamond Complex", "", ""),

    # --- DELHI / NCR (+7) ---
    ("Heart of Gold Jewels", "Retailer / Luxury", "Delhi/NCR", "Delhi", "M Block Market, Greater Kailash-1", "Natural Diamonds & Bridal", "Certified", "https://heartofgoldjewels.com", "https://heartofgoldjewels.com", "GK-1 bespoke diamond boutique", "+91 98111 12990", ""),
    ("Sparkles Lab Grown Diamonds", "Retailer / LGD", "Delhi/NCR", "Delhi", "M Block Market, Greater Kailash-1", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://thesparklesdiamonds.com", "https://thesparklesdiamonds.com", "GK-1 LGD showroom", "+91 81081 04390", ""),
    ("A.M. & Sons Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "Greater Kailash Part-1, New Delhi", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://delhijewellersassociation.org/", "DJA member showroom", "", ""),
    ("Better Diamonds", "Retailer / Luxury", "Delhi/NCR", "Delhi", "Defence Colony Flyover Market", "Engagement Rings & Solitaires", "GIA / IGI", "https://betterdiamonds.in", "https://betterdiamonds.in", "Private appointment studio", "+91 93558 88801", ""),
    ("Belgee Diamonds", "Retailer / Wholesaler", "Delhi/NCR", "Delhi", "Bhishm Pitamah Marg, Defence Colony", "Certified Diamond Jewellery", "Certified", "https://belgeediamonds.com", "https://belgeediamonds.com", "Defence Colony showroom", "011-46706591", ""),
    ("Atul Jewellers (Defence Colony)", "Independent Retailer", "Delhi/NCR", "Delhi", "Flyover Market, Defence Colony", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Defence Colony showroom", "", ""),
    ("Solitaire Kart", "Retailer / Wholesaler", "Delhi/NCR", "Delhi", "MGF Metropolitan Mall, Saket", "Loose Solitaires & Custom Jewellery", "GIA / IGI", "https://solitairekart.com", "https://solitairekart.com", "Saket solitaire specialist", "+91 87500 17007", ""),

    # --- JAIPUR (+4) ---
    ("Achal Jewels Pvt. Ltd.", "Manufacturer / Retailer", "Jaipur", "Rajasthan", "Savitri Path, Bapu Nagar", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Bapu Nagar jewellery house", "", ""),
    ("Shree Nath Jewels", "Independent Retailer", "Jaipur", "Rajasthan", "University Marg, Bapu Nagar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://magicpin.in/", "Opposite Janta Store, Bapu Nagar", "+91 7597092620", ""),
    ("PSJ Jewellers", "Independent Retailer", "Jaipur", "Rajasthan", "Janpath Road, Shyam Nagar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Shyam Nagar showroom", "", ""),
    ("Mehr Fine Jewellery", "Retailer / Designer", "Jaipur", "Rajasthan", "Civil Lines, Jaipur", "Designer Diamond & Jadau", "Certified", "", "https://newinjaipur.com/", "Civil Lines fine boutique", "", ""),

    # --- HYDERABAD (+3) ---
    ("Krishna Pearls & Jewellers (Kondapur)", "Retailer / Brand", "Hyderabad", "Telangana", "White Fields, Kondapur", "Pearls, Gold & Diamond Jewellery", "Certified", "https://krishnapearlsandjewellers.com", "https://krishnapearlsandjewellers.com", "Kondapur showroom", "+91 9133314602", ""),
    ("Starla Jewels", "Retailer / LGD", "Hyderabad", "Telangana", "Le Meridien, Gachibowli", "Lab-Grown & Fine Diamonds", "IGI Certified", "https://starlajewels.com", "https://starlajewels.com", "Gachibowli boutique", "+91 9154963103", ""),
    ("Sri Bhavani Jewels", "Independent Retailer", "Hyderabad", "Telangana", "Pavani Estates, Himayat Nagar", "Gold & Diamond Jewellery", "BIS / Certified", "https://sribhavanijewels.com", "https://sribhavanijewels.com", "Himayat Nagar showroom", "+91 8801044413", ""),

    # --- BENGALURU (+4) ---
    ("Aura Jewels (Rajajinagar)", "Independent Retailer", "Bengaluru", "Karnataka", "1st N Block, Rajajinagar", "Gold & Diamond Jewellery", "BIS / Certified", "https://aurajewels.in", "https://aurajewels.in", "Rajajinagar showroom", "+91 80-23321188 / +91 9844118682", ""),
    ("Vignesh Jewel Empire", "Independent Retailer", "Bengaluru", "Karnataka", "18th Main Rd, JP Nagar 2nd Phase", "Gold & Diamond Jewellery", "BIS Hallmark", "https://vigneshjewelempire.com", "https://vigneshjewelempire.com", "JP Nagar showroom", "+91 77952 00250", "+91 77952 00250"),
    ("Mangalore Jewels", "Independent Retailer", "Bengaluru", "Karnataka", "8th Main, JP Nagar 3rd Phase", "Gold & Diamond Jewellery", "BIS Hallmark", "https://mangalorejewels.in", "https://mangalorejewels.in", "JP Nagar showroom", "", ""),
    ("SWA Diamonds (Mall of Asia)", "Retailer / Brand", "Bengaluru", "Karnataka", "Phoenix Mall of Asia, Hebbal", "Certified Diamond Jewellery", "Certified", "", "https://district.in/", "Hebbal Mall of Asia store", "", ""),

    # --- CHENNAI (+2) ---
    ("Khwaahish Diamond Jewellery", "Retailer / Designer", "Chennai", "Tamil Nadu", "C.P. Ramaswamy Road, Alwarpet", "Designer Diamond Jewellery", "Certified", "", "https://whereitz.com/", "Alwarpet diamond boutique", "", ""),
    ("Rasvihar", "Retailer / Designer", "Chennai", "Tamil Nadu", "Luz Church Road, Alwarpet", "Designer Fine Jewellery", "Certified", "", "https://www.grotal.com/", "Alwarpet boutique", "", ""),

    # --- KOLKATA (+2) ---
    ("Graharatna Gems", "Retailer / Wholesaler", "Kolkata", "West Bengal", "R N Guha Road, Nagerbazar, Dum Dum", "Gemstones & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Dum Dum gem house", "", ""),
    ("Sonalia Jewellers", "Independent Retailer", "Kolkata", "West Bengal", "CIT Road, Kankurgachi", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Kankurgachi showroom", "", ""),

    # --- AHMEDABAD (+4) ---
    ("Incepta Jewels", "Retailer / LGD", "Ahmedabad", "Gujarat", "Rajpath Rangoli Road, Bodakdev", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://inceptajewels.com", "https://inceptajewels.com", "Bodakdev LGD showroom", "+91 87188 71800", "+91 87188 71800"),
    ("Abni Diamond Kasper", "Retailer / Designer", "Ahmedabad", "Gujarat", "Sindhubhavan Road, Bodakdev", "Certified Diamond Jewellery", "Certified", "https://abnikasper.com", "https://abnikasper.com", "SBR Bodakdev showroom", "+91 79 48480072", ""),
    ("Praadis Jewellers", "Retailer / Luxury", "Ahmedabad", "Gujarat", "Sindhu Bhavan Marg, Thaltej", "Certified Diamond Jewellery", "Certified", "https://praadis.in", "https://praadis.in", "Thaltej SBR showroom", "+91 88190 33000", ""),
    ("Anguthi Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Sardar Patel Colony, Naranpura", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.webindia123.com/", "Naranpura showroom", "", ""),

    # --- PUNE (+3) ---
    ("True Diamond (Viman Nagar)", "Retailer / LGD", "Pune", "Maharashtra", "Phoenix Marketcity, Viman Nagar", "Natural & Lab-Grown Diamonds", "IGI / Certified", "https://truediamond.in", "https://truediamond.in", "Phoenix Marketcity showroom", "+91 70399 84361", "+91 90760 09085"),
    ("Keemti Jewels (Kharadi)", "Retailer / LGD", "Pune", "Maharashtra", "Thite Nagar, Kharadi", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://keemtijewels.com", "https://keemtijewels.com", "Kharadi LGD showroom", "+91 86526 35936", ""),
    ("Prabhune Diamonds & Stones", "Independent Retailer", "Pune", "Maharashtra", "Gandhi Peth, Chinchwad", "Natural Diamonds & Gemstones", "Certified", "", "https://www.sulekha.com/", "Chinchwad diamond specialist", "", ""),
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
