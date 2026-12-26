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
        "business_name": "Labstone",
        "business_type": "Wholesaler / Manufacturer",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Mumbai",
        "diamond_focus": "Loose CVD/HPHT lab-grown diamonds",
        "certifications": "IGI / Certified",
        "website": "https://wa.me/918000058070",
        "source_url": "https://wa.me/918000058070",
        "notes": "Direct WhatsApp Business catalog (wa.me/918000058070)",
        "phone": "+91 80000 58070",
        "whatsapp": "+91 80000 58070",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Amaru Collections",
        "business_type": "Retailer / Boutique",
        "city": "Hyderabad",
        "state": "Telangana",
        "hub_area": "Pragathi Nagar",
        "diamond_focus": "Imitation & 1-gram gold jewellery",
        "certifications": "Varies by lot",
        "website": "https://wa.me/919701299266",
        "source_url": "https://wa.me/919701299266",
        "notes": "Direct WhatsApp orders (wa.me/919701299266)",
        "phone": "+91 97012 99266",
        "whatsapp": "+91 97012 99266",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Jatin Mor Jewels",
        "business_type": "Retailer / Designer",
        "city": "Hyderabad",
        "state": "Telangana",
        "hub_area": "Panjagutta Officers Colony",
        "diamond_focus": "Fine & diamond jewellery",
        "certifications": "Certified",
        "website": "https://wa.me/919100004949",
        "source_url": "https://wa.me/919100004949",
        "notes": "Direct WhatsApp Business catalog (wa.me/919100004949)",
        "phone": "+91 91000 04949",
        "whatsapp": "+91 91000 04949",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Sri Vishweshwara Gems and Jewellers",
        "business_type": "Retailer",
        "city": "Hyderabad",
        "state": "Telangana",
        "hub_area": "Himayatnagar",
        "diamond_focus": "Gemstones & diamond jewellery",
        "certifications": "Certified",
        "website": "https://wa.me/919966709787",
        "source_url": "https://wa.me/919966709787",
        "notes": "Direct WhatsApp Business catalog (wa.me/919966709787)",
        "phone": "+91 99667 09787",
        "whatsapp": "+91 99667 09787",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Mahakal CAD Cam & Casting",
        "business_type": "Manufacturer / Casting",
        "city": "Hyderabad",
        "state": "Telangana",
        "hub_area": "Ghansi Bazaar",
        "diamond_focus": "CAD/CAM & diamond jewellery casting",
        "certifications": "Varies by lot",
        "website": "https://wa.me/917893850297",
        "source_url": "https://wa.me/917893850297",
        "notes": "Direct WhatsApp Business catalog (wa.me/917893850297)",
        "phone": "+91 78938 50297",
        "whatsapp": "+91 78938 50297",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Sri Venkateshwara Jewellers",
        "business_type": "Retailer",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "Anchepet, Chickpet",
        "diamond_focus": "916 gold & diamond-related jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://wa.me/919844012788",
        "source_url": "https://wa.me/919844012788",
        "notes": "Direct WhatsApp Business catalog (wa.me/919844012788)",
        "phone": "+91 98440 12788",
        "whatsapp": "+91 98440 12788",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Suman Abharana",
        "business_type": "Retailer",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "Malleshwaram",
        "diamond_focus": "916 hallmark gold & bullion",
        "certifications": "BIS Hallmark",
        "website": "https://wa.me/919483150637",
        "source_url": "https://wa.me/919483150637",
        "notes": "Direct WhatsApp Business catalog (wa.me/919483150637)",
        "phone": "+91 94831 50637",
        "whatsapp": "+91 94831 50637",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "VishnuAura Enterprise",
        "business_type": "Retailer / Wholesaler",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "Bengaluru",
        "diamond_focus": "Temple jewellery & traditional earrings",
        "certifications": "Varies by lot",
        "website": "https://wa.me/918867727744",
        "source_url": "https://wa.me/918867727744",
        "notes": "Direct WhatsApp Business catalog (wa.me/918867727744)",
        "phone": "+91 88677 27744",
        "whatsapp": "+91 88677 27744",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Pragalbh Jewels",
        "business_type": "Wholesaler / Custom",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Mota Varachha",
        "diamond_focus": "Custom & wholesale diamond jewellery",
        "certifications": "Varies by lot",
        "website": "https://wa.me/919426978889",
        "source_url": "https://wa.me/919426978889",
        "notes": "Direct WhatsApp Business catalog (wa.me/919426978889)",
        "phone": "+91 94269 78889",
        "whatsapp": "+91 94269 78889",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Siaa Elegance",
        "business_type": "Wholesaler",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "SG Road",
        "diamond_focus": "Wholesale jewellery",
        "certifications": "Varies by lot",
        "website": "https://wa.me/917016020776",
        "source_url": "https://wa.me/917016020776",
        "notes": "Direct WhatsApp Business catalog (wa.me/917016020776)",
        "phone": "+91 70160 20776",
        "whatsapp": "+91 70160 20776",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "JD Maniya",
        "business_type": "Retailer",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Kapadra Rasna Road",
        "diamond_focus": "Fine gold & silver jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://wa.me/919714145664",
        "source_url": "https://wa.me/919714145664",
        "notes": "Direct WhatsApp Business catalog (wa.me/919714145664)",
        "phone": "+91 97141 45664",
        "whatsapp": "+91 97141 45664",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Zarna Jewels",
        "business_type": "Retailer / Custom Studio",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Varachha Road",
        "diamond_focus": "Custom design & diamond jewellery",
        "certifications": "Certified",
        "website": "https://zarnajewels.com/",
        "source_url": "https://zarnajewels.com/",
        "notes": "Direct WhatsApp line (wa.me/918733947879)",
        "phone": "+91 87339 47879",
        "whatsapp": "+91 87339 47879",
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
