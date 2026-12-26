import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 18 verified Batch 1 records (pushing past 800!)
NEW_RECORDS = [
    # --- MUMBAI (+6) ---
    ("Jaipur Gems (Hughes Road)", "Retailer / Luxury", "Mumbai", "Maharashtra", "Dharam Palace, Hughes Road", "Diamond, Jadau & Polki", "Certified", "https://jaipurgems.com", "https://jaipurgems.com", "Hughes Road luxury boutique", "+91 81088 41000", ""),
    ("Ghanasingh Fine Jewels", "Retailer / Luxury", "Mumbai", "Maharashtra", "Hemdev House, Hughes Road", "Bridal Diamond Jewellery", "Certified", "https://ghanasinghfinejewels.com", "https://ghanasinghfinejewels.com", "Hughes Road bridal house", "+91 22 2363 2223", ""),
    ("Yoube Jewellery", "Retailer / Boutique", "Mumbai", "Maharashtra", "Dharam Palace, Hughes Road", "Diamond & Gold Jewellery", "Certified", "", "https://www.grotal.com/", "Dharam Palace boutique", "", ""),
    ("Ratan Jewellers (Colaba)", "Independent Retailer / Legacy", "Mumbai", "Maharashtra", "1st Pasta Lane, Colaba", "Diamonds & Loose Solitaires", "Certified", "https://ratanjewellers.com", "https://ratanjewellers.com", "40+ yrs Colaba legacy", "+91 98207 41914", ""),
    ("Carat Crush", "Retailer / Boutique", "Mumbai", "Maharashtra", "Mandlik Road, Colaba", "Certified Diamond Jewellery", "Certified", "https://caratcrush.in", "https://caratcrush.in", "Colaba diamond boutique", "+91 90226 05040", ""),
    ("Diamars Private Limited", "Wholesaler / Retailer", "Mumbai", "Maharashtra", "Pedder Road, Mumbai", "Diamonds & Gemstone Jewellery", "Trade Listed", "", "https://www.ibphub.com/", "Pedder Road diamond office", "", ""),

    # --- SURAT (+6) ---
    ("Navinchandra Hirachand Malji Jewellers", "Independent Retailer", "Surat", "Gujarat", "Gopipura / Nanpura, Surat", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Nanpura legacy jeweller", "", ""),
    ("Swarna Kalash Jewellers", "Independent Retailer", "Surat", "Gujarat", "Timaliyawad Road, Nanpura", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Nanpura showroom", "", ""),
    ("Kantilal Maganlal Jewellers", "Independent Retailer", "Surat", "Gujarat", "Nanpura Main Road, Surat", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "Near Library, Nanpura", "", ""),
    ("Goldsmith Jewels", "Independent Retailer", "Surat", "Gujarat", "Nanpura New Road, Surat", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "Nanpura showroom", "", ""),
    ("Diamosjewels", "Manufacturer / Retailer", "Surat", "Gujarat", "Kaji Ka Maidan, Gopipura", "Gold & Diamond Rings/Necklaces", "Trade Listed", "", "https://www.justdial.com/", "Gopipura diamond maker", "", ""),
    ("Golden Bird Jewels", "Manufacturer / LGD", "Surat", "Gujarat", "Rughnathpura Road, Lal Darwaja", "Lab-Grown Diamond Jewellery", "IGI / Certified", "", "https://idbf.in/", "Prachha House, Lal Darwaja", "", ""),

    # --- DELHI / NCR (+4) ---
    ("Sam Jewellers (CP)", "Independent Retailer", "Delhi/NCR", "Delhi", "Janpath, Connaught Place", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://district.in/", "Connaught Place showroom", "", ""),
    ("Shri Paramani Jewels", "Retailer / Luxury", "Delhi/NCR", "Delhi", "Khan Market, New Delhi", "Fine Diamond & Heritage Jewellery", "Certified", "https://shriparamanijewels.com", "https://shriparamanijewels.com", "Khan Market luxury boutique", "+91 92207 66623 / +91 98182 49246", ""),
    ("Bhajan Lal Krishan Bhagwan Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "Doodh Wali Gali, Mehrauli", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Mehrauli jeweller", "", ""),
    ("Amaris Jewel", "Retailer / Designer", "Delhi/NCR", "Delhi", "Seth Sarai, MG Road, Mehrauli", "Designer Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Opp. Metro Pillar No. 54", "", ""),

    # --- JAIPUR (+6) ---
    ("Sirius Jewels (MI Road)", "Retailer / Brand", "Jaipur", "Rajasthan", "MI Road, Jaipur", "Certified Diamond Jewellery", "Certified", "https://siriusjewels.com", "https://siriusjewels.com", "MI Road showroom", "+91 75671 99499", ""),
    ("Gem Plaza", "Retailer / Exporter", "Jaipur", "Rajasthan", "Khetan Bhawan, M.I. Road", "Gemstones & Diamond Jewellery", "Certified", "https://gemplaza.net", "https://gemplaza.net", "MI Road gemstone house", "+91 72300 53644", ""),
    ("J.K. Mosun & Sons Jewellers Pvt. Ltd.", "Independent Retailer / Legacy", "Jaipur", "Rajasthan", "Ganpati Plaza, M.I. Road", "Gold & Diamond Jewellery", "BIS / Certified", "", "https://www.yellowpages.org.in/", "MI Road legacy jeweller", "+91 141-2360465 / +91 98290 68189", ""),
    ("Rajasthan Gems", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Shahpura Bagh, Amer Road", "Gemstones & Diamond Jewellery", "Certified", "https://rajasthangemsjaipur.com", "https://rajasthangemsjaipur.com", "Near Hotel Trident, Amer Rd", "+91 141-2671511 / +91 98285 09911", ""),
    ("The White Stone", "Wholesaler / Retailer", "Jaipur", "Rajasthan", "Gopal Ji Ka Rasta, Johari Bazar", "Diamonds & Gemstones", "Trade Listed", "", "https://www.yellowpages.org.in/", "Johari Bazar gem house", "+91 89493 39294", ""),
    ("PGJ Jewellers (Prabhu Gems & Jewels)", "Wholesaler / Retailer", "Jaipur", "Rajasthan", "Gopal Ji Ka Rasta, Johri Bazar", "Gemstones & Diamond Jewellery", "Trade Listed", "https://pgjjewellers.com", "https://pgjjewellers.com", "Johri Bazar showroom", "+91 78777 61289", ""),

    # --- HYDERABAD (+4) ---
    ("Lucira Jewelry (Somajiguda)", "Retailer / LGD", "Hyderabad", "Telangana", "Amrutha Mall, Somajiguda", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://lucirajewelry.com", "https://lucirajewelry.com", "Amrutha Mall LGD showroom", "", ""),
    ("CBJ Gold and Diamonds", "Retail Chain / Regional", "Hyderabad", "Telangana", "Ameerpet, Hyderabad", "Gold & Diamond Jewellery", "BIS / Certified", "https://cbjgold.com", "https://cbjgold.com", "Chandana Brothers Jewellers", "040-23756627 / +91 8885568632", ""),
    ("Shree Ashoka Jewellers", "Independent Retailer", "Hyderabad", "Telangana", "Ameerpet, Hyderabad", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Opp. Vijaya Diagnostic, Ameerpet", "", ""),
    ("Shubham Jewellers & Pearls (Tarnaka)", "Independent Retailer", "Hyderabad", "Telangana", "Lalapet Main Road, Tarnaka", "Gold, Pearls & Diamond", "BIS Hallmark", "https://shubhamjewellershyd.com", "https://shubhamjewellershyd.com", "Tarnaka showroom", "040-27019072", ""),

    # --- BENGALURU (+4) ---
    ("Balaji Gems and Diamonds", "Retailer / Wholesaler", "Bengaluru", "Karnataka", "DVG Road, Basavanagudi", "Natural Diamonds & Gemstones", "Certified", "https://balajigemsanddiamonds.com", "https://balajigemsanddiamonds.com", "Basavanagudi gem specialist", "", ""),
    ("Venkatadri Jewel Paradise", "Independent Retailer", "Bengaluru", "Karnataka", "DVG Road, Basavanagudi", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Basavanagudi showroom", "", ""),
    ("Mohammed Khan & Sons Jewellers", "Independent Retailer", "Bengaluru", "Karnataka", "Mosque Road, Frazer Town", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Frazer Town showroom", "", ""),
    ("Aasthaa Diamond", "Retailer / Wholesaler", "Bengaluru", "Karnataka", "Frazer Town, Bengaluru", "Certified Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Frazer Town diamond house", "", ""),

    # --- CHENNAI (+4) ---
    ("Ambica Pearls & Jewellers", "Retailer / Boutique", "Chennai", "Tamil Nadu", "Alsa Mall, Montieth Road, Egmore", "Pearls & Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Alsa Mall, Egmore", "", ""),
    ("Jugal Kishore Traditional Jewellers", "Independent Retailer", "Chennai", "Tamil Nadu", "Alsa Mall, Montieth Road, Egmore", "Traditional & Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Alsa Mall, Egmore", "", ""),
    ("JK Diamonds", "Wholesaler / Retailer", "Chennai", "Tamil Nadu", "Montieth Road, Egmore", "Certified Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Egmore diamond store", "", ""),
    ("Mahaveer Jewellers (Vadapalani)", "Independent Retailer", "Chennai", "Tamil Nadu", "Vadapalani, Chennai", "916 Gold, Silver & Diamond", "BIS Hallmark", "https://mahaveerjewellersvp.com", "https://mahaveerjewellersvp.com", "Vadapalani showroom", "", ""),

    # --- KOLKATA (+3) ---
    ("M. Bamalwa & Sons Jewellers", "Wholesaler / Retailer", "Kolkata", "West Bengal", "Shakespeare Sarani, Kolkata", "Certified Diamond Jewellery", "Certified", "", "https://www.scribd.com/", "New B.K. Market", "+91-9152629548", ""),
    ("ShyamBhajo Jewellers", "Retailer / Boutique", "Kolkata", "West Bengal", "Shakespeare Sarani, Park Street", "Diamond & Gold Jewellery", "Certified", "", "https://magicpin.in/", "Jasmine Towers, Theatre Rd", "", ""),
    ("Dutta Jeweller's And Sons", "Independent Retailer", "Kolkata", "West Bengal", "Ultadanga, Kolkata", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://magicpin.in/", "Ultadanga showroom", "+91-33-23562755", ""),

    # --- AHMEDABAD (+2) ---
    ("24 Karatt Legacy Jewellers", "Independent Retailer", "Ahmedabad", "Gujarat", "Nehru Bridge Circle, Ashram Road", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://idbf.in/", "Sakar 7, Ashram Road", "", ""),
    ("Parasmani Gems Pvt. Ltd. (Parasmani Jewellers)", "Independent Retailer / Legacy", "Ahmedabad", "Gujarat", "Dharnidhar, Paldi", "Diamond, Antique Jadtar & Platinum", "Certified", "https://parasmanijewellers.com", "https://parasmanijewellers.com", "Opp. Dharnidhar BRTS", "+91-79-26607276 / +91-79-26612274", ""),

    # --- PUNE (+1) ---
    ("Lucira Experience Centre (JM Road)", "Retailer / LGD", "Pune", "Maharashtra", "JM Road, Pune", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://lucirajewelry.com", "https://lucirajewelry.com", "JM Road LGD experience centre", "", ""),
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
