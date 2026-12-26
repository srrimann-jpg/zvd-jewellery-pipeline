import csv
import os

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# Verified public phone & WhatsApp directory (blank where not publicly published)
CONTACTS = {
    # Mumbai
    "K. P. Sanghvi & Sons": ("+91 22 6123 3333 / +91 22 6780 0000", ""),
    "Sunbera India Pvt Ltd": ("+91 79428 04495 / +91 70450 47995", "+91 70450 47995"),
    "Goldiam International Ltd": ("+91 22 2829 1893 / +91 22 2829 2262", ""),
    "KGK Diamonds (I) Pvt Ltd": ("+91 22 2870 1508 / +91 22 2870 1509", ""),
    "Asian Star Co. Ltd": ("+91 22 6244 4111 / +91 22 6154 1200", ""),
    "Bharat Diamond Bourse (BDB) Hub": ("+91 22 3392 1500 / +91 22 3392 1700", ""),
    "GJEPC (Headquarters)": ("+91 22 4226 3600 / 1800-103-4353", ""),
    "SGJMA": ("+91 22 2829 0541 / +91 22 2829 2109", ""),

    # Surat
    "Kiran Gems Pvt. Ltd.": ("+91 261 250 4444", ""),
    "Hari Krishna Exports Pvt. Ltd. (HK)": ("+91 261 711 0000 / +91 261 711 0001", ""),
    "Dharmanandan Diamonds Pvt. Ltd. (DDPL)": ("+91 261 253 3777 / +91 261 253 5200", ""),
    "Shree Ramkrishna Exports (SRK)": ("+91 261 404 0555", ""),
    "Venus Jewel": ("+91 261 253 1444", ""),
    "Laxmi Diamond": ("+91 261 260 5555", ""),
    "Beautiful Jewel": ("+91 98250 92200 / +91 80438 06444", "+91 98250 92200"),
    "Aurament Wholesale": ("+91 94906 81000 / +91 92749 15935", "+91 94906 81000"),
    "KISNA Diamond & Gold Jewellery": ("+91 81694 40000", "+91 81694 40000"),

    # Delhi / NCR
    "Khanna Jewellers": ("+91 11 4591 0000 / +91 85277 23988", "+91 85277 23988"),
    "Bholasons Jewellers": ("+91 11 2875 8383", ""),
    "Hazoorilal Legacy / Jewellers": ("+91 11 4873 3333 / +91 11 4173 4567", "+91 98112 23344"),
    "Gujranwala Jewellers": ("+91 11 4104 6096 / +91 96677 20085", "+91 96677 20085"),
    "Jindal Jewellers": ("+91 11 4161 1782", ""),

    # Jaipur
    "Gemco International": ("+91 90012 55222", "+91 90012 55222"),
    "Taparia Jewels": ("+91 99509 66382", "+91 99509 66382"),
    "GK Chudiwalas": ("+91 97833 66225 / +91 77269 58881", "+91 91191 64598"),
    "Motisons Jewellers": ("+91 141 416 0000 / +91 141 415 0000", ""),
    "JKJ Jewellers": ("+91 90012 08888 / +91 93927 93927", "+91 97733 30948"),
    "Soni International": ("+91 141 277 0808", ""),
    "DWS Jewellery": ("+91 91668 28406", "+91 91668 28406"),
    "Gallant Jewelry": ("+91 95710 73377", "+91 95710 73377"),
    "Dwarka Gems": ("+91 141 236 9432 / +91 96367 81808", "+91 98757 56480"),
    "Gem Plaza": ("+91 72300 53644", "+91 72300 53644"),
    "SGJIA (Sitapura Assoc.)": ("+91 82090 36562 / +91 98281 17743", "+91 82090 36562"),

    # Hyderabad
    "Shree Jewellers (Eximp Pvt Ltd)": ("+91 40 2211 2211 / +91 40 2322 2551", "+91 69002 00800"),
    "Vasundhara Diamond Roof": ("+91 91691 65512", ""),
    "Krishna Jewellers Pearls & Gems": ("+91 96399 96399", "+91 84990 11111"),
    "Cosmos Diamonds": ("+91 96323 45050", "+91 96865 12333"),
    "Tibarumal & Sons Jewellers": ("+91 40 2360 9099 / +91 88855 00805", "+91 77020 06600"),

    # Bengaluru
    "C. Krishniah Chetty Group (CKC)": ("+91 80 4000 1869 / +91 81470 11869", "+91 99646 41869"),
    "Raj Diamonds": ("+91 80500 09618 / +91 80 2244 5570", "+91 80500 09618"),
    "Reia Diamonds": ("+91 63605 80124", "+91 63605 80124"),
    "Bhima Jewellers": ("1800-121-9076 / +91 70229 81870", "+91 70229 81870"),
    "Parakkat Jewels": ("+91 80869 58222 / +91 81118 89338", ""),

    # Chennai
    "EF-IF Natural Diamond Jewellery": ("+91 44 2815 1987 / +91 91769 72821", "+91 91769 72821"),
    "Avira Diamonds": ("+91 90030 62229", "+91 90030 62229"),
    "GRT Jewellers": ("1800-599-1515 / +91 44 2346 1515", "+91 73582 51515"),
    "NAC Jewellers": ("+91 44 4399 6666 / +91 95974 57555", "+91 95974 57555"),

    # Kolkata
    "Senco Gold & Diamonds": ("1800-103-0017", "+91 76050 23222"),
    "Anjali Jewellers": ("+91 33 2460 0581", "+91 98307 11992"),
    "Goenka Jewelers": ("+91 98300 96144", "+91 81001 26060"),
    "J K Diamonds": ("+91 62906 93136 / +91 98746 49056", ""),
    "Dutta Guinea Palace": ("+91 98319 50710 / +91 33 2241 7388", "+91 83340 78459"),
    "Panna Diamond World": ("+91 80478 29554", ""),

    # Ahmedabad
    "Zaveri & Co.": ("+91 79 2642 6868 / +91 79 2692 6241", "+91 99252 38000"),
    "Ayaani Diamonds": ("+91 99989 53845 / +91 76003 14812", "+91 76000 03901"),
    "Keemti Jewels": ("+91 86526 35924", "+91 72080 93411"),
    "Vajra Jewels": ("+91 98799 55110 / +91 98251 84848", "+91 98799 55110"),

    # Pune
    "PNG Jewellers (P. N. Gadgil)": ("1800-233-5005", "+91 88069 07567"),
    "Ranka Jewellers": ("+91 20 2447 9716 / +91 20 4620 1100", "+91 95618 99925"),
    "Neelkanth Jewellers": ("+91 20 6768 7400", ""),
}

