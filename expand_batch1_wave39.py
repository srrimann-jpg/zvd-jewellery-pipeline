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
        "business_name": "Anjali Jewellers",
        "business_type": "Retailer / Regional Chain",
        "city": "Kolkata",
        "state": "West Bengal",
        "hub_area": "Gariahat / Golpark",
        "diamond_focus": "Gold & diamond jewellery",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://anjalijewellers.in/",
        "source_url": "https://anjalijewellers.in/",
        "notes": "Official WhatsApp customer support line",
        "phone": "+91 98307 11992",
        "whatsapp": "+91 98307 11992",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Heer Jewels Private Limited",
        "business_type": "Wholesaler / Retailer",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Ellisbridge, CG Road",
        "diamond_focus": "Antique gold & diamond jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://wa.me/919924777418",
        "source_url": "https://wa.me/919924777418",
        "notes": "Direct WhatsApp Business catalog (wa.me/919924777418)",
        "phone": "+91 99247 77418",
        "whatsapp": "+91 99247 77418",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Devi Bangles",
        "business_type": "Wholesaler",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Khadia, Old City",
        "diamond_focus": "Traditional bangles & ornaments",
        "certifications": "Varies by lot",
        "website": "https://wa.me/919974499561",
        "source_url": "https://wa.me/919974499561",
        "notes": "Direct WhatsApp Business catalog (wa.me/919974499561)",
        "phone": "+91 99744 99561",
        "whatsapp": "+91 99744 99561",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "RJ Jewellers and Sons",
        "business_type": "Wholesaler",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Hadapsar",
        "diamond_focus": "Wholesale gold & diamond jewellery",
        "certifications": "Varies by lot",
        "website": "https://wa.me/919960625056",
        "source_url": "https://wa.me/919960625056",
        "notes": "Direct WhatsApp Business catalog (wa.me/919960625056)",
        "phone": "+91 99606 25056",
        "whatsapp": "+91 99606 25056",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Charbhuja Jewellers",
        "business_type": "Retailer",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Pune",
        "diamond_focus": "Gold, silver & jewellery retail",
        "certifications": "BIS Hallmark",
        "website": "https://wa.me/917014223885",
        "source_url": "https://wa.me/917014223885",
        "notes": "Direct WhatsApp Business catalog (wa.me/917014223885)",
        "phone": "+91 70142 23885",
        "whatsapp": "+91 70142 23885",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Hiral Jewels",
        "business_type": "Wholesaler / Retailer",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Sowcarpet",
        "diamond_focus": "Wholesale & retail fashion jewellery",
        "certifications": "Varies by lot",
        "website": "https://wa.me/919952022522",
        "source_url": "https://wa.me/919952022522",
        "notes": "Direct WhatsApp wholesale line (wa.me/919952022522)",
        "phone": "+91 99520 22522",
        "whatsapp": "+91 99520 22522",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Dhanalakshmi Creation",
        "business_type": "Wholesaler / Retailer",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Sowcarpet",
        "diamond_focus": "Bridal & gold-copy jewellery",
        "certifications": "Varies by lot",
        "website": "https://wa.me/919025213856",
        "source_url": "https://wa.me/919025213856",
        "notes": "Direct WhatsApp orders (wa.me/919025213856)",
        "phone": "+91 90252 13856",
        "whatsapp": "+91 90252 13856",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Ranuja Jewellers",
        "business_type": "Wholesaler / Retailer",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Chennai",
        "diamond_focus": "Temple jewellery & chains",
        "certifications": "Varies by lot",
        "website": "https://wa.me/918608958870",
        "source_url": "https://wa.me/918608958870",
        "notes": "Direct WhatsApp orders (wa.me/918608958870)",
        "phone": "+91 86089 58870",
        "whatsapp": "+91 86089 58870",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Kaveri Fashion Jewellery",
        "business_type": "Retailer / Bridal",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Sowcarpet",
        "diamond_focus": "Bridal jewellery collections",
        "certifications": "Varies by lot",
        "website": "https://wa.me/919003650932",
        "source_url": "https://wa.me/919003650932",
        "notes": "Direct WhatsApp orders (wa.me/919003650932)",
        "phone": "+91 90036 50932",
        "whatsapp": "+91 90036 50932",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Manubhai Jewellers",
        "business_type": "Retailer",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Borivali & Thane",
        "diamond_focus": "Gold & diamond bridal jewellery",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://manubhai.in/",
        "source_url": "https://manubhai.in/",
        "notes": "Official WhatsApp line (wa.me/919240233333)",
        "phone": "+91 92402 33333",
        "whatsapp": "+91 92402 33333",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "WHP Jewellers (Waman Hari Pethe)",
        "business_type": "Retailer / Regional Chain",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Dadar, Vile Parle, Borivali, Vashi",
        "diamond_focus": "Certified diamond & gold jewellery",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://whpjewellers.com/",
        "source_url": "https://whpjewellers.com/",
        "notes": "Official WhatsApp line (wa.me/917400154464)",
        "phone": "+91 74001 54464",
        "whatsapp": "+91 74001 54464",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Lilavati Jewellers",
        "business_type": "Retailer",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Lokmanya Tilak Road",
        "diamond_focus": "Gold & diamond jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://wa.me/918879803019",
        "source_url": "https://wa.me/918879803019",
        "notes": "Direct WhatsApp Business catalog (wa.me/918879803019)",
        "phone": "+91 88798 03019",
        "whatsapp": "+91 88798 03019",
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
