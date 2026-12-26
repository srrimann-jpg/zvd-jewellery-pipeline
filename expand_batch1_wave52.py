import csv
import json
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

BASE = Path(r"d:\Antigravity - ZVD\brain\india-diamond-jewellers")
MASTER_CSV = BASE / "india_diamond_jewellers_batch1.csv"
CITIES_DIR = BASE / "cities"
XLSX_PATH = BASE / "india_diamond_jewellers_batch1.xlsx"
SYNC_JSON = BASE / "sync_sheet.json"

COLUMNS = [
    "business_name", "business_type", "city", "state", "hub_area",
    "diamond_focus", "certifications", "website", "source_url",
    "notes", "phone", "whatsapp", "date_verified",
]

CITY_ORDER = [
    "Mumbai", "Surat", "Delhi/NCR", "Jaipur", "Hyderabad",
    "Bengaluru", "Chennai", "Kolkata", "Ahmedabad", "Pune",
]

CITY_FILE_MAP = {
    "Mumbai": "mumbai.csv",
    "Surat": "surat.csv",
    "Delhi/NCR": "delhi_ncr.csv",
    "Jaipur": "jaipur.csv",
    "Hyderabad": "hyderabad.csv",
    "Bengaluru": "bengaluru.csv",
    "Chennai": "chennai.csv",
    "Kolkata": "kolkata.csv",
    "Ahmedabad": "ahmedabad.csv",
    "Pune": "pune.csv",
}

NEW_RECORDS = [
    {
        "business_name": "Adinath Diamonds",
        "business_type": "Wholesaler / Association Member",
        "city": "Delhi/NCR",
        "state": "Delhi",
        "hub_area": "Hari Janak Place, Karol Bagh",
        "diamond_focus": "Diamond & fine jewellery",
        "certifications": "Delhi Jewellers Association",
        "website": "https://delhijewellersassociation.org/",
        "source_url": "https://delhijewellersassociation.org/",
        "notes": "Contact: Nayan Jain; mobile/WhatsApp listed in association directory",
        "phone": "+91 98112 70999",
        "whatsapp": "+91 98112 70999",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Durga Jewellers",
        "business_type": "Wholesaler / Exhibitor",
        "city": "Delhi/NCR",
        "state": "Delhi",
        "hub_area": "Kucha Mahajani, Chandni Chowk",
        "diamond_focus": "Wholesale gold & diamond jewellery",
        "certifications": "Trade Exhibitor",
        "website": "https://jewelleryfair.in/",
        "source_url": "https://jewelleryfair.in/",
        "notes": "Contact: Manoj Soni; listed in Jewellery Fair directory",
        "phone": "+91 98735 90999",
        "whatsapp": "+91 98735 90999",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Diva Classic Jewels and Gems Pvt Ltd",
        "business_type": "Wholesaler / Exhibitor",
        "city": "Delhi/NCR",
        "state": "Delhi",
        "hub_area": "Kucha Mahajani, Chandni Chowk",
        "diamond_focus": "Gems & diamond jewellery",
        "certifications": "Trade Exhibitor",
        "website": "https://jewelleryfair.in/",
        "source_url": "https://jewelleryfair.in/",
        "notes": "Contact: Kanika Agrawal; listed in Jewellery Fair directory",
        "phone": "+91 98993 86984",
        "whatsapp": "+91 98993 86984",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Abhishek Dosi",
        "business_type": "Association Member / Jeweller",
        "city": "Delhi/NCR",
        "state": "Delhi",
        "hub_area": "South Extension II",
        "diamond_focus": "Fine & designer diamond jewellery",
        "certifications": "Delhi Jewellers Association",
        "website": "https://delhijewellersassociation.org/",
        "source_url": "https://delhijewellersassociation.org/",
        "notes": "Listed in Delhi Jewellers Association directory",
        "phone": "+91 98114 13213",
        "whatsapp": "+91 98114 13213",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Abhushan Jewellers",
        "business_type": "Retailer",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Prernatirth Derasar Road, Satellite",
        "diamond_focus": "Gold & diamond jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://abhushanjeweller.in/",
        "source_url": "https://abhushanjeweller.in/",
        "notes": "Official contact/WhatsApp line",
        "phone": "+91 81609 09468",
        "whatsapp": "+91 81609 09468",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Bintul Jewellery",
        "business_type": "Retailer",
        "city": "Hyderabad",
        "state": "Telangana",
        "hub_area": "Banjara Hills / Masab Tank",
        "diamond_focus": "Gold & diamond jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://hyderabad-jewellery.com/",
        "source_url": "https://hyderabad-jewellery.com/",
        "notes": "Official WhatsApp line",
        "phone": "+91 95813 46434",
        "whatsapp": "+91 95813 46434",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Yogendra D Ashtekar Jewellers",
        "business_type": "Retailer",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Laxmi Road, Sadashiv Peth",
        "diamond_focus": "Gold & diamond jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://idbf.in/",
        "source_url": "https://idbf.in/",
        "notes": "Mobile/WhatsApp contact listed in directory",
        "phone": "+91 70208 52203",
        "whatsapp": "+91 70208 52203",
        "date_verified": "2026-12-26",
    },
]

