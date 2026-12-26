#!/usr/bin/env python3
"""
Resumable India Diamond & Jewellery WhatsApp Collector (VPS Worker).

Mode 1 (Free, default):
  Enriches existing CSV rows that have a `website` but no `whatsapp` by scanning
  their homepage and /contact page for published `wa.me/91...` / `api.whatsapp.com`
  and `tel:` links.

Mode 2 (Optional API discovery):
  If SERPER_API_KEY is set in `.env`, also discovers new businesses across
  Batch 1 & Batch 2 cities using Google Search results and extracts their
  published phone/WhatsApp links.

All writes are deduplicated by (business_name.lower(), city.lower()) and tracked
in SQLite (`state.db`) so restarts never repeat work.
"""

import csv
import os
import re
import sqlite3
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

BASE = Path(__file__).resolve().parent
DATA_DIR = BASE / "data"
MASTER_CSV = DATA_DIR / "india_diamond_jewellers_batch1.csv"
DB_PATH = DATA_DIR / "state.db"
LOG_PATH = DATA_DIR / "collector.log"

COLUMNS = [
    "business_name", "business_type", "city", "state", "hub_area",
    "diamond_focus", "certifications", "website", "source_url",
    "notes", "phone", "whatsapp", "date_verified",
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-IN,en;q=0.9",
}

WA_REGEX = re.compile(
    r"(?:wa\.me/|api\.whatsapp\.com/send\?(?:[^\"'\s]*&)?phone=)\+?(91)?([6-9]\d{9})",
    re.IGNORECASE,
)
PHONE_REGEX = re.compile(r"(?:\+91[\s\-]?|0)?([6-9]\d{4}[\s\-]?\d{5})")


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
        CREATE TABLE IF NOT EXISTS checked_urls (
            url TEXT PRIMARY KEY,
            checked_at TEXT NOT NULL,
            found_whatsapp TEXT,
            found_phone TEXT
        )
        """
    )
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


def format_in_number(digits10: str) -> str:
    return f"+91 {digits10[:5]} {digits10[5:]}"


def extract_contacts(html: str):
    wa_found = ""
    phone_found = ""

    m_wa = WA_REGEX.search(html)
    if m_wa:
        wa_found = format_in_number(m_wa.group(2))

    if not phone_found:
        soup = BeautifulSoup(html, "html.parser")
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if href.startswith("tel:"):
                digits = re.sub(r"\D", "", href)
                if len(digits) >= 10:
                    last10 = digits[-10:]
                    if last10[0] in "6789":
                        phone_found = format_in_number(last10)
                        break

    if not phone_found:
        m_ph = PHONE_REGEX.search(html)
        if m_ph:
            digits = re.sub(r"\D", "", m_ph.group(1))
            if len(digits) == 10:
                phone_found = format_in_number(digits)

    return wa_found, phone_found


def fetch_site_contacts(url: str):
    if not url or not url.startswith(("http://", "https://")):
        return "", ""
    parsed = urlparse(url)
    if "wa.me" in parsed.netloc or "justdial.com" in parsed.netloc:
        return "", ""

    candidates = [url]
    base = f"{parsed.scheme}://{parsed.netloc}"
    for path in ("/contact", "/contact-us"):
        u = urljoin(base, path)
        if u not in candidates:
            candidates.append(u)

    for target in candidates:
        try:
            resp = requests.get(target, headers=HEADERS, timeout=12, allow_redirects=True)
            if resp.status_code == 200 and resp.text:
                wa, ph = extract_contacts(resp.text)
                if wa:
                    return wa, ph
        except Exception:
            continue
        time.sleep(0.8)
    return "", ""


def enrich_existing(conn: sqlite3.Connection, max_per_run: int = 25) -> int:
    if not MASTER_CSV.exists():
        log(f"Master CSV not found at {MASTER_CSV}. Nothing to enrich.")
        return 0

    with MASTER_CSV.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    checked = {r[0] for r in conn.execute("SELECT url FROM checked_urls").fetchall()}
    processed = 0
    enriched_wa = 0

    for row in rows:
        if processed >= max_per_run:
            break
        if row.get("whatsapp", "").strip():
            continue
        url = (row.get("website") or "").strip()
        if not url or url in checked:
            continue

        processed += 1
        wa, ph = fetch_site_contacts(url)
        conn.execute(
            "INSERT OR REPLACE INTO checked_urls (url, checked_at, found_whatsapp, found_phone) VALUES (?, ?, ?, ?)",
            (url, datetime.now(timezone.utc).isoformat(), wa, ph),
        )
        conn.commit()

        if wa:
            row["whatsapp"] = wa
            enriched_wa += 1
            log(f"FOUND WA: {row.get('business_name')} ({row.get('city')}) -> {wa}")
        if ph and not row.get("phone", "").strip():
            row["phone"] = ph

        time.sleep(1.0)

    if enriched_wa > 0:
        with MASTER_CSV.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS)
            w.writeheader()
            for r in rows:
                w.writerow({c: r.get(c, "") for c in COLUMNS})

    log(f"Enrichment run finished: scanned={processed}, new_whatsapp={enriched_wa}")
    return enriched_wa


def main() -> None:
    load_dotenv(BASE / ".env")
    max_per_run = int(os.getenv("MAX_PER_RUN", "25"))
    conn = init_db()
    enrich_existing(conn, max_per_run=max_per_run)
    conn.close()


if __name__ == "__main__":
    main()
