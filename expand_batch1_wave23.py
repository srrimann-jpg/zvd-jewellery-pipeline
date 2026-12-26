import csv
import json
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_CSV = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
CITIES_DIR = os.path.join(OUT_DIR, "cities")

# WhatsApp enrichments for existing Batch 1 businesses (match_substring_lower, city, whatsapp)
WA_ENRICHMENTS = [
    ("belgee diamonds", "Delhi/NCR", "+91-9354839863"),
    ("jewelspire", "Jaipur", "+91 88907 75923"),
    ("taparia jewels", "Jaipur", "+91 99509 66382"),
    ("diamondsutra", "Jaipur", "+91 97999 97528"),
    ("aurya diamonds", "Bengaluru", "+91 91872 35784"),
    ("mangalore jewels", "Bengaluru", "+91 98802 99462"),
    ("chennai diamonds", "Chennai", "+91 77889 93142"),
    ("vajra jewels", "Ahmedabad", "+91 98799 55110"),
    ("adorné", "Pune", "+91 86986 66555"),
    ("vasundhara diamond roof", "Hyderabad", "+91 76758 98989"),
]

# Wave 23 verified Batch 1 records — ALL with WhatsApp numbers!
NEW_RECORDS = [
    # --- MUMBAI (+1) ---
    ("Tinch Jewels", "Retailer / Boutique", "Mumbai", "Maharashtra", "Borivali West, Mumbai", "Custom Diamond Jewellery", "Certified", "https://tinchjewels.com", "https://tinchjewels.com", "Custom diamond studio", "+91 77188 29472", "+91 77188 29472"),

    # --- SURAT (+6) ---
    ("Surati Jewellery Factory", "Manufacturer / B2B", "Surat", "Gujarat", "Surat, Gujarat", "Custom Diamond Jewellery", "Trade Certified", "https://sjfjewels.com", "https://sjfjewels.com", "B2B custom jewellery factory", "+91 78378 34781", "+91 78378 34781"),
    ("Liora Diamond", "Wholesaler / Trader", "Surat", "Gujarat", "Surat, Gujarat", "Loose Diamonds", "Trade Certified", "https://lioradiamond.com", "https://lioradiamond.com", "Loose diamonds trade desk", "+91 63539 46761", "+91 63539 46761"),
    ("Vibama Jewels", "Manufacturer / Wholesaler", "Surat", "Gujarat", "Surat, Gujarat", "Diamond Jewellery", "Trade Certified", "https://vibamajewels.com", "https://vibamajewels.com", "Diamond wholesaler & maker", "+91 90545 94445", "+91 90545 94445"),
    ("Caratline Diamond", "Manufacturer / LGD", "Surat", "Gujarat", "Surat, Gujarat", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://caratlinediamond.in", "https://caratlinediamond.in", "LGD wholesale supplier", "+91 76005 89004", "+91 76005 89004"),
    ("R Sutariya Exports", "Manufacturer / LGD", "Surat", "Gujarat", "Surat, Gujarat", "Certified Lab-Grown Diamonds", "IGI / GIA", "https://rsutariyaexports.com", "https://rsutariyaexports.com", "LGD manufacturer & exporter", "+91 98985 07686", "+91 98985 07686"),
    ("Vishvani Diamond", "Wholesaler / Manufacturer", "Surat", "Gujarat", "Surat, Gujarat", "Loose Stones & Diamond Jewellery", "Trade Certified", "", "https://wa.me/919023604374", "Wholesale diamond desk", "+91 90236 04374", "+91 90236 04374"),

    # --- JAIPUR (+2) ---
    ("Happy Gems Jaipur", "Wholesaler / Retailer", "Jaipur", "Rajasthan", "Tripolia Bazar, Jaipur", "Natural Gemstones & Jewellery", "Certified", "https://happygemsjaipur.com", "https://happygemsjaipur.com", "Tripolia Bazar gem house", "+91 96800 52217", "+91 96800 52217"),
    ("Avani Gems", "Wholesaler / LGD", "Jaipur", "Rajasthan", "Jaipur, Rajasthan", "Lab-Grown Gemstones & Diamonds", "Certified", "", "https://wa.me/", "LGD & gem wholesaler", "+91 98285 70888", "+91 98285 70888"),

    # --- HYDERABAD (+3) ---
    ("Krishna Jewellers Pearls & Gems", "Retail Chain / Regional", "Hyderabad", "Telangana", "Jubilee Hills, Hyderabad", "Diamond, Pearls & Gems", "BIS / Certified", "https://krishnajewellers.com", "https://krishnajewellers.com", "Multi-store legacy brand", "+91 84990 11111", "+91 84990 11111"),
    ("Marri Gold and Diamonds", "Retail Chain / Regional", "Hyderabad", "Telangana", "Kukatpally / Dilsukhnagar", "Gold & Diamond Jewellery", "BIS / Certified", "https://marrigoldanddiamonds.com", "https://marrigoldanddiamonds.com", "Kukatpally & Dilsukhnagar", "+91 99125 99999", "+91 99125 99999"),
    ("Mukunda Jewellery", "Independent Retailer", "Hyderabad", "Telangana", "Kothapet / Saroornagar", "Gold & Diamond Jewellery", "BIS Hallmark", "https://mukundajewellery.com", "https://mukundajewellery.com", "Kothapet showroom", "+91 91607 66076 / +91 96424 23443", "+91 91607 66076"),

    # --- BENGALURU (+1) ---
    ("Milan Jewellers", "Wholesaler / Retailer", "Bengaluru", "Karnataka", "Bengaluru, Karnataka", "Diamond & Gold Jewellery", "Trade Listed", "", "https://wa.me/919353071526", "Wholesale & retail diamond", "+91 93530 71526", "+91 93530 71526"),

    # --- CHENNAI (+1) ---
    ("Mystic Diamonds", "Wholesaler / Retailer", "Chennai", "Tamil Nadu", "Sowcarpet, Chennai", "Certified Diamond Jewellery", "Certified", "https://tedjewels.com", "https://tedjewels.com", "Sowcarpet diamond studio", "+91 87007 88007", "+91 87007 88007"),

    # --- AHMEDABAD (+2) ---
    ("Gharenu", "Retailer / Designer", "Ahmedabad", "Gujarat", "Ambawadi, Ahmedabad", "Bespoke Natural Diamonds", "Certified", "", "https://wa.me/918238007003", "Ambawadi bespoke studio", "+91 82380 07003", "+91 82380 07003"),
    ("Amol Jewels", "Independent Retailer", "Ahmedabad", "Gujarat", "Krishnanagar, Ahmedabad", "Gold, Diamond & Antique", "BIS / Certified", "", "https://wa.me/919898091916", "Krishnanagar showroom", "+91 98980 91916", "+91 98980 91916"),

    # --- PUNE (+3) ---
    ("Maheera Jewels", "Retailer / LGD", "Pune", "Maharashtra", "Dhankawadi, Pune", "Natural & Lab-Grown Diamonds", "IGI / GIA", "https://maheeradiamonds.com", "https://maheeradiamonds.com", "Custom diamond studio", "+91 96049 14520", "+91 96049 14520"),
    ("RJ Jewellers and Sons", "Independent Retailer", "Pune", "Maharashtra", "Hadapsar, Pune", "Gold & Diamond Jewellery", "BIS Hallmark", "", "https://wa.me/", "Hadapsar showroom", "+91 99606 25056", "+91 99606 25056"),
    ("Vaidya Gems & Diamonds", "Retailer / Wholesaler", "Pune", "Maharashtra", "Erandwane, Pune", "Certified Diamonds & Gemstones", "Certified", "https://vaidyagemsdiamonds.com", "https://vaidyagemsdiamonds.com", "Erandwane gem house", "+91 98234 26397 / +91 80876 14516", "+91 98234 26397"),
]

with open(MASTER_CSV, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    headers = next(reader)
    existing_rows = list(reader)

p_i, w_i = headers.index("phone"), headers.index("whatsapp")

# 1. Enrich existing rows with WhatsApp numbers
enriched = 0
for r in existing_rows:
    if r[w_i]:
        continue
    name_l, city = r[0].strip().lower(), r[2].strip()
    for substr, target_city, wa in WA_ENRICHMENTS:
        if city == target_city and substr in name_l:
            r[w_i] = wa
            if not r[p_i]:
                r[p_i] = wa
            enriched += 1
            break

# 2. Add new WhatsApp-verified records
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

with_phone = sum(1 for r in existing_rows if r[p_i])
with_wa = sum(1 for r in existing_rows if r[w_i])
print(f"Enriched WA: {enriched} | Added: {added} | Total rows: {len(existing_rows)} | With phone: {with_phone} | With WhatsApp: {with_wa}")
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
