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
        "business_name": "Tinch Jewels",
        "business_type": "Custom Studio / Retailer",
        "city": "Mumbai",
        "state": "Maharashtra",
        "hub_area": "Borivali West",
        "diamond_focus": "Bespoke natural & lab-grown diamond jewellery",
        "certifications": "IGI / GIA",
        "website": "https://tinchjewels.com/",
        "source_url": "https://tinchjewels.com/",
        "notes": "Direct WhatsApp design quotes & orders",
        "phone": "+91 77188 29472",
        "whatsapp": "+91 77188 29472",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Surati Jewellery Factory",
        "business_type": "Manufacturer / B2B",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Vesu",
        "diamond_focus": "Custom designs & B2B diamond jewellery manufacturing",
        "certifications": "Certified",
        "website": "https://sjfjewels.com/",
        "source_url": "https://sjfjewels.com/",
        "notes": "Official WhatsApp B2B line",
        "phone": "+91 78378 34781",
        "whatsapp": "+91 78378 34781",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Ruchita Diamonds / Exports",
        "business_type": "Manufacturer / Exporter",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Surat",
        "diamond_focus": "Loose diamonds, melee & custom fine jewellery",
        "certifications": "GIA / IGI",
        "website": "https://myruchita.com/",
        "source_url": "https://myruchita.com/",
        "notes": "Official WhatsApp contact line",
        "phone": "+91 88664 16410",
        "whatsapp": "+91 88664 16410",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Sheladiya Diamond",
        "business_type": "Manufacturer / Wholesaler",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Varachha Road",
        "diamond_focus": "CVD lab-grown loose diamonds & handcrafted jewellery",
        "certifications": "IGI / Certified",
        "website": "https://sheladiyadiamond.com/",
        "source_url": "https://sheladiyadiamond.com/",
        "notes": "Trade & B2B WhatsApp line",
        "phone": "+91 98251 65050",
        "whatsapp": "+91 98251 65050",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "R. Sutariya Exports",
        "business_type": "Manufacturer / Exporter",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Varachha",
        "diamond_focus": "HPHT & CVD lab-grown diamond manufacturer",
        "certifications": "IGI / Certified",
        "website": "https://rsutariyaexports.com/",
        "source_url": "https://rsutariyaexports.com/",
        "notes": "Official WhatsApp contact line",
        "phone": "+91 98985 07686",
        "whatsapp": "+91 98985 07686",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Caratline Diamond",
        "business_type": "Wholesaler / Manufacturer",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Varachha Road",
        "diamond_focus": "Wholesale lab-grown diamonds & jewellery",
        "certifications": "IGI / Certified",
        "website": "https://caratlinediamond.in/",
        "source_url": "https://caratlinediamond.in/",
        "notes": "Official WhatsApp support line",
        "phone": "+91 76005 89004",
        "whatsapp": "+91 76005 89004",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Vibhini Atelier",
        "business_type": "Manufacturer / Private Label",
        "city": "Surat",
        "state": "Gujarat",
        "hub_area": "Katargam",
        "diamond_focus": "Made-to-order diamond jewellery & private labeling",
        "certifications": "Certified",
        "website": "https://vibhini.com/",
        "source_url": "https://vibhini.com/",
        "notes": "Trade & wholesale WhatsApp: +91 84607 61366",
        "phone": "+91 70434 07831",
        "whatsapp": "+91 70434 07831",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "DiamondSutra",
        "business_type": "Retailer / Brand",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "Johri Bazaar",
        "diamond_focus": "Daily wear gold & diamond jewellery",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://diamondsutra.in/",
        "source_url": "https://diamondsutra.in/",
        "notes": "Official WhatsApp contact line",
        "phone": "+91 97999 97528",
        "whatsapp": "+91 97999 97528",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Jaipur Jewellery House",
        "business_type": "Retailer / Boutique",
        "city": "Jaipur",
        "state": "Rajasthan",
        "hub_area": "C-Scheme",
        "diamond_focus": "Fine & diamond jewellery",
        "certifications": "Certified",
        "website": "https://jaipurjewelryshop.com/",
        "source_url": "https://jaipurjewelryshop.com/",
        "notes": "Official WhatsApp/phone contact",
        "phone": "+91 99284 77888",
        "whatsapp": "+91 99284 77888",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Vaibhav Jewellers",
        "business_type": "Retailer / Regional Chain",
        "city": "Hyderabad",
        "state": "Telangana",
        "hub_area": "Multiple Showrooms",
        "diamond_focus": "Gold & diamond jewellery",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://vaibhavjewellers.com/",
        "source_url": "https://vaibhavjewellers.com/",
        "notes": "Official WhatsApp line",
        "phone": "+91 91774 03000",
        "whatsapp": "+91 91774 03000",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "C. Krishniah Chetty Group of Jewellers (CKC)",
        "business_type": "Retailer / Heritage Chain",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "Main Guard Cross Road & branches",
        "diamond_focus": "Heritage fine gold & diamond jewellery",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://ckcjewellers.com/",
        "source_url": "https://ckcjewellers.com/",
        "notes": "Official WhatsApp support line",
        "phone": "+91 97400 18415",
        "whatsapp": "+91 97400 18415",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "True Diamond",
        "business_type": "Retailer / Brand",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "Indiranagar",
        "diamond_focus": "Solitaires & natural/lab-grown diamond jewellery",
        "certifications": "IGI / GIA",
        "website": "https://truediamond.in/",
        "source_url": "https://truediamond.in/",
        "notes": "Direct WhatsApp assistance",
        "phone": "+91 90760 09085",
        "whatsapp": "+91 90760 09085",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Vignesh Jewel Empire",
        "business_type": "Retailer",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "JP Nagar",
        "diamond_focus": "Gold, diamond & 18KT bridal jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://vigneshjewelempire.com/",
        "source_url": "https://vigneshjewelempire.com/",
        "notes": "Direct call & WhatsApp line",
        "phone": "+91 77952 00250",
        "whatsapp": "+91 77952 00250",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Simha Jewellers",
        "business_type": "Retailer",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "Basaveshwar Nagar",
        "diamond_focus": "Diamond earwear, necklaces, rings & certified gold",
        "certifications": "BIS Hallmark / Certified",
        "website": "https://simhajewellers.com/",
        "source_url": "https://simhajewellers.com/",
        "notes": "WhatsApp-only contact line",
        "phone": "+91 98860 68585",
        "whatsapp": "+91 98860 68585",
        "date_verified": "2026-12-26",
    },
    {
        "business_name": "Sunrise Gold & Diamonds",
        "business_type": "Retailer",
        "city": "Bengaluru",
        "state": "Karnataka",
        "hub_area": "Malleshwaram",
        "diamond_focus": "916 gold & diamond jewellery",
        "certifications": "BIS Hallmark",
        "website": "https://sunrisegoldanddiamonds.com/",
        "source_url": "https://sunrisegoldanddiamonds.com/",
        "notes": "Official WhatsApp numbers (+91 98450 23200 / +91 88844 42334)",
        "phone": "+91 98450 23200",
        "whatsapp": "+91 98450 23200",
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
