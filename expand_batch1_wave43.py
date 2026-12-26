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
        "business_name": "HR Jewels",
        "business_type": "Manufacturer / Wholesaler",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Diamond World, Mini Bazar, Varachha",
        "diamond_focus": "Natural & lab-grown loose diamonds & jewellery",
        "certifications": "IGI / GIA",
        "website": "https://wa.me/919213690938",
        "source_url": "https://wa.me/919213690938",
        "notes": "Direct WhatsApp Business catalog (wa.me/919213690938)",
        "phone": "+91 92136 90938",
        "whatsapp": "+91 92136 90938",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Vibama Jewels",
        "business_type": "Manufacturer / Wholesaler",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Surat",
        "diamond_focus": "B2B lab-grown & natural diamonds",
        "certifications": "GIA / IGI",
        "website": "https://vibamajewels.com/",
        "source_url": "https://vibamajewels.com/",
        "notes": "Direct WhatsApp B2B line (wa.me/919054594445)",
        "phone": "+91 90545 94445",
        "whatsapp": "+91 90545 94445",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Akshay Gems",
        "business_type": "Wholesaler",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Johari Bazar",
        "diamond_focus": "Beads, gemstones & crystals",
        "certifications": "Certified",
        "website": "https://akshaygemscrystal.com/",
        "source_url": "https://akshaygemscrystal.com/",
        "notes": "Direct WhatsApp catalog (wa.me/919602795395)",
        "phone": "+91 96027 95395",
        "whatsapp": "+91 96027 95395",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Gems From Jaipur",
        "business_type": "Wholesaler / B2B",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Jaipur",
        "diamond_focus": "Bulk & custom gemstones",
        "certifications": "Certified",
        "website": "https://gemsfromjaipur.com/",
        "source_url": "https://gemsfromjaipur.com/",
        "notes": "Direct WhatsApp B2B orders (wa.me/919828882226)",
        "phone": "+91 98288 82226",
        "whatsapp": "+91 98288 82226",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Hayat Gems",
        "business_type": "Manufacturer / Exporter",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Ghat Gate",
        "diamond_focus": "Natural gemstone cutting & wholesale",
        "certifications": "Certified",
        "website": "https://hayatgems.com/",
        "source_url": "https://hayatgems.com/",
        "notes": "Direct WhatsApp bulk orders (wa.me/918233237853)",
        "phone": "+91 82332 37853",
        "whatsapp": "+91 82332 37853",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Happy Gems Jaipur",
        "business_type": "Wholesaler",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Tripolia Bazar",
        "diamond_focus": "Natural loose gemstones & beads",
        "certifications": "Certified",
        "website": "https://happygemsjaipur.com/",
        "source_url": "https://happygemsjaipur.com/",
        "notes": "Official WhatsApp wholesale inquiries",
        "phone": "+91 96800 52217",
        "whatsapp": "+91 96800 52217",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Aone Jewels",
        "business_type": "Wholesaler",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Ahmedabad",
        "diamond_focus": "1-gram gold-plated & imitation jewellery",
        "certifications": "Varies by lot",
        "website": "https://wa.me/918200867626",
        "source_url": "https://wa.me/918200867626",
        "notes": "Direct WhatsApp Business catalog (wa.me/918200867626)",
        "phone": "+91 82008 67626",
        "whatsapp": "+91 82008 67626",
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
