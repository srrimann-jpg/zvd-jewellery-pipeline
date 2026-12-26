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
        "business_name": "GrownnDiva",
        "business_type": "Retailer / Showroom",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Andheri West",
        "diamond_focus": "Lab-grown diamond jewellery",
        "certifications": "IGI / Certified",
        "website": "https://grownndiva.com/",
        "source_url": "https://grownndiva.com/",
        "notes": "Live video calls & catalog via WhatsApp",
        "phone": "+91 98929 18995",
        "whatsapp": "+91 98929 18995",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "LabBrilliance",
        "business_type": "Retailer / Studio",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Bandra Kurla Complex (BKC)",
        "diamond_focus": "Custom lab-grown diamond jewellery",
        "certifications": "IGI / Certified",
        "website": "https://labbrilliance.in/",
        "source_url": "https://labbrilliance.in/",
        "notes": "WhatsApp custom designs & appointments",
        "phone": "+91 77102 22018",
        "whatsapp": "+91 77102 22018",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Chaitra Fine Jewels",
        "business_type": "Retailer / Brand",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Mumbai",
        "diamond_focus": "IGI-certified lab-grown diamond jewellery",
        "certifications": "IGI",
        "website": "https://chaitra.co/",
        "source_url": "https://chaitra.co/",
        "notes": "WhatsApp consultation line",
        "phone": "+91 90199 21267",
        "whatsapp": "+91 90199 21267",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Lavish Lab-Grown Diamond",
        "business_type": "Wholesaler / B2B",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Mumbai",
        "diamond_focus": "B2B wholesale lab-grown diamonds",
        "certifications": "IGI / GIA",
        "website": "https://lavishlabgrowndiamond.com/",
        "source_url": "https://lavishlabgrowndiamond.com/",
        "notes": "WhatsApp bulk sourcing line",
        "phone": "+91 94848 41948",
        "whatsapp": "+91 94848 41948",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Taare Sitare Jewelworld",
        "business_type": "Retailer / Wholesaler",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Zaveri Bazaar",
        "diamond_focus": "Lab-grown diamond jewellery",
        "certifications": "IGI / Certified",
        "website": "https://labgrown-diamond-jewelry.com/",
        "source_url": "https://labgrown-diamond-jewelry.com/",
        "notes": "WhatsApp appointments & design inquiries",
        "phone": "+91 90222 23999",
        "whatsapp": "+91 90222 23999",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Suvarna HRIM Gems",
        "business_type": "Manufacturer / Exporter",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Surat Diamond Bourse, Khajod",
        "diamond_focus": "Precision-cut diamonds & custom jewellery",
        "certifications": "IGI / GIA",
        "website": "https://suvarnahrim.com/",
        "source_url": "https://suvarnahrim.com/",
        "notes": "Official WhatsApp B2B line",
        "phone": "+91 88842 20041",
        "whatsapp": "+91 88842 20041",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Sahyog Diamond",
        "business_type": "Manufacturer / Wholesaler",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Varachha",
        "diamond_focus": "Wholesale diamond manufacturing",
        "certifications": "Certified",
        "website": "https://sahyogdiamond.com/",
        "source_url": "https://sahyogdiamond.com/",
        "notes": "Direct stock pricing via WhatsApp",
        "phone": "+91 98251 11592",
        "whatsapp": "+91 98251 11592",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Roy Diamond",
        "business_type": "Manufacturer / Exporter",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Sumul Dairy Road",
        "diamond_focus": "B2B diamonds & jewellery manufacturing",
        "certifications": "Certified",
        "website": "https://roydiam.com/",
        "source_url": "https://roydiam.com/",
        "notes": "Official WhatsApp B2B line",
        "phone": "+91 63524 55932",
        "whatsapp": "+91 63524 55932",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Caratbazaar",
        "business_type": "Retailer / Brand",
        "city": "Delhi/NCR",
        "state": "Delhi",
        "hub_area": "Rajouri Garden",
        "diamond_focus": "Lab-grown diamond rings, studs & custom jewellery",
        "certifications": "IGI / Certified",
        "website": "https://caratbazaar.in/",
        "source_url": "https://caratbazaar.in/",
        "notes": "WhatsApp/phone (+91 70115 41514 / +91 74287 56972)",
        "phone": "+91 70115 41514",
        "whatsapp": "+91 70115 41514",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Aadyaa Jewels",
        "business_type": "Manufacturer / Brand",
        "city": "Delhi/NCR",
        "state": "Delhi",
        "hub_area": "Maharani Bagh",
        "diamond_focus": "Lab-grown diamond jewellery",
        "certifications": "IGI / Certified",
        "website": "https://aadyaajewels.com/",
        "source_url": "https://aadyaajewels.com/",
        "notes": "Official phone/WhatsApp contact",
        "phone": "+91 88226 64433",
        "whatsapp": "+91 88226 64433",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Inasha Diamonds",
        "business_type": "Retailer / Brand",
        "city": "Delhi/NCR",
        "state": "Delhi",
        "hub_area": "Karol Bagh / Gurugram",
        "diamond_focus": "Lab-grown diamond jewellery",
        "certifications": "IGI / Certified",
        "website": "https://inashadiamonds.com/",
        "source_url": "https://inashadiamonds.com/",
        "notes": "Official phone/WhatsApp contact",
        "phone": "+91 60035 57006",
        "whatsapp": "+91 60035 57006",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Ivana Jewels",
        "business_type": "Retailer / Regional Chain",
        "city": "Delhi/NCR",
        "state": "Delhi",
        "hub_area": "Pitampura / Lajpat Nagar",
        "diamond_focus": "Certified lab-grown diamond solitaires & jewellery",
        "certifications": "IGI / SGL",
        "website": "https://ivanajewels.com/",
        "source_url": "https://ivanajewels.com/",
        "notes": "WhatsApp/phone (+91 63549 14240 / +91 63582 35469)",
        "phone": "+91 63549 14240",
        "whatsapp": "+91 63549 14240",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Gem Factory India",
        "business_type": "Manufacturer / Exporter",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Johri Bazar",
        "diamond_focus": "Precious/semi-precious gemstones & custom jewellery",
        "certifications": "Certified",
        "website": "https://gemfactoryindia.com/",
        "source_url": "https://gemfactoryindia.com/",
        "notes": "Official WhatsApp contact",
        "phone": "+91 96361 00895",
        "whatsapp": "+91 96361 00895",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "StonesJewel",
        "business_type": "Retailer / Manufacturer",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Raja Park",
        "diamond_focus": "Fine jewellery, gemstones & diamonds",
        "certifications": "Certified",
        "website": "https://stonesjewel.com/",
        "source_url": "https://stonesjewel.com/",
        "notes": "Official WhatsApp contact",
        "phone": "+91 91192 91649",
        "whatsapp": "+91 91192 91649",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "True Diamond",
        "business_type": "Retailer / Brand",
        "city": "Hyderabad",
        "state": "Telangana",
        "hub_area": "Banjara Hills, Road No. 2",
        "diamond_focus": "Lab-grown diamond bridal wear & solitaires",
        "certifications": "IGI / GIA",
        "website": "https://truediamond.in/",
        "source_url": "https://truediamond.in/",
        "notes": "Official WhatsApp assistance",
        "phone": "+91 90760 09085",
        "whatsapp": "+91 90760 09085",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Ivana Jewels",
        "business_type": "Retailer / Regional Chain",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Kopa Mall & Amanora Mall",
        "diamond_focus": "IGI/SGL certified lab-grown diamonds",
        "certifications": "IGI / SGL",
        "website": "https://ivanajewels.com/",
        "source_url": "https://ivanajewels.com/",
        "notes": "Official WhatsApp/phone contact",
        "phone": "+91 63549 14240",
        "whatsapp": "+91 63549 14240",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Lucira Jewelry",
        "business_type": "Retailer / Showroom",
        "city": "Pune",
        "state": "Maharashtra",
        "hub_area": "Jangali Maharaj Road",
        "diamond_focus": "Lab-grown diamond jewellery & custom designs",
        "certifications": "IGI / Certified",
        "website": "https://lucirajewelry.com/",
        "source_url": "https://lucirajewelry.com/",
        "notes": "Official phone/WhatsApp contact",
        "phone": "+91 84336 67236",
        "whatsapp": "+91 84336 67236",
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
