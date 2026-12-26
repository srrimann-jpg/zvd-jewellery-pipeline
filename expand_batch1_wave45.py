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
        "business_name": "EF-IF Natural Diamond Jewellery",
        "business_type": "Retailer / Specialist",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "T. Nagar",
        "diamond_focus": "DEF color IF-VVS1 natural diamond jewellery",
        "certifications": "IGI / GIA",
        "website": "https://efifdiamonds.com/",
        "source_url": "https://efifdiamonds.com/",
        "notes": "Direct phone & WhatsApp contact",
        "phone": "+91 91769 72821",
        "whatsapp": "+91 91769 72821",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Chennai Diamonds Boutique",
        "business_type": "Retailer / Boutique",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Chennai",
        "diamond_focus": "Traditional & modern diamond necklaces, rings & bangles",
        "certifications": "Certified Diamonds",
        "website": "https://chennaidiamonds.in/",
        "source_url": "https://chennaidiamonds.in/",
        "notes": "Direct phone & WhatsApp support",
        "phone": "+91 77889 93142",
        "whatsapp": "+91 77889 93142",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Shri Siddhi Jewellers",
        "business_type": "Retailer",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Pune",
        "diamond_focus": "Hallmarked gold, platinum & diamond jewellery",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://wa.me/919209256050",
        "source_url": "https://wa.me/919209256050",
        "notes": "Direct WhatsApp support (wa.me/919209256050)",
        "phone": "+91 92092 56050",
        "whatsapp": "+91 92092 56050",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Vajraratna Diamond & Jewellery",
        "business_type": "Wholesaler / Manufacturer",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Surat Diamond Bourse (SDB)",
        "diamond_focus": "Certified white, fancy & black diamonds",
        "certifications": "IGI / GIA",
        "website": "https://vajraratnadiamond.com/",
        "source_url": "https://vajraratnadiamond.com/",
        "notes": "Official WhatsApp trade line",
        "phone": "+91 75738 83382",
        "whatsapp": "+91 75738 83382",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Liora Diamond",
        "business_type": "Wholesaler / B2B",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Surat",
        "diamond_focus": "B2B loose diamonds",
        "certifications": "Certified",
        "website": "https://lioradiamond.com/",
        "source_url": "https://lioradiamond.com/",
        "notes": "Official WhatsApp B2B trade desk",
        "phone": "+91 63539 46761",
        "whatsapp": "+91 63539 46761",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Oswal Diamonds",
        "business_type": "Retailer / Bridal",
        "city": "Delhi/NCR",
        "state": "Delhi",
        "hub_area": "Karol Bagh",
        "diamond_focus": "Bridal & diamond jewellery",
        "certifications": "Certified",
        "website": "https://oswaldiamonds.com/",
        "source_url": "https://oswaldiamonds.com/",
        "notes": "Official WhatsApp contact line",
        "phone": "+91 98114 11063",
        "whatsapp": "+91 98114 11063",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Kala Johare",
        "business_type": "Retailer",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Malviya Nagar",
        "diamond_focus": "Fine jewellery & watches",
        "certifications": "Certified",
        "website": "https://wa.me/917357954644",
        "source_url": "https://wa.me/917357954644",
        "notes": "Direct WhatsApp Business catalog (wa.me/917357954644)",
        "phone": "+91 73579 54644",
        "whatsapp": "+91 73579 54644",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "MINA Jaipur",
        "business_type": "Retailer / Designer",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "JLN Road",
        "diamond_focus": "Handcrafted & designer jewellery",
        "certifications": "Certified",
        "website": "https://minajaipur.com/",
        "source_url": "https://minajaipur.com/",
        "notes": "Official WhatsApp contact line",
        "phone": "+91 97999 78953",
        "whatsapp": "+91 97999 78953",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Bhadrakrupa Jewellers",
        "business_type": "Retailer",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Ahmedabad",
        "diamond_focus": "Bridal & custom jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://wa.me/919033722198",
        "source_url": "https://wa.me/919033722198",
        "notes": "Direct WhatsApp Business catalog (wa.me/919033722198)",
        "phone": "+91 90337 22198",
        "whatsapp": "+91 90337 22198",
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
