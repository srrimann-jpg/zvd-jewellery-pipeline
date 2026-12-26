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
        "business_name": "RFM Corporation",
        "business_type": "Wholesaler / Diamond Merchant",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Bharat Diamond Bourse, BKC",
        "diamond_focus": "Polished diamonds",
        "certifications": "BDB Member",
        "website": "https://wa.me/919833922487",
        "source_url": "https://wa.me/919833922487",
        "notes": "Direct WhatsApp Business catalog (wa.me/919833922487)",
        "phone": "+91 98339 22487",
        "whatsapp": "+91 98339 22487",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Rare Diamondss",
        "business_type": "Manufacturer / Exporter",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Mumbai",
        "diamond_focus": "Lab-grown diamonds & jewellery",
        "certifications": "IGI / Certified",
        "website": "https://wa.me/919355799597",
        "source_url": "https://wa.me/919355799597",
        "notes": "Direct WhatsApp Business catalog (wa.me/919355799597)",
        "phone": "+91 93557 99597",
        "whatsapp": "+91 93557 99597",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "True Diamond",
        "business_type": "Retailer / Brand",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Kohinoor Square, Dadar West",
        "diamond_focus": "Natural & lab-grown diamond rings & solitaires",
        "certifications": "IGI / GIA",
        "website": "https://truediamond.in/",
        "source_url": "https://truediamond.in/",
        "notes": "Dadar West flagship with direct WhatsApp client assistance",
        "phone": "+91 90760 09085",
        "whatsapp": "+91 90760 09085",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Fashion Jewell",
        "business_type": "Retailer",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Mint Street, Sowcarpet",
        "diamond_focus": "Jewellery & fashion diamond-look collections",
        "certifications": "Varies by lot",
        "website": "https://wa.me/918778850663",
        "source_url": "https://wa.me/918778850663",
        "notes": "Direct WhatsApp Business catalog (wa.me/918778850663)",
        "phone": "+91 87788 50663",
        "whatsapp": "+91 87788 50663",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Lalitha Thanga Maaligai - LTM Jewellers",
        "business_type": "Retailer",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Karuneekar Street, Adambakkam",
        "diamond_focus": "Gold & diamond jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://wa.me/919841060134",
        "source_url": "https://wa.me/919841060134",
        "notes": "Direct WhatsApp Business catalog (wa.me/919841060134)",
        "phone": "+91 98410 60134",
        "whatsapp": "+91 98410 60134",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Trendy Fashion Wholesale Jewellery",
        "business_type": "Wholesaler / Boutique",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Chennai",
        "diamond_focus": "Wholesale fashion & diamond-style jewellery",
        "certifications": "Varies by lot",
        "website": "https://wa.me/918939162463",
        "source_url": "https://wa.me/918939162463",
        "notes": "Direct WhatsApp Business catalog (wa.me/918939162463)",
        "phone": "+91 89391 62463",
        "whatsapp": "+91 89391 62463",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "True Diamond",
        "business_type": "Retailer / Brand",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Phoenix Marketcity, Viman Nagar",
        "diamond_focus": "Lab-grown diamonds, engagement rings & solitaires",
        "certifications": "IGI / Certified",
        "website": "https://truediamond.in/",
        "source_url": "https://truediamond.in/",
        "notes": "Viman Nagar showroom with direct WhatsApp client assistance",
        "phone": "+91 90760 09085",
        "whatsapp": "+91 90760 09085",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "GMW - The Diamond Syndicate",
        "business_type": "Wholesaler / Diamond Syndicate",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Gera Imperium, Kharadi",
        "diamond_focus": "Diamonds & diamond jewellery",
        "certifications": "Certified",
        "website": "https://gmw.group/",
        "source_url": "https://gmw.group/",
        "notes": "Direct phone & WhatsApp contact listed on official website",
        "phone": "+91 95610 00340",
        "whatsapp": "+91 95610 00340",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Natures Diamond",
        "business_type": "Retailer / Studio",
        "city": "Kolkata",
        "state": "West Bengal",
        "hub_area": "Camac Street, Elgin",
        "diamond_focus": "Lab-grown & diamond jewellery",
        "certifications": "IGI / Certified",
        "website": "https://wa.me/919022622222",
        "source_url": "https://wa.me/919022622222",
        "notes": "Direct WhatsApp Business catalog (wa.me/919022622222)",
        "phone": "+91 90226 22222",
        "whatsapp": "+91 90226 22222",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Jiravala Global",
        "business_type": "Wholesaler",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Paldi",
        "diamond_focus": "Wholesale diamond & fine jewellery",
        "certifications": "Varies by lot",
        "website": "https://wa.me/919909966520",
        "source_url": "https://wa.me/919909966520",
        "notes": "Direct WhatsApp Business catalog (wa.me/919909966520)",
        "phone": "+91 99099 66520",
        "whatsapp": "+91 99099 66520",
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
