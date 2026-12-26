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
        "business_name": "Shree Ambey Jewellers",
        "business_type": "Retailer",
        "city": "Kolkata",
        "state": "West Bengal",
        "hub_area": "Baguiati",
        "diamond_focus": "Diamond, HUID gold & silver jewellery",
        "certifications": "HUID Hallmarked",
        "website": "https://wa.me/919088814141",
        "source_url": "https://wa.me/919088814141",
        "notes": "Direct WhatsApp Business catalog (wa.me/919088814141)",
        "phone": "+91 90888 14141",
        "whatsapp": "+91 90888 14141",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "The Silver Era by Hira Panna Jewels",
        "business_type": "Retailer / Boutique",
        "city": "Kolkata",
        "state": "West Bengal",
        "hub_area": "Elgin",
        "diamond_focus": "Diamond-style silver & contemporary jewellery",
        "certifications": "925 Silver",
        "website": "https://wa.me/918910447751",
        "source_url": "https://wa.me/918910447751",
        "notes": "Direct WhatsApp Business catalog (wa.me/918910447751)",
        "phone": "+91 89104 47751",
        "whatsapp": "+91 89104 47751",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Sun Point Jewellers",
        "business_type": "Retailer / Specialist",
        "city": "Kolkata",
        "state": "West Bengal",
        "hub_area": "Barabazar / Zakaria Street",
        "diamond_focus": "Gemological, astrological gemstones & jewellery",
        "certifications": "Certified Gemstones",
        "website": "https://wa.me/919831261646",
        "source_url": "https://wa.me/919831261646",
        "notes": "Direct WhatsApp Business catalog (wa.me/919831261646)",
        "phone": "+91 98312 61646",
        "whatsapp": "+91 98312 61646",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Puja Jewellery",
        "business_type": "Wholesaler / Manufacturer",
        "city": "Kolkata",
        "state": "West Bengal",
        "hub_area": "Banstala Lane, Burrabazar",
        "diamond_focus": "Gold, silver & diamond collections",
        "certifications": "Varies by lot",
        "website": "https://wa.me/918100990001",
        "source_url": "https://wa.me/918100990001",
        "notes": "Direct WhatsApp Business catalog (wa.me/918100990001)",
        "phone": "+91 81009 90001",
        "whatsapp": "+91 81009 90001",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Maheera Jewels",
        "business_type": "Retailer / Custom Studio",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Pune",
        "diamond_focus": "Natural & lab-grown diamond jewellery",
        "certifications": "GIA / IGI",
        "website": "https://maheeradiamonds.com/",
        "source_url": "https://maheeradiamonds.com/",
        "notes": "Custom GIA/IGI natural & lab-grown diamond studio",
        "phone": "+91 96049 14520",
        "whatsapp": "+91 96049 14520",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Shree Swami Gems",
        "business_type": "Wholesaler / Retailer",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Narayan Peth",
        "diamond_focus": "Gemstones & diamond-related jewellery",
        "certifications": "Certified",
        "website": "https://wa.me/919519373553",
        "source_url": "https://wa.me/919519373553",
        "notes": "Direct WhatsApp Business catalog (wa.me/919519373553)",
        "phone": "+91 95193 73553",
        "whatsapp": "+91 95193 73553",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Gharenu",
        "business_type": "Retailer / Bespoke Studio",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Ambawadi",
        "diamond_focus": "Bespoke certified diamond jewellery",
        "certifications": "Certified Diamonds",
        "website": "https://wa.me/918238007003",
        "source_url": "https://wa.me/918238007003",
        "notes": "Direct WhatsApp Business catalog (wa.me/918238007003)",
        "phone": "+91 82380 07003",
        "whatsapp": "+91 82380 07003",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Amol Jewels",
        "business_type": "Retailer",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Krishna Nagar",
        "diamond_focus": "Certified gold, diamond & antique jewellery",
        "certifications": "Certified",
        "website": "https://wa.me/919898091916",
        "source_url": "https://wa.me/919898091916",
        "notes": "Established 1993; direct WhatsApp Business catalog (wa.me/919898091916)",
        "phone": "+91 98980 91916",
        "whatsapp": "+91 98980 91916",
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
