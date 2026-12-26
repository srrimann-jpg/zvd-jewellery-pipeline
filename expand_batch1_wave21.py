import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 21 verified Batch 1 records (pushing past 900!)
NEW_RECORDS = [
    # --- MUMBAI (+7) ---
    ("A' Star Jewellery", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "WICEL, MIDC Marol, Andheri East", "Diamond Jewellery", "GJC Member", "", "https://gjc.org.in/", "Opp. SEEPZ, Andheri East", "022-67020564", ""),
    ("Renaissance Global Limited", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "SEEPZ SEZ, Andheri East", "Branded Diamond Jewellery", "Export Certified", "", "https://seepz.gov.in/", "Major SEEPZ exporter", "", ""),
    ("H.K. Designs (India) LLP", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "SDF-IV, SEEPZ SEZ, Andheri East", "Diamond Jewellery", "Export Certified", "", "https://seepz.gov.in/", "SEEPZ manufacturing unit", "", ""),
    ("CI2 Jewellery Pvt. Ltd.", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "SEEPZ SEZ, Andheri East", "Studded Diamond Jewellery", "Export Certified", "", "https://seepz.gov.in/", "SEEPZ exporter", "022-49717252", ""),
    ("A. Himanshu & Company", "Wholesaler / Exporter", "Mumbai", "Maharashtra", "Unity House, Opera House", "Loose Diamonds", "Trade Listed", "", "https://www.scribd.com/", "Opera House diamond house", "022-23680358 / 022-23682923", ""),
    ("A.J. Mehta & Co. LLP", "Wholesaler / Exporter", "Mumbai", "Maharashtra", "Panchratna, Opera House", "Loose Diamonds", "Trade Listed", "", "https://www.scribd.com/", "Panchratna diamond office", "022-23633233", ""),
    ("Adamas Gem Industries Ltd.", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "Panchratna, Opera House", "Diamonds & Gems", "Trade Listed", "", "https://www.opendi.in/", "Panchratna Opera House", "022-23630513", ""),
    ("Amal Diamonds", "Wholesaler / Exporter", "Mumbai", "Maharashtra", "Prasad Chambers, Opera House", "Loose Diamonds", "Trade Listed", "", "https://www.opendi.in/", "Prasad Chambers diamond trader", "022-23682627", ""),

    # --- SURAT (+1) ---
    ("Kira Diam", "Manufacturer / LGD", "Surat", "Gujarat", "Surat / SDB", "Lab-Grown Diamonds", "IGI / Certified", "https://kiradiam.com", "https://kiradiam.com", "Major Surat LGD producer", "", ""),

    # --- DELHI / NCR (+6) ---
    ("NM Diamond", "Wholesaler / Manufacturer", "Delhi/NCR", "Delhi", "Bank Street, Karol Bagh", "Diamond Jewellery", "Trade Certified", "https://nmdiamond.in", "https://nmdiamond.in", "Karol Bagh B2B wholesaler", "+91 9205894678", ""),
    ("Mittal Diamonds", "Manufacturer / Wholesaler", "Delhi/NCR", "Delhi", "Sarafa Bazar, Bank Street, Karol Bagh", "Lab-Grown Diamonds & CVD Rough", "IGI / Certified", "https://mittaldiamonds.com", "https://mittaldiamonds.com", "Karol Bagh LGD wholesaler", "", ""),
    ("Prabhakar D-Jewels Pvt. Ltd.", "Wholesaler / Designer", "Delhi/NCR", "Delhi", "Janak Plaza, Bank Street, Karol Bagh", "Diamond Engagement Rings", "Trade Listed", "", "https://www.justdial.com/", "Bank Street diamond house", "", ""),
    ("Vachya Jewels", "Wholesaler / Retailer", "Delhi/NCR", "Delhi", "Reghar Pura, Karol Bagh", "Real Diamond & Bridal Jewellery", "Certified", "", "https://www.youtube.com/", "Karol Bagh wholesale house", "+91 8595273770 / +91 9650081688", ""),
    ("Paramount Jewels", "Wholesaler / Retailer", "Delhi/NCR", "Delhi", "Dariba Kalan, Chandni Chowk", "Gold, Diamond & Heritage Bridal", "Certified", "https://paramountjewels.com", "https://paramountjewels.com", "Dariba Kalan showroom", "+91 90008 20085", "+91 90008 20085"),
    ("Designer Cave Jewels", "Wholesaler / Trader", "Delhi/NCR", "Delhi", "Amar Market, Dariba Kalan", "Designer Wholesale Jewellery", "Trade Listed", "", "https://www.youtube.com/", "Dariba Kalan wholesaler", "+91 8285269021 / +91 7840069021", ""),

    # --- JAIPUR (+4) ---
    ("DBR Gems", "Wholesaler / Exporter", "Jaipur", "Rajasthan", "Gopal Ji Ka Rasta, Johari Bazar", "Precious Stones & Wholesale Lots", "Trade Certified", "", "https://www.justdial.com/", "Sonkhiya Chambers, Johari Bazar", "+91 76908 72691", "+91 76908 72691"),
    ("Shri Govind Dev Ji Gems", "Wholesaler / Exporter", "Jaipur", "Rajasthan", "Pitaliyon Ka Rasta, Johari Bazar", "Loose Certified Gemstones", "Certified", "", "https://www.justdial.com/", "Johari Bazar gem house", "+91 93144 34825", "+91 93144 34825"),
    ("Gemco International", "Exporter / Manufacturer", "Jaipur", "Rajasthan", "M.S.B. Ka Rasta, Johari Bazar", "Gemstone Jewellery & Stones", "Export Certified", "", "https://www.justdial.com/", "Lal Haveli, Johari Bazar", "+91 141 2561039 / +91 92140 54583", ""),
    ("Jaipur Gems Exports", "Exporter / Wholesaler", "Jaipur", "Rajasthan", "Gopal Ji Ka Rasta, Johri Bazar", "Wholesale Gemstones & Custom", "Export Certified", "", "https://www.justdial.com/", "Lalniyon Ka Chowk, Johri Bazar", "", ""),

    # --- HYDERABAD (+2) ---
    ("Wondr Diamonds (Punjagutta)", "Retailer / LGD", "Hyderabad", "Telangana", "AM Plaza, Punjagutta", "Lab-Grown Diamond Jewellery", "IGI Certified", "", "https://promanage.biz/", "Punjagutta LGD showroom", "+91 63747 14153", ""),
    ("Dreams Diamond Jewellery", "Retailer / Boutique", "Hyderabad", "Telangana", "Somajiguda, Punjagutta", "Certified Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Beside Topaz Building", "", ""),

    # --- BENGALURU (+4) ---
    ("Suleman Diamond", "Wholesaler / Retailer", "Bengaluru", "Karnataka", "Avenue Road Cross, Anchepet", "Diamonds & Jewellery", "Trade Listed", "", "https://yellowpagesonline.in/", "Avenue Road Cross", "+91 99004 37523 / +91 74117 87523", ""),
    ("HJR Jewels & Diamonds", "Wholesaler / Retailer", "Bengaluru", "Karnataka", "Avenue Road, Bengaluru", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Near Pagariya Towers", "", ""),
    ("Pravin J Mehta & Son", "Wholesaler / Trader", "Bengaluru", "Karnataka", "Avenue Road, Bengaluru", "Diamonds & Precious Stones", "Trade Listed", "", "https://www.justdial.com/", "Near Raja Market", "", ""),
    ("Kimberlite Facets Private Limited", "Wholesaler / Manufacturer", "Bengaluru", "Karnataka", "Tasker Town, Queens Road Cross", "Certified Diamonds", "Trade Listed", "", "https://www.justdial.com/", "Chick Bazaar Road", "", ""),

    # --- CHENNAI (+4) ---
    ("Chaandmulls", "Wholesaler / Dealer", "Chennai", "Tamil Nadu", "Mint Street, Sowcarpet", "Gold & Diamond Jewellery", "GJC Member", "", "https://gjc.org.in/", "Sowcarpet wholesale house", "044-42036000", ""),
    ("Dhanalaxmi Jewellers (India) Pvt. Ltd.", "Wholesaler / Bullion", "Chennai", "Tamil Nadu", "N.S.C. Bose Road, Sowcarpet", "Bullion & Diamond Jewellery", "GJC Member", "", "https://gjc.org.in/", "Sowcarpet wholesaler", "044-25381123", ""),
    ("Thakur Gems", "Manufacturer / Supplier", "Chennai", "Tamil Nadu", "Mint Street, Sowcarpet", "Loose Diamonds & Nose Pins", "Trade Listed", "", "https://www.tradeindia.com/", "Sowcarpet diamond supplier", "", ""),
    ("Arihant Jewellers Pvt. Ltd.", "Wholesaler / Manufacturer", "Chennai", "Tamil Nadu", "North Usman Road, T. Nagar", "Gold & Diamond Jewellery", "GJC Member", "", "https://gjc.org.in/", "Large T. Nagar wholesaler", "044-28142588", ""),

    # --- KOLKATA (+3) ---
    ("Zorba Diamond Pvt. Ltd.", "Manufacturer / Wholesaler", "Kolkata", "West Bengal", "Gold Plaza, Burrabazar", "Natural & LGD Fine Jewellery", "GIA / IGI", "https://zorbadiamond.com", "https://zorbadiamond.com", "Howrah Gems Park unit", "", ""),
    ("NDN Diamonds LLP", "Wholesaler / Supplier", "Kolkata", "West Bengal", "Sir Hariram Goenka St, Burrabazar", "Loose Diamonds & Jewellery", "Trade Listed", "https://ndndiamonds.com", "https://ndndiamonds.com", "Burrabazar diamond wholesaler", "+91 98748 88600 / +91 98744 48302", ""),
    ("Mann Gems LLP", "Wholesaler / Supplier", "Kolkata", "West Bengal", "Bowbazar / Burrabazar", "Certified Natural & LGD Diamonds", "GIA / IGI / HRD", "https://manngems.com", "https://manngems.com", "B2B loose diamond supplier", "", ""),

    # --- AHMEDABAD (+4) ---
    ("Suresh Jewellery Mart", "Wholesaler / Retailer", "Ahmedabad", "Gujarat", "Chanllaole, Manek Chowk", "Gold & Diamond Jewellery", "Trade Listed", "", "https://www.yellowpages.org.in/", "Manek Chowk jeweller", "+91-79-22145467 / +91-9898152343", ""),
    ("Samirbabu Diamond Setters And Art Jewellers", "Manufacturer / Wholesaler", "Ahmedabad", "Gujarat", "Manek Chowk, Ahmedabad", "Loose GIA/IGI Diamonds", "GIA / IGI", "", "https://www.indiamart.com/", "Manek Chowk setter & wholesaler", "", ""),
    ("Bhakti Lab Grown Diamond Pvt. Ltd. (Diamas Jewel)", "Manufacturer / LGD", "Ahmedabad", "Gujarat", "Swagat Cross Roads, C.G. Road", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://diamasjewel.com", "https://diamasjewel.com", "Off C.G. Road LGD house", "+91-9825796667 / +91-9310042326", ""),
    ("Pruthvi Diamond Creation Pvt. Ltd.", "Manufacturer / Wholesaler", "Ahmedabad", "Gujarat", "C.G. Road, Ahmedabad", "Diamond Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Near National Handloom", "", ""),

    # --- PUNE (+4) ---
    ("M/s. Rajmal Manikchand & Co.", "Wholesaler / Bullion", "Pune", "Maharashtra", "Govind Halwai Chowk, Raviwar Peth", "Bullion, Diamond & Gold", "Trade Listed", "", "https://www.yellowpages.org.in/", "Raviwar Peth wholesale house", "+91-020-24479707 / +91-020-24479202", ""),
    ("SK Diam", "Wholesaler / Supplier", "Pune", "Maharashtra", "Maharana Pratap Rd, Raviwar Peth", "Loose Diamonds & Jewellery", "Trade Listed", "", "https://www.justdial.com/", "Near Govind Halwai Chowk", "", ""),
    ("Choksi Jewellers (Chokshi Pukharaj & Sons)", "Wholesaler / Retailer", "Pune", "Maharashtra", "Sonya Maruti Chowk, Raviwar Peth", "Certified Diamond Jewellery", "Certified", "", "https://www.justdial.com/", "Raviwar Peth jeweller", "", ""),
    ("Laxmi Jewellers (Raviwar Peth)", "Independent Retailer", "Pune", "Maharashtra", "Raviwar Peth, Pune", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://grexa.site/", "Raviwar Peth showroom", "+91-9822088210", ""),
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
