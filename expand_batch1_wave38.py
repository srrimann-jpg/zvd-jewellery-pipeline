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
        "business_name": "Cherish Diam's",
        "business_type": "Manufacturer / Exporter",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Mahidharpura",
        "diamond_focus": "Lab-grown diamond jewellery, solitaires & loose diamonds",
        "certifications": "IGI / GIA",
        "website": "https://wa.me/917575844413",
        "source_url": "https://wa.me/917575844413",
        "notes": "Direct WhatsApp Business catalog (wa.me/917575844413)",
        "phone": "+91 75758 44413",
        "whatsapp": "+91 75758 44413",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Nixara Jewels",
        "business_type": "Manufacturer",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Katargam",
        "diamond_focus": "Lab-grown diamonds & custom jewellery",
        "certifications": "IGI / Certified",
        "website": "https://wa.me/919512340065",
        "source_url": "https://wa.me/919512340065",
        "notes": "Direct WhatsApp Business catalog (wa.me/919512340065)",
        "phone": "+91 95123 40065",
        "whatsapp": "+91 95123 40065",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Oravelle Co Pvt Ltd",
        "business_type": "Wholesaler / Manufacturer",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Varachha Road",
        "diamond_focus": "Lab-grown diamond jewellery & solitaires",
        "certifications": "IGI / Certified",
        "website": "https://wa.me/919427235425",
        "source_url": "https://wa.me/919427235425",
        "notes": "Direct WhatsApp Business catalog (wa.me/919427235425)",
        "phone": "+91 94272 35425",
        "whatsapp": "+91 94272 35425",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Evertrust Jewels",
        "business_type": "Exporter / Manufacturer",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Surat",
        "diamond_focus": "Certified loose natural & lab-grown diamonds, solitaires",
        "certifications": "IGI / GIA",
        "website": "https://wa.me/916353775658",
        "source_url": "https://wa.me/916353775658",
        "notes": "Direct WhatsApp Business catalog (wa.me/916353775658)",
        "phone": "+91 63537 75658",
        "whatsapp": "+91 63537 75658",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "G9 Jewellery",
        "business_type": "Retailer / Manufacturer",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Surat",
        "diamond_focus": "Real gold & lab-grown diamond certified jewellery",
        "certifications": "IGI / BIS Hallmark",
        "website": "https://wa.me/917285858542",
        "source_url": "https://wa.me/917285858542",
        "notes": "Direct WhatsApp Business catalog (wa.me/917285858542)",
        "phone": "+91 72858 58542",
        "whatsapp": "+91 72858 58542",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Krishna Diamonds",
        "business_type": "Manufacturer / Wholesaler",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Surat",
        "diamond_focus": "CVD/HPHT lab-grown & natural diamonds",
        "certifications": "IGI / GIA",
        "website": "https://wa.me/917984069879",
        "source_url": "https://wa.me/917984069879",
        "notes": "Direct WhatsApp Business catalog (wa.me/917984069879)",
        "phone": "+91 79840 69879",
        "whatsapp": "+91 79840 69879",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Jaipur Polki House",
        "business_type": "Manufacturer / Retailer",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "C-Scheme",
        "diamond_focus": "Uncut diamond Polki, Jadau & gemstone chokers",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://jaipurpolkihouse.com/",
        "source_url": "https://jaipurpolkihouse.com/",
        "notes": "Offers video-call shopping & WhatsApp inquiries",
        "phone": "+91 98298 23752",
        "whatsapp": "+91 98298 23752",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Solitaire Waves",
        "business_type": "Boutique / Custom Designer",
        "city": "Hyderabad",
        "state": "Telangana",
        "hub_area": "Hyderabad",
        "diamond_focus": "Custom solitaires & diamond jewellery",
        "certifications": "Certified",
        "website": "https://solitairewaves.com/",
        "source_url": "https://solitairewaves.com/",
        "notes": "Direct WhatsApp custom solitaire inquiries",
        "phone": "+91 90003 31057",
        "whatsapp": "+91 90003 31057",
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
