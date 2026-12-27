#!/usr/bin/env python3
"""
Serper Places Discovery Worker for Hostinger VPS.

Discovers new diamond & jewellery businesses across Batch 1 (10 major hubs)
and Batch 2 (10 regional hubs) using Serper Places API, deduplicates against
`data/india_diamond_jewellers_batch1.csv`, and tracks completed queries in
`data/state.db` so API credits are never wasted twice.

Requires in `.env`:
  SERPER_API_KEY=your_key_here
  MAX_QUERIES_PER_RUN=5
"""

import csv
import os
import sqlite3
import time
from datetime import datetime, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv

BASE = Path(__file__).resolve().parent
DATA_DIR = BASE / "data"
MASTER_CSV = DATA_DIR / "india_diamond_jewellers_batch1.csv"
DB_PATH = DATA_DIR / "state.db"
LOG_PATH = DATA_DIR / "discover.log"

COLUMNS = [
    "business_name", "business_type", "city", "state", "hub_area",
    "diamond_focus", "certifications", "website", "source_url",
    "notes", "phone", "whatsapp", "email", "date_verified",
]

CITIES = [
    # Batch 1
    ("Mumbai", "Maharashtra"),
    ("Surat", "Gujarat"),
    ("Delhi/NCR", "Delhi"),
    ("Jaipur", "Rajasthan"),
    ("Hyderabad", "Telangana"),
    ("Bengaluru", "Karnataka"),
    ("Chennai", "Tamil Nadu"),
    ("Kolkata", "West Bengal"),
    ("Ahmedabad", "Gujarat"),
    ("Pune", "Maharashtra"),
    # Batch 2
    ("Thrissur", "Kerala"),
    ("Coimbatore", "Tamil Nadu"),
    ("Rajkot", "Gujarat"),
    ("Indore", "Madhya Pradesh"),
    ("Lucknow", "Uttar Pradesh"),
    ("Chandigarh", "Chandigarh"),
    ("Nagpur", "Maharashtra"),
    ("Kochi", "Kerala"),
    ("Vijayawada", "Andhra Pradesh"),
    ("Visakhapatnam", "Andhra Pradesh"),
    # Batch 3 — South India
    ("Kozhikode", "Kerala"),
    ("Thiruvananthapuram", "Kerala"),
    ("Madurai", "Tamil Nadu"),
    ("Tiruchirappalli", "Tamil Nadu"),
    ("Salem", "Tamil Nadu"),
    ("Mysuru", "Karnataka"),
    ("Mangaluru", "Karnataka"),
    ("Hubballi", "Karnataka"),
    ("Warangal", "Telangana"),
    ("Guntur", "Andhra Pradesh"),
    ("Tirupati", "Andhra Pradesh"),
    ("Nellore", "Andhra Pradesh"),
    # Batch 3 — Maharashtra
    ("Nashik", "Maharashtra"),
    ("Thane", "Maharashtra"),
    ("Navi Mumbai", "Maharashtra"),
    ("Aurangabad", "Maharashtra"),
    ("Kolhapur", "Maharashtra"),
    ("Solapur", "Maharashtra"),
    ("Sangli", "Maharashtra"),
    ("Amravati", "Maharashtra"),
    # Batch 3 — West Bengal
    ("Howrah", "West Bengal"),
    ("Siliguri", "West Bengal"),
    ("Durgapur", "West Bengal"),
    ("Asansol", "West Bengal"),
    ("Bardhaman", "West Bengal"),
    # Batch 3 — Odisha
    ("Bhubaneswar", "Odisha"),
    ("Cuttack", "Odisha"),
    ("Rourkela", "Odisha"),
    ("Berhampur", "Odisha"),
    ("Sambalpur", "Odisha"),
    # Batch 4 — Karnataka
    ("Belagavi", "Karnataka"),
    ("Davanagere", "Karnataka"),
    ("Ballari", "Karnataka"),
    ("Shivamogga", "Karnataka"),
    ("Tumakuru", "Karnataka"),
    ("Udupi", "Karnataka"),
    ("Hassan", "Karnataka"),
    # Batch 4 — Andhra Pradesh
    ("Kurnool", "Andhra Pradesh"),
    ("Rajahmundry", "Andhra Pradesh"),
    ("Kakinada", "Andhra Pradesh"),
    ("Kadapa", "Andhra Pradesh"),
    ("Anantapur", "Andhra Pradesh"),
    ("Eluru", "Andhra Pradesh"),
    # Batch 4 — Telangana
    ("Nizamabad", "Telangana"),
    ("Karimnagar", "Telangana"),
    ("Khammam", "Telangana"),
    ("Mahbubnagar", "Telangana"),
    ("Nalgonda", "Telangana"),
    # Batch 5 — Gujarat & Rajasthan
    ("Vadodara", "Gujarat"),
    ("Bhavnagar", "Gujarat"),
    ("Jamnagar", "Gujarat"),
    ("Junagadh", "Gujarat"),
    ("Gandhinagar", "Gujarat"),
    ("Anand", "Gujarat"),
    ("Navsari", "Gujarat"),
    ("Jodhpur", "Rajasthan"),
    ("Udaipur", "Rajasthan"),
    ("Kota", "Rajasthan"),
    ("Ajmer", "Rajasthan"),
    ("Bikaner", "Rajasthan"),
    ("Bhilwara", "Rajasthan"),
    # Batch 5 — Madhya Pradesh & Chhattisgarh
    ("Bhopal", "Madhya Pradesh"),
    ("Jabalpur", "Madhya Pradesh"),
    ("Gwalior", "Madhya Pradesh"),
    ("Ujjain", "Madhya Pradesh"),
    ("Raipur", "Chhattisgarh"),
    ("Bilaspur", "Chhattisgarh"),
    # Batch 5 — Uttar Pradesh & Uttarakhand
    ("Kanpur", "Uttar Pradesh"),
    ("Agra", "Uttar Pradesh"),
    ("Varanasi", "Uttar Pradesh"),
    ("Prayagraj", "Uttar Pradesh"),
    ("Meerut", "Uttar Pradesh"),
    ("Ghaziabad", "Uttar Pradesh"),
    ("Noida", "Uttar Pradesh"),
    ("Bareilly", "Uttar Pradesh"),
    ("Gorakhpur", "Uttar Pradesh"),
    ("Dehradun", "Uttarakhand"),
    ("Haridwar", "Uttarakhand"),
    # Batch 5 — Punjab, Haryana, J&K, Himachal
    ("Ludhiana", "Punjab"),
    ("Amritsar", "Punjab"),
    ("Jalandhar", "Punjab"),
    ("Patiala", "Punjab"),
    ("Gurugram", "Haryana"),
    ("Faridabad", "Haryana"),
    ("Hisar", "Haryana"),
    ("Panipat", "Haryana"),
    ("Jammu", "Jammu and Kashmir"),
    ("Srinagar", "Jammu and Kashmir"),
    ("Shimla", "Himachal Pradesh"),
    # Batch 5 — East, North-East, Goa, UT
    ("Patna", "Bihar"),
    ("Muzaffarpur", "Bihar"),
    ("Ranchi", "Jharkhand"),
    ("Jamshedpur", "Jharkhand"),
    ("Guwahati", "Assam"),
    ("Agartala", "Tripura"),
    ("Panaji", "Goa"),
    ("Margao", "Goa"),
    ("Puducherry", "Puducherry"),
    # Batch 5 — Mega-Metro Jewellery District Splits
    ("Zaveri Bazaar Mumbai", "Maharashtra"),
    ("Bandra Mumbai", "Maharashtra"),
    ("Andheri Mumbai", "Maharashtra"),
    ("Borivali Mumbai", "Maharashtra"),
    ("BDB BKC Mumbai", "Maharashtra"),
    ("Karol Bagh Delhi", "Delhi"),
    ("Chandni Chowk Delhi", "Delhi"),
    ("South Extension Delhi", "Delhi"),
    ("Lajpat Nagar Delhi", "Delhi"),
    ("Varachha Surat", "Gujarat"),
    ("Mahidharpura Surat", "Gujarat"),
    ("Johari Bazaar Jaipur", "Rajasthan"),
    ("T Nagar Chennai", "Tamil Nadu"),
    ("Banjara Hills Hyderabad", "Telangana"),
    ("Jayanagar Bengaluru", "Karnataka"),
    ("Park Street Kolkata", "West Bengal"),
]

