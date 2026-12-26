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
        "business_name": "Wadhwa Diamonds",
        "business_type": "Wholesaler / Retailer",
        "city": "Delhi/NCR",
        "state": "Delhi",
        "hub_area": "Karol Bagh",
        "diamond_focus": "Diamond jewellery & loose diamonds",
        "certifications": "Certified",
        "website": "https://wadhwadiamonds.in/",
        "source_url": "https://wadhwadiamonds.in/",
        "notes": "Official WhatsApp/phone line",
        "phone": "+91 98112 24252",
        "whatsapp": "+91 98112 24252",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Diamond Factory",
        "business_type": "Manufacturer / Supplier",
        "city": "Delhi/NCR",
        "state": "Delhi",
        "hub_area": "Kirti Nagar",
        "diamond_focus": "Fine diamond jewellery manufacturing",
        "certifications": "Certified",
        "website": "https://diamondfactorydelhi.com/",
        "source_url": "https://diamondfactorydelhi.com/",
        "notes": "Official phone/WhatsApp support",
        "phone": "+91 93506 05060",
        "whatsapp": "+91 93506 05060",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Zorba Diamond Private Limited",
        "business_type": "Wholesaler / Manufacturer",
        "city": "Kolkata",
        "state": "West Bengal",
        "hub_area": "Gold Plaza, Adi Banstalla Ln, Burrabazar",
        "diamond_focus": "Wholesale fine diamond jewellery",
        "certifications": "Certified",
        "website": "https://zorbadiamond.com/",
        "source_url": "https://zorbadiamond.com/",
        "notes": "Support WhatsApp: +91 98362 07558; Founder: +91 85850 22333",
        "phone": "+91 98362 07558",
        "whatsapp": "+91 98362 07558",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Royale Diamonds",
        "business_type": "Manufacturer / Wholesaler",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Pune",
        "diamond_focus": "Wholesale diamond jewellery",
        "certifications": "Certified",
        "website": "https://royalediamonds.com/",
        "source_url": "https://royalediamonds.com/",
        "notes": "Official contact/WhatsApp line",
        "phone": "+91 86980 11110",
        "whatsapp": "+91 86980 11110",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Prabhune Diamonds & Stones",
        "business_type": "Wholesaler / Retailer",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Chinchwad",
        "diamond_focus": "Diamonds & precious stones",
        "certifications": "Certified",
        "website": "https://www.justdial.com/",
        "source_url": "https://www.justdial.com/",
        "notes": "Direct phone/WhatsApp contact",
        "phone": "+91 95619 66679",
        "whatsapp": "+91 95619 66679",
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
