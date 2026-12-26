import csv
from pathlib import Path

BASE = Path(r"d:\Antigravity - ZVD\brain\india-diamond-jewellers")
BATCH2_CSV = BASE / "india_diamond_jewellers_batch2.csv"

COLUMNS = [
    "business_name", "business_type", "city", "state", "hub_area",
    "diamond_focus", "certifications", "website", "source_url",
    "notes", "phone", "whatsapp", "date_verified",
]

RECORDS = [
    # Thrissur
    ("Elista Gold & Diamonds", "Retailer", "Thrissur", "Kerala", "Pallikkulam Road", "Gold & diamond jewellery", "BIS Hallmark", "https://elistagoldanddiamonds.com/", "https://elistagoldanddiamonds.com/", "WhatsApp/contact line", "+91 79091 44040", "+91 79091 44040", "2026-12-26"),
    ("Sunny Diamonds", "Retailer / Regional Chain", "Thrissur", "Kerala", "MG Road", "Certified diamond jewellery", "IGI / GIA", "https://sunnydiamonds.com/", "https://sunnydiamonds.com/", "Official WhatsApp line", "+91 99956 86733", "+91 99956 86733", "2026-12-26"),
    ("Swarnamukhi Gold and Diamonds", "Retailer", "Thrissur", "Kerala", "Kuruppam Road", "Gold & diamond jewellery", "BIS Hallmark", "https://swarnamukhi.co.in/", "https://swarnamukhi.co.in/", "Official WhatsApp line", "+91 75940 37134", "+91 75940 37134", "2026-12-26"),
    ("Kavitha Gold & Diamonds", "Retailer / Corporate", "Thrissur", "Kerala", "Punkunnam", "Gold & diamond jewellery", "BIS Hallmark", "https://kavitha.gold/", "https://kavitha.gold/", "Customer care WhatsApp", "+91 94460 50000", "+91 94460 50000", "2026-12-26"),
    # Coimbatore
    ("Tattvva Diamonds", "Retailer / Boutique", "Coimbatore", "Tamil Nadu", "R.S. Puram", "Natural diamond & bridal jewellery", "Certified Diamonds", "https://tattvvadiamonds.com/", "https://tattvvadiamonds.com/", "Official WhatsApp/phone line", "+91 95909 36673", "+91 95909 36673", "2026-12-26"),
    ("Only Diamonds", "Retailer / Specialist", "Coimbatore", "Tamil Nadu", "R.S. Puram", "Exclusive diamond jewellery & solitaires", "Certified Diamonds", "https://onlydiamonds.in/", "https://onlydiamonds.in/", "Official WhatsApp/phone line", "+91 97861 23450", "+91 97861 23450", "2026-12-26"),
    ("DAR Jewellery", "Retailer", "Coimbatore", "Tamil Nadu", "Town Hall", "Diamond & gold jewellery", "BIS Hallmark", "https://darjewellery.com/", "https://darjewellery.com/", "Official WhatsApp line", "+91 99524 33386", "+91 99524 33386", "2026-12-26"),
    # Rajkot
    ("Radhe Imitation", "Wholesaler / Retailer", "Rajkot", "Gujarat", "Mavdi", "1-gram gold & diamond-style jewellery", "Varies by lot", "https://radheimitation.in/", "https://radheimitation.in/", "Official WhatsApp/phone line", "+91 84017 81791", "+91 84017 81791", "2026-12-26"),
    ("R.P. Ornaments", "Wholesaler", "Rajkot", "Gujarat", "Soni Bazar", "Wholesale gold & diamond ornaments", "Varies by lot", "https://rpornaments.com/", "https://rpornaments.com/", "Trade enquiry WhatsApp", "+91 98255 10062", "+91 98255 10062", "2026-12-26"),
    ("Rushiraj Gold", "Manufacturer / Wholesaler", "Rajkot", "Gujarat", "Bhimjibhai Street", "Wholesale ornaments & jewellery", "BIS Hallmark", "https://wa.me/918999901111", "https://wa.me/918999901111", "Direct WhatsApp Business catalog", "+91 89999 01111", "+91 89999 01111", "2026-12-26"),
    ("Vikings Jewellery", "Wholesaler", "Rajkot", "Gujarat", "Rajkot", "Wholesale fashion jewellery", "Varies by lot", "https://vikingsjewellery.com/", "https://vikingsjewellery.com/", "Official WhatsApp/phone line", "+91 72848 81293", "+91 72848 81293", "2026-12-26"),
    # Indore
    ("Rachna Diamonds Bespoke Fine Jewelry", "Bespoke Studio / Retailer", "Indore", "Madhya Pradesh", "Indore", "IGI diamonds, GIA solitaires & HUID gold", "IGI / GIA / HUID", "https://wa.me/919827799993", "https://wa.me/919827799993", "Direct WhatsApp Business catalog", "+91 98277 99993", "+91 98277 99993", "2026-12-26"),
    # Lucknow
    ("New Lucknow Jewellers", "Retailer", "Lucknow", "Uttar Pradesh", "Sector-G, Jankipuram", "HUID gold, silver & diamond jewellery", "HUID / BIS Hallmark", "https://lucknowjewellers.in/", "https://lucknowjewellers.in/", "WhatsApp/mobile (+91 90445 84471 / +91 63877 99199)", "+91 90445 84471", "+91 90445 84471", "2026-12-26"),
    ("MLJ (Munna Lal Jewellers LLP)", "Retailer / Heritage", "Lucknow", "Uttar Pradesh", "Vibhuti Khand, Gomti Nagar", "Certified gemstones, gold & diamond jewellery", "Certified", "https://wa.me/919559933333", "https://wa.me/919559933333", "Established 1975; direct WhatsApp", "+91 95599 33333", "+91 95599 33333", "2026-12-26"),
    # Chandigarh
    ("Perfect Diamonds", "Retailer / Custom", "Chandigarh", "Chandigarh", "Sector 35C", "Diamond, Kundan, Polki & BIS gold", "BIS Hallmark / Certified", "https://perfectdiamonds.in/", "https://perfectdiamonds.in/", "Official WhatsApp/contact line", "+91 98766 96775", "+91 98766 96775", "2026-12-26"),
    ("Aupulent Jewellery", "Retailer / Brand", "Chandigarh", "Chandigarh", "Sector 35C", "Lab-grown diamond jewellery", "IGI / Certified", "https://wa.me/918847450237", "https://wa.me/918847450237", "Direct WhatsApp Business catalog", "+91 88474 50237", "+91 88474 50237", "2026-12-26"),
    ("Subhash Jewellers", "Retailer", "Chandigarh", "Chandigarh", "Sector 8B", "Fine jewellery & watches", "Certified", "https://wa.me/917347636575", "https://wa.me/917347636575", "Direct WhatsApp Business catalog", "+91 73476 36575", "+91 73476 36575", "2026-12-26"),
    # Nagpur
    ("Gems For Everyone / Kundan Jewellers", "Retailer / Wholesaler", "Nagpur", "Maharashtra", "New Itwari Road, Sarafa Bazar", "Natural & lab-grown diamonds", "GIA / IGI", "https://gemsforeveryone.com/", "https://gemsforeveryone.com/", "Official WhatsApp line", "+91 82755 55507", "+91 82755 55507", "2026-12-26"),
    ("ZIA Jewellery", "Retailer / Brand", "Nagpur", "Maharashtra", "Pratap Nagar Main Road", "Lab-grown diamonds in gold & 925 silver", "IGI / 925 Silver", "https://ziajewellery.co.in/", "https://ziajewellery.co.in/", "Sister brand of Londe Jewellers", "+91 93220 16367", "+91 93220 16367", "2026-12-26"),
    ("Londe Jewellers", "Retailer / Regional Chain", "Nagpur", "Maharashtra", "Sitabuldi / Gokulpeth / Manish Nagar", "Certified diamonds, gold & silver", "BIS Hallmark / Certified", "https://londejewellers.com/", "https://londejewellers.com/", "Sitabuldi store WhatsApp/phone", "+91 86987 35916", "+91 86987 35916", "2026-12-26"),
    # Kochi
    ("Joyalukkas", "Retailer / Chain", "Kochi", "Kerala", "M.G. Road", "Certified diamond & gold jewellery", "BIS Hallmark / Certified", "https://joyalukkas.in/", "https://joyalukkas.in/", "Kochi store contact", "+91 94465 10007", "+91 94465 10007", "2026-12-26"),
    # Vijayawada
    ("Vaibhav Jewellers", "Retailer / Regional Chain", "Vijayawada", "Andhra Pradesh", "Vijayawada", "Certified diamond & gold jewellery", "BIS Hallmark / Certified", "https://vaibhavjewellers.com/", "https://vaibhavjewellers.com/", "Live shopping WhatsApp line", "+91 91774 03000", "+91 91774 03000", "2026-12-26"),
    # Visakhapatnam
    ("Vaibhav Jewellers", "Retailer / HQ", "Visakhapatnam", "Andhra Pradesh", "Visakhapatnam", "22K gold, diamond, antique & polki jewellery", "BIS Hallmark / Certified", "https://vaibhavjewellers.com/", "https://vaibhavjewellers.com/", "HQ live video shopping WhatsApp", "+91 91774 03000", "+91 91774 03000", "2026-12-26"),
]

with BATCH2_CSV.open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(COLUMNS)
    w.writerows(RECORDS)

print(f"Seeded {len(RECORDS)} WhatsApp-verified Batch 2 records to {BATCH2_CSV}")