TERMS = [
    "diamond jewellers",
    "diamond merchant",
    "diamond wholesaler",
    "lab grown diamond",
    "bridal diamond jewellery",
    "solitaire diamond store",
    "gold diamond jewellery",
    "diamond jewellery manufacturer",
    "diamond exporter",
    "jewellery showroom",
    "polki jewellery",
    "kundan jewellery",
    "fine jewellery boutique",
    "loose diamonds dealer",
]


def log(msg: str) -> None:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def init_db() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS queries_done (
            query TEXT PRIMARY KEY,
            run_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def load_existing_keys() -> set:
    seen = set()
    if MASTER_CSV.exists():
        with MASTER_CSV.open("r", encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                seen.add((r.get("business_name", "").strip().lower(), r.get("city", "").strip().lower()))
    return seen


def main() -> None:
    load_dotenv(BASE / ".env")
    raw_keys = os.getenv("SERPER_API_KEYS", "").strip()
    if raw_keys:
        api_keys = [k.strip() for k in raw_keys.split(",") if k.strip()]
    else:
        single = os.getenv("SERPER_API_KEY", "").strip()
        api_keys = [single] if single else []

    if not api_keys:
        log("SERPER_API_KEYS / SERPER_API_KEY not set in .env; skipping discovery.")
        return

    key_idx = 0
    max_queries = int(os.getenv("MAX_QUERIES_PER_RUN", "5"))
    conn = init_db()
    done = {r[0] for r in conn.execute("SELECT query FROM queries_done").fetchall()}
    seen = load_existing_keys()

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    new_rows = []
    ran = 0
    exhausted = False

    for city, state in CITIES:
        for term in TERMS:
            for page in (1, 2, 3, 4, 5):
                if ran >= max_queries or exhausted:
                    break
                q = f"{term} {city}"
                qkey = f"{q}|p{page}"
                if qkey in done:
                    continue

                ran += 1
                places = None
                while key_idx < len(api_keys):
                    try:
                        resp = requests.post(
                            "https://google.serper.dev/places",
                            headers={"X-API-KEY": api_keys[key_idx], "Content-Type": "application/json"},
                            json={"q": q, "gl": "in", "hl": "en", "page": page},
                            timeout=20,
                        )
                        if resp.status_code == 200:
                            places = resp.json().get("places", [])
                            break
                        log(f"API key #{key_idx + 1} HTTP {resp.status_code} for '{qkey}': {resp.text[:120]}")
                        if resp.status_code in (400, 401, 402, 403, 429):
                            key_idx += 1
                            if key_idx < len(api_keys):
                                log(f"Switching to backup Serper API key #{key_idx + 1}")
                                continue
                            log("All Serper API keys exhausted.")
                            exhausted = True
                            break
                        break
                    except Exception as e:
                        log(f"Error on '{qkey}': {e}")
                        break

                if places is None:
                    continue

                added_here = 0
                for p in places:
                    name = (p.get("title") or "").strip()
                    if not name:
                        continue
                    key = (name.lower(), city.lower())
                    if key in seen:
                        continue
                    seen.add(key)
                    phone = (p.get("phoneNumber") or "").strip()
                    website = (p.get("website") or "").strip()
                    addr = (p.get("address") or "").strip()
                    cat = (p.get("category") or "Retailer").strip()
                    new_rows.append({
                        "business_name": name,
                        "business_type": cat,
                        "city": city,
                        "state": state,
                        "hub_area": addr[:80] if addr else city,
                        "diamond_focus": term.title(),
                        "certifications": "",
                        "website": website,
                        "source_url": f"https://www.google.com/maps?cid={p.get('cid', '')}" if p.get("cid") else "",
                        "notes": f"Discovered via Serper Places ({q}, p{page})",
                        "phone": phone,
                        "whatsapp": "",
                        "email": "",
                        "date_verified": today,
                    })
                    added_here += 1

                conn.execute(
                    "INSERT OR REPLACE INTO queries_done (query, run_at) VALUES (?, ?)",
                    (qkey, datetime.now(timezone.utc).isoformat()),
                )
                conn.commit()
                log(f"Query '{qkey}' -> {len(places)} places, {added_here} new")
                time.sleep(1.0)
            if ran >= max_queries:
                break
        if ran >= max_queries:
            break

    if new_rows:
        write_header = not MASTER_CSV.exists()
        with MASTER_CSV.open("a", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS)
            if write_header:
                w.writeheader()
            w.writerows(new_rows)
        log(f"Appended {len(new_rows)} new businesses to {MASTER_CSV.name}")
    else:
        log(f"No new businesses added (queries run: {ran}).")

    conn.close()


if __name__ == "__main__":
    main()
