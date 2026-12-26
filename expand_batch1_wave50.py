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
        "business_name": "Mohar Fine Jewellery",
        "business_type": "Studio / Retailer",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Juhu Scheme, Andheri West",
        "diamond_focus": "Heritage & contemporary fine diamond jewellery",
        "certifications": "Certified",
        "website": "https://moharjewels.com/",
        "source_url": "https://moharjewels.com/",
        "notes": "WhatsApp/call custom designs & try-at-home",
        "phone": "+91 77389 81403",
        "whatsapp": "+91 77389 81403",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Ekanta Fine Jewellery",
        "business_type": "Boutique / Retailer",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Marine Drive",
        "diamond_focus": "Fine diamond jewellery",
        "certifications": "Certified",
        "website": "https://ekantajewels.com/",
        "source_url": "https://ekantajewels.com/",
        "notes": "Official WhatsApp/phone line",
        "phone": "+91 70212 92899",
        "whatsapp": "+91 70212 92899",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "DiA Fine Jewellery",
        "business_type": "Luxury Boutique",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "The Taj Mahal Palace, Colaba",
        "diamond_focus": "High-end luxury diamond creations",
        "certifications": "GIA / Certified",
        "website": "https://diaprecious.com/",
        "source_url": "https://diaprecious.com/",
        "notes": "Official WhatsApp/phone appointments",
        "phone": "+91 90049 26432",
        "whatsapp": "+91 90049 26432",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Ehsa Fine Jewellery",
        "business_type": "Boutique / Retailer",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Vile Parle West",
        "diamond_focus": "Bespoke fine diamond jewellery",
        "certifications": "Certified",
        "website": "https://ehsafinejewellery.com/",
        "source_url": "https://ehsafinejewellery.com/",
        "notes": "Official WhatsApp contact",
        "phone": "+91 88502 02011",
        "whatsapp": "+91 88502 02011",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Kumud Fine Jewellery",
        "business_type": "Retailer / Studio",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Mogappair West",
        "diamond_focus": "Fine gemstone & diamond jewellery",
        "certifications": "Certified",
        "website": "https://kumudgemstones.com/",
        "source_url": "https://kumudgemstones.com/",
        "notes": "WhatsApp appointments",
        "phone": "+91 94450 55675",
        "whatsapp": "+91 94450 55675",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Santhosh Jewellery",
        "business_type": "Retailer",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Perambur",
        "diamond_focus": "Gold & diamond jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://santhoshjewellery.in/",
        "source_url": "https://santhoshjewellery.in/",
        "notes": "WhatsApp (+91 89391 62004 / +91 89391 61998)",
        "phone": "+91 89391 62004",
        "whatsapp": "+91 89391 62004",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Shaan Premium Jewellery",
        "business_type": "Retailer / Boutique",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Vepery",
        "diamond_focus": "18K rose gold & diamond pieces",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://shaanjewels.com/",
        "source_url": "https://shaanjewels.com/",
        "notes": "WhatsApp (+91 91691 60066 / +91 73738 98989)",
        "phone": "+91 91691 60066",
        "whatsapp": "+91 91691 60066",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Ravi Jewellery",
        "business_type": "Retailer",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "T. Nagar",
        "diamond_focus": "GIA-certified diamonds & fine gold",
        "certifications": "GIA / BIS Hallmark",
        "website": "https://ravijewellery.com/",
        "source_url": "https://ravijewellery.com/",
        "notes": "Official WhatsApp line",
        "phone": "+91 93828 33966",
        "whatsapp": "+91 93828 33966",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Jayaram Jewellers",
        "business_type": "Retailer",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "Alwarthirunagar",
        "diamond_focus": "Gold & diamond jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://jayaramjewellers.com/",
        "source_url": "https://jayaramjewellers.com/",
        "notes": "WhatsApp (+91 91691 66908 / +91 98408 14857)",
        "phone": "+91 91691 66908",
        "whatsapp": "+91 91691 66908",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Enishka (Shri Vardhman Ornaments Pvt. Ltd.)",
        "business_type": "Retailer / Heritage",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Super Mall, CG Road, Navrangpura",
        "diamond_focus": "BIS gold & IGI certified diamonds",
        "certifications": "IGI / BIS Hallmark",
        "website": "https://enishka.com/",
        "source_url": "https://enishka.com/",
        "notes": "Official WhatsApp line",
        "phone": "+91 90168 04918",
        "whatsapp": "+91 90168 04918",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Margi Jewels",
        "business_type": "Retailer / Studio",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "3rd Eye Three, CG Road, Navrangpura",
        "diamond_focus": "Fine gold & diamond-related jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://margijewels.com/",
        "source_url": "https://margijewels.com/",
        "notes": "Official WhatsApp line",
        "phone": "+91 74074 06500",
        "whatsapp": "+91 74074 06500",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Vinodbhai C Shah Jewellers and Co.",
        "business_type": "Retailer / Heritage",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Ratan Pole, Gandhi Road",
        "diamond_focus": "Traditional, bridal & fine diamond jewellery",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://vinodbhaijewellers.shop/",
        "source_url": "https://vinodbhaijewellers.shop/",
        "notes": "Official WhatsApp/phone line",
        "phone": "+91 81410 22087",
        "whatsapp": "+91 81410 22087",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "S. Indori Jewels",
        "business_type": "Retailer / Heritage",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Supermall, CG Road, Ellisbridge",
        "diamond_focus": "Hallmarked gold, diamond & solitaires",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://sindorijewels.com/",
        "source_url": "https://sindorijewels.com/",
        "notes": "Official WhatsApp/phone line",
        "phone": "+91 75748 64891",
        "whatsapp": "+91 75748 64891",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Gajanand Jewellers",
        "business_type": "Retailer / Custom",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Mumatpura Gam, SG Highway",
        "diamond_focus": "Natural/lab-grown diamonds & bridal sets",
        "certifications": "Certified",
        "website": "https://gajanandjewellersstore.com/",
        "source_url": "https://gajanandjewellersstore.com/",
        "notes": "Official WhatsApp/phone line",
        "phone": "+91 97248 24390",
        "whatsapp": "+91 97248 24390",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "IRAA by MPJ Jewellers",
        "business_type": "Retailer / Luxury",
        "city": "Kolkata",
        "state": "West Bengal",
        "hub_area": "Leela Roy Sarani",
        "diamond_focus": "Fine & high jewellery, precious stones",
        "certifications": "Certified",
        "website": "https://iraabympj.com/",
        "source_url": "https://iraabympj.com/",
        "notes": "Official WhatsApp helpline",
        "phone": "+91 62923 21232",
        "whatsapp": "+91 62923 21232",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "TEDORA Luxury Fine Jewellery",
        "business_type": "Retailer / Luxury",
        "city": "Kolkata",
        "state": "West Bengal",
        "hub_area": "Kolkata",
        "diamond_focus": "Luxury fine jewellery",
        "certifications": "Certified",
        "website": "https://tedorajewel.in/",
        "source_url": "https://tedorajewel.in/",
        "notes": "Live catalogue sharing via WhatsApp",
        "phone": "+91 86210 24762",
        "whatsapp": "+91 86210 24762",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Jewelbox",
        "business_type": "Retailer / Brand",
        "city": "Kolkata",
        "state": "West Bengal",
        "hub_area": "South City Mall & Gariahat",
        "diamond_focus": "Certified lab-grown diamond fine jewellery",
        "certifications": "IGI / Certified",
        "website": "https://jewelbox.co.in/",
        "source_url": "https://jewelbox.co.in/",
        "notes": "Official store WhatsApp/contact",
        "phone": "+91 89813 93030",
        "whatsapp": "+91 89813 93030",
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
