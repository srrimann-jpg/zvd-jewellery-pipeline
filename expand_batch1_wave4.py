import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 4 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+4) ---
    ("Gehna Jewellers", "Designer / Boutique", "Mumbai", "Maharashtra", "Turner Road, Bandra West", "Fine Gold & Diamond Jewellery", "Certified", "https://gehnajewellers.com", "https://gehnajewellers.com", "Bandra West fine diamond boutique", "+91 92728 37283", ""),
    ("Kashi Jewels (Mumbai Office)", "Wholesaler / Trade", "Mumbai", "Maharashtra", "Shaikh Memon St, Zaveri Bazaar", "Bullion & Diamond Jewellery", "Trade Certified", "http://www.kashijewels.in", "http://www.kashijewels.in", "Zaveri Bazaar corporate office", "+91 22 6268 1888 / +91 22 6183 2888", "+91 97946 69999"),
    ("Shri Chintamani Jewellers (Chintamanis)", "Retail Chain / Legacy", "Mumbai", "Maharashtra", "Zaveri Bazaar / Prabhadevi / Borivali", "Certified Diamond, Platinum & Polki", "BIS / Certified", "http://shrichintamanijewellers.com", "http://shrichintamanijewellers.com", "Established Mumbai chain", "+91 88988 85309 / +91 98207 25588", "+91 88988 85309"),
    ("Reliance Jewels (Mumbai)", "Retail Chain", "Mumbai", "Maharashtra", "Bandra West / Ghatkopar R City", "Certified Diamond & Gold", "BIS / IGI", "https://www.reliancejewels.com", "https://www.reliancejewels.com", "Reliance Retail jewellery chain", "1800-891-0001", ""),

    # --- SURAT (+3) ---
    ("Jewelex India Pvt. Ltd.", "Manufacturer / Exporter", "Surat", "Gujarat", "Surat / BKC Mumbai", "Natural Polished Diamonds & Jewellery", "De Beers Sightholder", "https://www.jewelexgroup.com", "https://www.debeersgroup.com/", "Global Sightholder diamond group", "+91 22 4351 1000", ""),
    ("M. Suresh Company Pvt. Ltd.", "Manufacturer / Exporter", "Surat", "Gujarat", "Gundi Sheri, Lal Darwaja", "Natural Polished Diamonds", "De Beers Sightholder", "https://msureshco.diamonds", "https://msureshco.diamonds", "Precision diamond manufacturer", "+91 97277 15979", ""),
    ("Arjav Diamonds", "Manufacturer / Exporter", "Surat", "Gujarat", "Surat / BDB Mumbai", "Rough & Polished Diamonds", "De Beers Sightholder", "https://www.arjavdiamonds.com", "https://www.arjavdiamonds.com", "Global rough & polished distributor", "+91 261 255 4567 / +91 261 254 5767", ""),

    # --- DELHI / NCR (+4) ---
    ("Reliance Jewels (Delhi/NCR)", "Retail Chain", "Delhi/NCR", "Delhi / UP", "Pitampura / Preet Vihar / Noida Sec 18", "Certified Diamond & Gold", "BIS / IGI", "https://stores.reliancejewels.com", "https://stores.reliancejewels.com", "Multiple NCR showrooms", "+91 96199 85928 / +91 82916 22412", ""),
    ("Senco Gold & Diamonds (Delhi/NCR)", "Retail Chain", "Delhi/NCR", "Delhi", "Lajpat Nagar / Rajouri Garden / Pitampura", "Certified Diamond & Gold", "BIS / IGI", "https://sencogoldanddiamonds.com", "https://sencogoldanddiamonds.com", "National retail chain", "1800-103-0017 / +91 11 4241 4500", "+91 76050 23222"),
    ("BlueStone (Delhi/NCR)", "Retail Chain", "Delhi/NCR", "Delhi / UP", "Tagore Garden / Vasant Kunj / South Ex / Noida", "Certified Diamond Jewellery", "IGI / BIS", "https://www.bluestone.com", "https://www.bluestone.com", "Omnichannel fine jewellery", "1800-419-0066 / +91 93541 64064", ""),
    ("Lalchnd Jewellers", "Retail Chain / Legacy", "Delhi/NCR", "Delhi", "Lajpat Nagar II / Vasant Kunj", "Gold & Diamond Jewellery", "BIS / Certified", "https://lalchnd.com", "https://lalchnd.com", "Established Delhi showroom", "+91 88004 88800", ""),

    # --- JAIPUR (+4) ---
    ("Kothari Jewels (Jaipur)", "Manufacturer / Retailer", "Jaipur", "Rajasthan", "Trimurti Circle, JLN Marg", "Diamond, Polki, Kundan & Jadau", "Certified", "https://kotharijewellers.com", "https://kotharijewellers.com", "Fine bridal & diamond maker", "+91 99286 02232", "+91 99286 02232"),
    ("K.S. Durlabhji (KSD)", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Subhash Marg, C-Scheme", "Colored Gemstones & Fine Jewellery", "Certified", "https://www.ksdurlabhji.com", "https://www.ksdurlabhji.com", "Historic Jaipur gemstone house", "", ""),
    ("R.Y. Durlabhji", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "139, Johari Bazaar", "Precious Gemstones & Fine Jewellery", "ICA Member", "https://gemstone.org", "https://gemstone.org", "Johari Bazaar legacy exporter", "", ""),
    ("Guman Jewellers", "Independent Retailer", "Jaipur", "Rajasthan", "Kalwar Road, Jhotwara", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Jaipur retail jeweller", "+91 141 234 0783", ""),

    # --- HYDERABAD (+3) ---
    ("Reliance Jewels (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Jubilee Hills / Punjagutta / Sarath City", "Certified Diamond & Gold", "BIS / IGI", "https://www.reliancejewels.com", "https://www.reliancejewels.com", "Multiple Hyderabad malls & stores", "+91 96198 85475 / +91 82916 31506", ""),
    ("Manepally Jewellers", "Retail Chain / Legacy", "Hyderabad", "Telangana", "Secunderabad / Punjagutta / Kukatpally", "Gold, Diamond & Bridal", "BIS / Certified", "https://www.manepally.com", "https://www.manepally.com", "Multi-branch Hyderabad chain", "+91 87126 90025", ""),
    ("Sri Krishna Pearls", "Retailer / Legacy", "Hyderabad", "Telangana", "Gulzar House, Charminar", "Pearls & Diamond Jewellery", "Certified", "http://srikrishnapearls.com", "http://srikrishnapearls.com", "Historic Charminar pearl house", "+91 90305 56822", "+91 90305 56822"),

    # --- BENGALURU (+4) ---
    ("Reliance Jewels (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar / Koramangala / Malleswaram", "Certified Diamond & Gold", "BIS / IGI", "https://www.reliancejewels.com", "https://www.reliancejewels.com", "Major retail chain", "1800-891-0001", ""),
    ("Mia by Tanishq (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Indiranagar / Jayanagar / Malls", "Lightweight Everyday Diamond", "BIS / IGI", "https://www.miabytanishq.com", "https://www.miabytanishq.com", "Tanishq modern diamond brand", "1800-266-0123", "+91 81473 49478"),
    ("Sri Ganesh Diamonds & Jewellery", "Independent Retailer / Legacy", "Bengaluru", "Karnataka", "Sadashivanagar / HSR Layout", "GIA/IGI Diamond, Temple & Polki", "GIA / IGI / BIS", "https://sriganeshsadashivnagar.com", "https://sriganeshsadashivnagar.com", "Est. 1965 Bengaluru landmark", "+91 96322 35007 / +91 97402 55109", "+91 96322 35007"),
    ("Sree Sai Jewellers", "Wholesaler / Retailer", "Bengaluru", "Karnataka", "Avenue Road / Raja Market", "Gold, Silver & Diamond/Temple", "BIS Hallmark", "https://www.sreesaijewellers.com", "https://www.sreesaijewellers.com", "Avenue Road wholesale & retail", "+91 98452 02680 / +91 80 4300 9823", "+91 98452 02680"),

    # --- CHENNAI (+2) ---
    ("Reliance Jewels (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "Chromepet / Adyar", "Certified Diamond & Gold", "BIS / IGI", "https://www.reliancejewels.com", "https://www.reliancejewels.com", "Reliance Retail jewellery chain", "1800-891-0001", ""),
    ("Challani Jewellery Mart", "Independent Retailer", "Chennai", "Tamil Nadu", "T Nagar, Chennai", "Gold & Diamond Jewellery", "BIS / Certified", "https://www.challanijewels.com", "https://www.challanijewels.com", "Established T Nagar jeweller", "+91 90949 49465", "+91 90949 49465"),

    # --- KOLKATA (+4) ---
    ("Reliance Jewels (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Axis Mall / VIP Road / Kankurgachi", "Certified Diamond & Gold", "BIS / IGI", "https://www.reliancejewels.com", "https://www.reliancejewels.com", "Multiple Kolkata showrooms", "1800-891-0001", ""),
    ("Malabar Gold & Diamonds (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Camac Street / VIP Road", "Mine Diamond Collection", "IGI / GIA / BIS", "https://www.malabargoldanddiamonds.com", "https://www.malabargoldanddiamonds.com", "Global retail chain", "1800-572-0916 / +91 95629 16916", "+91 91677 80916"),
    ("Mia by Tanishq (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Park Street / South City Mall / BT Rd", "Lightweight Everyday Diamond", "BIS / IGI", "https://www.miabytanishq.com", "https://www.miabytanishq.com", "Modern diamond retail", "+91 33 4507 7303 / +91 91473 59946", "+91 81473 49478"),
    ("Sen Jewellers & Co.", "Independent Retailer / Legacy", "Kolkata", "West Bengal", "Hatibagan / Arabinda Sarani", "Traditional Gold & Diamond", "BIS Hallmark", "https://www.senjewellers.com", "https://www.senjewellers.com", "North Kolkata legacy jeweller", "+91 91432 77593 / +91 33 2555 9538", ""),

    # --- AHMEDABAD (+2) ---
    ("Reliance Jewels (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "Alpha One Mall / Satellite / Shahibaug", "Certified Diamond & Gold", "BIS / IGI", "https://www.reliancejewels.com", "https://www.reliancejewels.com", "Multiple Ahmedabad stores", "1800-891-0001", ""),
    ("C.N. Jewellers", "Independent Retailer / Legacy", "Ahmedabad", "Gujarat", "Prahladnagar / Navrangpura", "Diamond & Antique Gold", "BIS / Certified", "https://cn-jewellers.com", "https://cn-jewellers.com", "Gujarat heritage jeweller", "", ""),

    # --- PUNE (+2) ---
    ("Reliance Jewels (Pune)", "Retail Chain", "Pune", "Maharashtra", "Viman Nagar / Aundh / Wakad / Hadapsar", "Certified Diamond & Gold", "BIS / IGI", "https://www.reliancejewels.com", "https://www.reliancejewels.com", "Multiple Pune stores", "1800-891-0001", ""),
    ("Waman Hari Pethe & Sons (Pune)", "Retail Chain / Legacy", "Pune", "Maharashtra", "Narayan Peth / Chinchwad / Aundh", "Maharashtrian Gold & Diamond", "BIS / Certified", "https://www.wamanharipethesons.com", "https://www.wamanharipethesons.com", "Heritage Maharashtra chain", "+91 75067 87071 / +91 93214 08989", ""),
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
