import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Wave 2 verified Batch 1 records
NEW_RECORDS = [
    # --- MUMBAI (+5) ---
    ("Popley & Sons (Popley Eternal)", "Retail Chain / Legacy", "Mumbai", "Maharashtra", "Bandra / South Mumbai", "Natural Diamond & Bridal", "GIA / IGI / BIS", "https://www.popleys.com", "https://www.popleys.com", "Heritage Mumbai diamond house", "+91 22 6671 0000 / +91 70459 21715", ""),
    ("Notandas Jewellers", "Independent Retailer / Luxury", "Mumbai", "Maharashtra", "Bandra West", "Diamond, Polki & Bridal", "Certified", "https://www.notandas.com", "https://www.notandas.com", "Bandra flagship luxury jeweller", "+91 22 2642 8616", ""),
    ("Minawala Jewellers", "Retail Chain / Luxury", "Mumbai", "Maharashtra", "Bandra / Santacruz", "Fine Diamond & Gold Jewellery", "Certified", "https://www.minawala.com", "https://www.minawala.com", "Mumbai luxury diamond house", "+91 22 6610 6610", ""),
    ("Ranka Jewellers (Mumbai)", "Retail Chain / Legacy", "Mumbai", "Maharashtra", "Mumbai / MMR", "BIS Gold & Certified Diamond", "BIS / Certified", "https://rankajewellers.com", "https://rankajewellers.com", "Maharashtra heritage chain", "+91 95618 99925", "+91 95618 99925"),
    ("PNG Jewellers (Mumbai)", "Retail Chain / Legacy", "Mumbai", "Maharashtra", "Dadar / Borivali / Thane", "Certified Diamond & Bridal", "BIS / IGI", "https://www.pngjewellers.com", "https://www.pngjewellers.com", "Major Maharashtra chain", "1800-233-5005", "+91 92265 32904"),

    # --- SURAT (+4) ---
    ("Blue Star Diamonds Pvt. Ltd.", "Manufacturer / Exporter", "Surat", "Gujarat", "A.K. Road, Surat", "Natural Polished Diamonds", "De Beers Sightholder / GIA", "https://www.bluestardiamonds.com", "https://www.bluestardiamonds.com", "Major Sightholder manufacturer", "+91 22 4040 4444", ""),
    ("D. Navinchandra (Exports / Jewels)", "Manufacturer / Exporter", "Surat", "Gujarat", "Varachha Road, Surat", "Wholesale Diamonds & Jewellery", "Trade Certified", "https://www.dnavin.com", "https://bdbindia.org/", "Global diamond & jewellery exporter", "+91 22 4156 9999", ""),
    ("J.B. And Brothers Pvt. Ltd.", "Manufacturer / Exporter", "Surat", "Gujarat", "Lal Darwaja, Surat", "Natural Polished Diamonds", "De Beers Sightholder", "https://jbbrothers.com", "https://jbbrothers.com", "Leading Surat crafting house", "", ""),
    ("Mahendra Brothers", "Manufacturer / Exporter", "Surat", "Gujarat", "Surat / BDB Mumbai", "Natural Polished Diamonds", "De Beers Sightholder", "https://mahendrabrothers.com", "https://mahendrabrothers.com", "Major diamond manufacturer", "+91 22 6661 5600", ""),

    # --- DELHI / NCR (+4) ---
    ("Kalyan Jewellers (Delhi NCR)", "Retail Chain", "Delhi/NCR", "Delhi", "South Ex / Karol Bagh / Janakpuri", "Certified Diamond Jewellery", "BIS / IGI", "https://www.kalyanjewellers.net", "https://www.kalyanjewellers.net", "National retail chain", "+91 92400 30857 / 1800-425-7333", ""),
    ("Malabar Gold & Diamonds (Delhi NCR)", "Retail Chain", "Delhi/NCR", "Delhi", "Karol Bagh / Chandni Chowk / South Ex", "Mine Diamond Collection", "IGI / GIA / BIS", "https://www.malabargoldanddiamonds.com", "https://www.malabargoldanddiamonds.com", "Global retail chain", "+91 95629 16916 / 1800-572-0916", ""),
    ("Girdhari Lal Saraf Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "Ajmal Khan Road, Karol Bagh", "Gold, Polki & Diamond Jewellery", "BIS / Certified", "https://www.girdharilalsarafjewellers.com", "https://www.girdharilalsarafjewellers.com", "Karol Bagh legacy jeweller", "+91 98110 06298 / +91 99119 01177", ""),
    ("Lala Jugal Kishore Jewellers", "Retail Chain / Legacy", "Delhi/NCR", "Delhi / North India", "North India", "Diamond, Polki & Bridal", "Certified", "https://jugalkishorejewellers.com", "https://jugalkishorejewellers.com", "Heritage North India jewellery house", "", ""),

    # --- JAIPUR (+4) ---
    ("Vaibhav Global Limited (VGL)", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Sitapura SEZ, Jaipur", "Diamond & Gemstone Jewellery", "Export Listed", "https://www.vaibhavglobal.com", "https://www.vaibhavglobal.com", "Listed global jewellery manufacturer", "+91 141 277 1975 / +91 141 277 0648", ""),
    ("Surana Jewellers of Jaipur", "Independent Retailer / Legacy", "Jaipur", "Rajasthan", "Jaipur", "Jadau, Polki & Diamond", "Certified", "https://www.suranajewellersofjaipur.com", "https://www.suranajewellersofjaipur.com", "Historic Jaipur royal jeweller", "+91 141 414 2000 / +91 94140 15555", "+91 96801 54227"),
    ("The Gem Palace", "Luxury Retailer / Legacy", "Jaipur", "Rajasthan", "MI Road, Jaipur", "Fine Diamond & Gemstone", "Certified", "https://www.jaipurgempalace.com", "https://www.jaipurgempalace.com", "Iconic Jaipur heritage palace jeweller", "+91 98290 05557 / +91 72300 53644", "+91 72300 53644"),
    ("Sangeeta Boochra", "Designer / Retail Brand", "Jaipur", "Rajasthan", "Jaipur", "Designer Silver, Gold & Diamond", "Certified", "https://sangeetaboochra.com", "https://sangeetaboochra.com", "Renowned Jaipur designer brand", "+91 141 404 1519 / +91 96600 00037", ""),

    # --- HYDERABAD (+4) ---
    ("Joyalukkas (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Punjagutta / Kukatpally / Dilsukhnagar", "Diamond & Gold Jewellery", "BIS / Certified", "https://www.joyalukkas.in", "https://www.joyalukkas.in", "Global retail chain", "+91 6827 422 224", "+91 99954 15000"),
    ("Lalithaa Jewellery (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Somajiguda / KPHB / Dilsukhnagar", "Gold & Diamond Jewellery", "BIS / Certified", "https://www.lalithaajewellery.com", "https://www.lalithaajewellery.com", "High-volume South India chain", "+91 90999 99916", ""),
    ("Khazana Jewellery (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Somajiguda / Kukatpally / Dilsukhnagar", "Certified Diamond & Gold", "BIS / IGI", "https://www.khazanajewellery.com", "https://www.khazanajewellery.com", "Major South India retail chain", "+91 40 6663 9900 / 1800-571-7979", "+91 73051 46664"),
    ("Kirtilals (Hyderabad)", "Retail Chain / Manufacturer", "Hyderabad", "Telangana", "Gachibowli (Cyber Hills)", "Fine Natural Diamond Jewellery", "IGI / GIA / BIS", "https://www.kirtilals.com", "https://www.kirtilals.com", "Coimbatore-HQ diamond specialist", "1800-120-0411 / +91 75400 00011", ""),

    # --- BENGALURU (+5) ---
    ("GRT Jewellers (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar / Malleswaram / Marathahalli", "Certified & Uncut Diamonds", "BIS / IGI", "https://www.grtjewels.com", "https://www.grtjewels.com", "South India major chain", "1800-599-1515", "+91 73582 51515"),
    ("Lalithaa Jewellery (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Malleswaram / Yelahanka", "Gold & Diamond Jewellery", "BIS / Certified", "https://www.lalithaajewellery.com", "https://www.lalithaajewellery.com", "South India major chain", "+91 90999 99916", ""),
    ("Khazana Jewellery (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Dickenson Rd / Jayanagar / Marathahalli", "Certified Diamond & Gold", "BIS / IGI", "https://www.khazanajewellery.com", "https://www.khazanajewellery.com", "South India major chain", "1800-571-7979", "+91 73051 46664"),
    ("Kirtilals (Bengaluru)", "Retail Chain / Manufacturer", "Bengaluru", "Karnataka", "Jayanagar 3rd Block / HSR", "Fine Natural Diamond Jewellery", "IGI / GIA / BIS", "https://www.kirtilals.com", "https://www.kirtilals.com", "Diamond specialist showroom", "1800-120-0411 / +91 75400 00111", ""),
    ("Sree Kumaran Thangamaligai (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Bengaluru / Tamil Nadu", "Gold & Diamond Jewellery", "BIS / Certified", "https://www.sktm.in", "https://www.sktm.in", "Major South India retail chain", "+91 4296 277 150", "+91 73057 93888"),

    # --- CHENNAI (+5) ---
    ("Kirtilals (Chennai)", "Retail Chain / Manufacturer", "Chennai", "Tamil Nadu", "Alwarpet / Anna Nagar", "Fine Natural Diamond Jewellery", "IGI / GIA / BIS", "https://www.kirtilals.com", "https://www.kirtilals.com", "Flagship diamond showroom", "+91 98948 40711 / 1800-120-0411", "+91 98948 40711"),
    ("Sree Kumaran Thangamaligai (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "T Nagar / Velachery / Chromepet", "Gold & Diamond Jewellery", "BIS / Certified", "https://www.sktm.in", "https://www.sktm.in", "Major T Nagar retail showroom", "+91 44 2431 0888 / +91 75400 56747", "+91 99949 81888"),
    ("Saravana Stores Elite", "Retail Chain", "Chennai", "Tamil Nadu", "T Nagar / Purasawalkam / Porur", "Gold & Diamond Jewellery", "BIS / Certified", "https://saravanaelite.com", "https://saravanaelite.com", "High-footfall Chennai showroom", "+91 44 2435 6060 / +91 78239 13777", ""),
    ("Thangamayil Jewellery (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "Purasawalkam / Gowrivakkam", "Gold & Certified Diamond", "BIS / Certified", "https://www.thangamayil.com", "https://www.thangamayil.com", "Listed Tamil Nadu jewellery chain", "1800-889-7080", "+91 93846 99886"),
    ("LKS Gold House", "Retail Chain / Legacy", "Chennai", "Tamil Nadu", "Usman Road, T Nagar / Anna Nagar", "Gold & Diamond Jewellery", "BIS / Certified", "https://www.tnagarlks.com", "https://www.tnagarlks.com", "Iconic T Nagar jeweller", "+91 44 2434 1111 / +91 95000 95208", ""),

    # --- KOLKATA (+4) ---
    ("Guinea Emporium", "Independent Retailer / Legacy", "Kolkata", "West Bengal", "B.B. Ganguly St, Bowbazar", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://www.indiamart.com/", "Bowbazar heritage jeweller", "+91 33 2241 6173 / +91 80438 64235", ""),
    ("G.C. Dey Jewellers (Dey's)", "Independent Retailer", "Kolkata", "West Bengal", "Southern Market, Kolkata", "Gold & Diamond Jewellery", "BIS Hallmark", "https://gcdeyjewellers.com", "https://gcdeyjewellers.com", "Established South Kolkata jeweller", "+91 98300 21962 / +91 82406 30443", "+91 81004 72608"),
    ("Roy Jewellers", "Independent Retailer / Chain", "Kolkata", "West Bengal", "Shyambazar / Mukundapur", "Gold & Diamond Jewellery", "BIS Hallmark", "https://royjewellers.in", "https://royjewellers.in", "Kolkata multi-branch jeweller", "+91 96412 63550", ""),
    ("Kalyan Jewellers (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Gariahat / Salt Lake", "Certified Diamond Jewellery", "BIS / IGI", "https://www.kalyanjewellers.net", "https://www.kalyanjewellers.net", "National retail chain", "1800-425-7333", ""),

    # --- AHMEDABAD (+2) ---
    ("Pachchigar Jewellers", "Retail Chain / Luxury", "Ahmedabad", "Gujarat", "Sindhu Bhavan Marg, Bodakdev", "Gold, Diamond, Polki & Bridal", "BIS / Certified", "https://pachchigarjewellers.com", "https://pachchigarjewellers.com", "Major Gujarat luxury jeweller", "+91 95125 00744 / +91 63591 93000", "+91 95125 00744"),
    ("C.H. Jewellers (Gujarat Flagship)", "Retail Chain / Flagship", "Ahmedabad", "Gujarat", "Gujarat / Vadodara Alkapuri", "Diamond, Polki & Platinum", "BIS / IGI / GIA", "https://www.chjewels.com", "https://www.chjewels.com", "45,000 sq ft Gujarat flagship", "+91 265 350 5000 / +91 63549 99513", "+91 63549 99513"),

    # --- PUNE (+4) ---
    ("Bafna Jewellers", "Retail Chain / Regional", "Pune", "Maharashtra", "Bhosari / Wakad / Chinchwad", "Gold, Diamond & Bridal", "BIS / Certified", "https://bafnajewellers.co.in", "https://bafnajewellers.co.in", "Multi-branch PCMC/Pune jeweller", "+91 74100 42964 / +91 87968 48544", ""),
    ("P.N. Gadgil & Sons (PNGS)", "Retail Chain / Legacy", "Pune", "Maharashtra", "Kothrud / Sinhagad Rd / Satara Rd", "Gold, Diamond & Maharashtrian Bridal", "BIS / IGI", "https://pngadgilandsons.com", "https://pngadgilandsons.com", "Major Pune heritage chain", "1800-233-0888 / +91 20 2461 2000", ""),
    ("C.G. Ashtekar Jewellers", "Independent Retailer / Legacy", "Pune", "Maharashtra", "Erandwana / Karve Road", "Gold & Diamond Jewellery", "BIS Hallmark", "https://www.cgajewellers.com", "https://www.cgajewellers.com", "Trusted Pune heritage jeweller", "+91 20 2544 6820", ""),
    ("Kothari Diamonds and Jewels", "Manufacturer / Retailer", "Pune", "Maharashtra", "Pune", "Diamond & Victorian Uncuts", "Certified", "https://www.kotharijewelry.com", "https://www.kotharijewelry.com", "Fine diamond & uncut specialist", "+91 99703 93931 / +91 98812 32295", "+91 99703 93931"),
]

# Read existing CSV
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
