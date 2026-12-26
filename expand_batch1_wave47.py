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
        "business_name": "Ivana Jewels",
        "business_type": "Retailer / Regional Chain",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Sindhu Bhavan Road, Bodakdev",
        "diamond_focus": "Certified lab-grown diamond jewellery",
        "certifications": "IGI / SGL",
        "website": "https://ivanajewels.com/",
        "source_url": "https://ivanajewels.com/",
        "notes": "Official WhatsApp showroom line",
        "phone": "+91 63549 14240",
        "whatsapp": "+91 63549 14240",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Izora India",
        "business_type": "Retailer / Showroom",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "Ahmedabad",
        "diamond_focus": "Lab-grown diamond jewellery & custom designs",
        "certifications": "IGI / Certified",
        "website": "https://izoraindia.com/",
        "source_url": "https://izoraindia.com/",
        "notes": "Official phone/WhatsApp line",
        "phone": "+91 92655 37407",
        "whatsapp": "+91 92655 37407",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Ayaani Diamonds",
        "business_type": "Retailer / Brand",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "CG Road",
        "diamond_focus": "Lab-grown diamond jewellery",
        "certifications": "IGI / Certified",
        "website": "https://ayaani.in/",
        "source_url": "https://ayaani.in/",
        "notes": "Official phone/WhatsApp line",
        "phone": "+91 98240 00747",
        "whatsapp": "+91 98240 00747",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "ABD Diamonds Pvt. Ltd.",
        "business_type": "Manufacturer / B2B",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "hub_area": "GIDC, Vatva",
        "diamond_focus": "Lab-grown diamonds manufacturing",
        "certifications": "IGI / Certified",
        "website": "https://vatvaassociation.org/",
        "source_url": "https://vatvaassociation.org/",
        "notes": "Phone/WhatsApp (+91 97253 77763 / +91 70165 80812)",
        "phone": "+91 97253 77763",
        "whatsapp": "+91 97253 77763",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Glora Diamonds",
        "business_type": "Retailer / Showroom",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "T. Nagar",
        "diamond_focus": "Lab-grown diamond rings & jewellery",
        "certifications": "IGI / Certified",
        "website": "https://gloradiamonds.com/",
        "source_url": "https://gloradiamonds.com/",
        "notes": "Official WhatsApp/call line",
        "phone": "+91 94450 79085",
        "whatsapp": "+91 94450 79085",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Avira Diamonds",
        "business_type": "Retailer / Custom Studio",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "hub_area": "T. Nagar",
        "diamond_focus": "Certified lab-grown diamond custom jewellery",
        "certifications": "IGI / BIS Hallmark",
        "website": "https://aviradiamonds.com/",
        "source_url": "https://aviradiamonds.com/",
        "notes": "Official WhatsApp/call line",
        "phone": "+91 90030 62229",
        "whatsapp": "+91 90030 62229",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Reia Diamonds",
        "business_type": "Retailer / Brand",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "Bengaluru",
        "diamond_focus": "Lab-grown diamond jewellery",
        "certifications": "IGI / Certified",
        "website": "https://reia.diamonds/",
        "source_url": "https://reia.diamonds/",
        "notes": "WhatsApp consultation & appointments",
        "phone": "+91 63605 80124",
        "whatsapp": "+91 63605 80124",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Onya Diamonds",
        "business_type": "Retailer / Brand",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "Bengaluru",
        "diamond_focus": "Lab-grown diamond jewellery",
        "certifications": "IGI / Certified",
        "website": "https://onyadiamonds.com/",
        "source_url": "https://onyadiamonds.com/",
        "notes": "WhatsApp support & store visits",
        "phone": "+91 91872 14583",
        "whatsapp": "+91 91872 14583",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Maanorah",
        "business_type": "Retailer / Studio",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "Bengaluru",
        "diamond_focus": "Lab-grown diamond jewellery",
        "certifications": "IGI / Certified",
        "website": "https://maanorah.com/",
        "source_url": "https://maanorah.com/",
        "notes": "WhatsApp studio visit scheduling",
        "phone": "+91 91480 19944",
        "whatsapp": "+91 91480 19944",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Arihant Lab Diamond",
        "business_type": "Manufacturer / Wholesaler",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Mahidharpura",
        "diamond_focus": "Loose lab-grown diamonds, parcels & melee",
        "certifications": "IGI",
        "website": "https://arihantlabdiamond.com/",
        "source_url": "https://arihantlabdiamond.com/",
        "notes": "Official WhatsApp/phone line",
        "phone": "+91 99987 75268",
        "whatsapp": "+91 99987 75268",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Mbees Diamond Jewels",
        "business_type": "Manufacturer",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Varachha Road",
        "diamond_focus": "CVD lab-grown diamond jewellery",
        "certifications": "IGI / Certified",
        "website": "https://mbeesjewels.com/",
        "source_url": "https://mbeesjewels.com/",
        "notes": "Official WhatsApp/phone line",
        "phone": "+91 63519 14099",
        "whatsapp": "+91 63519 14099",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Sonani Jewels",
        "business_type": "Manufacturer / Brand",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Ichchapor",
        "diamond_focus": "Lab-grown diamond jewellery & custom designs",
        "certifications": "IGI / Certified",
        "website": "https://sonanijewels.com/",
        "source_url": "https://sonanijewels.com/",
        "notes": "Official WhatsApp/phone line",
        "phone": "+91 99090 03578",
        "whatsapp": "+91 99090 03578",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Nishal Gems",
        "business_type": "Manufacturer / Wholesaler",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Mahidharpura",
        "diamond_focus": "Lab-grown diamond inventory",
        "certifications": "IGI / GIA",
        "website": "https://nishalgems.com/",
        "source_url": "https://nishalgems.com/",
        "notes": "COO Chintan Bhansali WhatsApp (+91 94288 72790)",
        "phone": "+91 94288 72790",
        "whatsapp": "+91 94288 72790",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Ivana Jewels",
        "business_type": "Retailer / Regional Chain",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Pacific Mall, Mansarovar",
        "diamond_focus": "IGI/SGL certified lab-grown diamond jewellery",
        "certifications": "IGI / SGL",
        "website": "https://ivanajewels.com/",
        "source_url": "https://ivanajewels.com/",
        "notes": "WhatsApp/call (+91 63549 14240 / +91 63583 28252)",
        "phone": "+91 63549 14240",
        "whatsapp": "+91 63549 14240",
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
