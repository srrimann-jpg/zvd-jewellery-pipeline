#!/usr/bin/env python3
"""
Optional sync script for Hostinger VPS.
Pushes `data/india_diamond_jewellers_batch1.csv` to Google Sheets using RAW mode
(so `+91` phone/WhatsApp values never trigger formula parse errors).

Requires in `.env`:
  GOOGLE_SHEET_ID=18uUZ3E1XI_p6k95KHH16k453v0B0xnymw4PF_bbRIek
  GOOGLE_SERVICE_ACCOUNT_JSON=/opt/zvd-jewellers/service-account.json
"""

import csv
import os
from pathlib import Path
from dotenv import load_dotenv

BASE = Path(__file__).resolve().parent
MASTER_CSV = BASE / "data" / "india_diamond_jewellers_batch1.csv"


def main() -> None:
    load_dotenv(BASE / ".env")
    sheet_id = os.getenv("GOOGLE_SHEET_ID", "").strip()
    sa_path = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON", "").strip()

    if not sheet_id or not sa_path or not Path(sa_path).exists():
        print("Google Sheets sync skipped (set GOOGLE_SHEET_ID and GOOGLE_SERVICE_ACCOUNT_JSON in .env).")
        return

    import gspread
    from google.oauth2.service_account import Credentials

    scopes = ["https://www.googleapis.com/auth/spreadsheets"]
    creds = Credentials.from_service_account_file(sa_path, scopes=scopes)
    gc = gspread.authorize(creds)
    sh = gc.open_by_key(sheet_id)
    ws = sh.worksheet("Master Database")

    with MASTER_CSV.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))

    ws.clear()
    ws.update(range_name=f"A1:M{len(rows)}", values=rows, value_input_option="RAW")
    print(f"Synced {len(rows)} rows to Google Sheets (RAW mode).")


if __name__ == "__main__":
    main()