def main():
    rows = []
    seen = set()
    if MASTER_CSV.exists():
        with MASTER_CSV.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for r in reader:
                key = (r.get("business_name", "").strip().lower(), r.get("city", "").strip().lower())
                if key not in seen:
                    seen.add(key)
                    rows.append({c: r.get(c, "") for c in COLUMNS})

    added = 0
    for r in NEW_RECORDS:
        key = (r["business_name"].strip().lower(), r["city"].strip().lower())
        if key not in seen:
            seen.add(key)
            rows.append({c: r.get(c, "") for c in COLUMNS})
            added += 1

    order_idx = {c: i for i, c in enumerate(CITY_ORDER)}
    rows.sort(key=lambda r: (order_idx.get(r["city"], 99), r["business_name"].lower()))

    with MASTER_CSV.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)

    CITIES_DIR.mkdir(parents=True, exist_ok=True)
    for city, fname in CITY_FILE_MAP.items():
        crows = [r for r in rows if r["city"] == city]
        with (CITIES_DIR / fname).open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS)
            w.writeheader()
            w.writerows(crows)

    total = len(rows)
    with_phone = sum(1 for r in rows if r.get("phone", "").strip())
    with_wa = sum(1 for r in rows if r.get("whatsapp", "").strip())
    print(f"Added: {added} | Total rows: {total} | With phone: {with_phone} | With WhatsApp: {with_wa}")

    wb = Workbook()
    ws_sum = wb.active
    ws_sum.title = "Summary"
    header_fill = PatternFill(start_color="1F2937", end_color="1F2937", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)

    ws_sum.append(["City", "Total Businesses", "With Phone", "With WhatsApp"])
    for cell in ws_sum[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    for city in CITY_ORDER:
        crows = [r for r in rows if r["city"] == city]
        cp = sum(1 for r in crows if r.get("phone", "").strip())
        cw = sum(1 for r in crows if r.get("whatsapp", "").strip())
        print(f"  {city}: {len(crows)} total ({cp} phone, {cw} WA)")
        ws_sum.append([city, len(crows), cp, cw])
    ws_sum.append(["TOTAL", total, with_phone, with_wa])

    def write_sheet(ws, data_rows):
        ws.append(COLUMNS)
        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
        for r in data_rows:
            ws.append([r.get(c, "") for c in COLUMNS])

    ws_master = wb.create_sheet("Master Database")
    write_sheet(ws_master, rows)
    for city in CITY_ORDER:
        safe_title = city.replace("/", "-")[:31]
        ws_c = wb.create_sheet(safe_title)
        write_sheet(ws_c, [r for r in rows if r["city"] == city])

    wb.save(XLSX_PATH)
    print("Updated Excel successfully.")

    values = [COLUMNS] + [[r.get(c, "") for c in COLUMNS] for r in rows]
    payload = [
        {
            "op": "write",
            "range": f"'Master Database'!A1:M{len(values)}",
            "data": values,
            "value_input": "RAW",
        }
    ]
    SYNC_JSON.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

if __name__ == "__main__":
    main()
