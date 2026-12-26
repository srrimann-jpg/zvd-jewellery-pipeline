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
        "business_name": "OP Jewellers",
        "business_type": "Retailer",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Mahesh Nagar, Gopal Pura Mode",
        "diamond_focus": "22CT gold, diamond & Kundan Meena jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://wa.me/919829663150",
        "source_url": "https://wa.me/919829663150",
        "notes": "Direct WhatsApp Business catalog (wa.me/919829663150)",
        "phone": "+91 98296 63150",
        "whatsapp": "+91 98296 63150",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Suresh Jewellers",
        "business_type": "Manufacturer / Wholesaler",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Haldiyon ka Rasta, Johari Bazar",
        "diamond_focus": "92.5 silver & stone-setting jewellery",
        "certifications": "925 Silver",
        "website": "https://wa.me/919929003817",
        "source_url": "https://wa.me/919929003817",
        "notes": "Direct WhatsApp Business catalog (wa.me/919929003817)",
        "phone": "+91 99290 03817",
        "whatsapp": "+91 99290 03817",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Harsh Jewellers & Silverado Jewels",
        "business_type": "Manufacturer / Wholesaler",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Haldion Ka Rasta, Johari Bazar",
        "diamond_focus": "92.5 silver & cut-stone jewellery",
        "certifications": "925 Silver",
        "website": "https://wa.me/919057777113",
        "source_url": "https://wa.me/919057777113",
        "notes": "Direct WhatsApp Business catalog (wa.me/919057777113)",
        "phone": "+91 90577 77113",
        "whatsapp": "+91 90577 77113",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Memoria Jewels",
        "business_type": "Manufacturer / Exporter / Wholesaler",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Jaipur",
        "diamond_focus": "Precious, semi-precious, gold & silver jewellery",
        "certifications": "Certified",
        "website": "https://wa.me/917357229656",
        "source_url": "https://wa.me/917357229656",
        "notes": "Direct WhatsApp Business catalog (wa.me/917357229656)",
        "phone": "+91 73572 29656",
        "whatsapp": "+91 73572 29656",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Nine Gems",
        "business_type": "Retailer / Specialist",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "Tasker Town",
        "diamond_focus": "Certified natural gemstones & custom jewellery",
        "certifications": "Certified",
        "website": "https://wa.me/919008997997",
        "source_url": "https://wa.me/919008997997",
        "notes": "Direct WhatsApp Business catalog (wa.me/919008997997)",
        "phone": "+91 90089 97997",
        "whatsapp": "+91 90089 97997",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Pushyarka Jyotishya Gemstones",
        "business_type": "Retailer / Specialist",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "5th Main Road",
        "diamond_focus": "Astrological gemstones",
        "certifications": "Certified",
        "website": "https://wa.me/919739337771",
        "source_url": "https://wa.me/919739337771",
        "notes": "Direct WhatsApp Business catalog (wa.me/919739337771)",
        "phone": "+91 97393 37771",
        "whatsapp": "+91 97393 37771",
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