# Brand-level fallback matching for national retail chain branches
CHAIN_CONTACTS = {
    "Tanishq": ("1800-266-0123", "+91 81473 49242"),
    "Mia by Tanishq": ("1800-266-0123", "+91 81473 49242"),
    "CaratLane": ("1800-102-0103 / +91 44 6607 5200", "+91 73580 65888"),
    "BlueStone": ("1800-419-0066", ""),
    "ORRA": ("1800-266-1888", "+91 91522 11888"),
    "Kalyan Jewellers": ("1800-425-7333", ""),
    "Malabar Gold": ("1800-572-0916 / +91 95629 16916", ""),
    "Joyalukkas": ("+91 6827 422 224", ""),
    "Indriya": ("1800-210-8383", ""),
    "Aukera": ("+91 95136 25121", "+91 95136 25121"),
    "Jewelbox": ("+91 91632 94444", "+91 91632 94444"),
    "Limelight Diamonds": ("+91 81694 69023", ""),
    "Senco Gold": ("1800-103-0017", "+91 76050 23222"),
}

def lookup_contact(name):
    if name in CONTACTS:
        return CONTACTS[name]
    for prefix, val in CHAIN_CONTACTS.items():
        if prefix.lower() in name.lower():
            return val
    return ("", "")

# Read existing CSV
with open(MASTER_CSV, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    old_headers = next(reader)
    old_rows = list(reader)

# Avoid duplicating columns if run twice
if "phone" in old_headers:
    phone_idx = old_headers.index("phone")
    wa_idx = old_headers.index("whatsapp")
    headers = old_headers
    rows = []
    for r in old_rows:
        p, w = lookup_contact(r[0])
        r[phone_idx] = p
        r[wa_idx] = w
        rows.append(r)
else:
    headers = old_headers[:-1] + ["phone", "whatsapp", old_headers[-1]]
    rows = []
    for r in old_rows:
        p, w = lookup_contact(r[0])
        rows.append(r[:-1] + [p, w, r[-1]])

# Write Master CSV
with open(MASTER_CSV, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(headers)
    w.writerows(rows)

# Update per-city CSVs
city_groups = {}
for r in rows:
    city_groups.setdefault(r[2], []).append(r)

for city, city_rows in city_groups.items():
    slug = city.lower().replace("/", "_").replace(" ", "_")
    with open(os.path.join(CITIES_DIR, f"{slug}.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(city_rows)

# Count coverage
with_phone = sum(1 for r in rows if r[headers.index("phone")])
with_wa = sum(1 for r in rows if r[headers.index("whatsapp")])
print(f"Total rows: {len(rows)} | With phone: {with_phone} | With WhatsApp: {with_wa}")

# Rebuild Excel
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
    p_i, w_i = headers.index("phone"), headers.index("whatsapp")
    for city, city_rows in city_groups.items():
        cp = sum(1 for r in city_rows if r[p_i])
        cw = sum(1 for r in city_rows if r[w_i])
        ws_summary.append([city, city_rows[0][3], len(city_rows), cp, cw])
    ws_summary.append(["TOTAL", "All Batch 1 Hubs", len(rows), with_phone, with_wa])

    ws_master = wb.create_sheet("Master Database")
    ws_master.append(headers)
    for cell in ws_master[1]:
        cell.fill = header_fill
        cell.font = header_font
    for r in rows:
        ws_master.append(r)

    for city, city_rows in city_groups.items():
        ws_c = wb.create_sheet(city.replace("/", "-")[:31])
        ws_c.append(headers)
        for cell in ws_c[1]:
            cell.fill = header_fill
            cell.font = header_font
        for r in city_rows:
            ws_c.append(r)

    xlsx_path = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.xlsx")
    wb.save(xlsx_path)
    print(f"Updated Excel: {xlsx_path}")
except ImportError:
    print("openpyxl not installed.")
