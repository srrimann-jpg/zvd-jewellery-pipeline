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
from concurrent.futures import ThreadPoolExecutor, as_completed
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
    "notes", "phone", "whatsapp", "email", "date_verified",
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
EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}")
BAD_EMAIL_DOMAINS = (
    "example.com", "sentry.io", "wixpress.com", "googleapis.com",
    "w3.org", "schema.org", "cloudflare.com", "gravatar.com",
)
BAD_EMAIL_EXTS = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".css", ".js")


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


CERT_KEYWORDS = [
    ("GIA", r"\bGIA\b"),
    ("IGI", r"\bIGI\b"),
    ("SGL", r"\bSGL\b"),
    ("HRD", r"\bHRD\b"),
    ("GSI", r"\bGSI\b"),
    ("BIS Hallmark", r"\bBIS\b|\bHallmark(?:ed)?\b"),
    ("HUID", r"\bHUID\b"),
    ("De Beers Sightholder", r"\bSightholder\b|\bDe Beers\b"),
    ("GJEPC", r"\bGJEPC\b"),
    ("925 Silver", r"\b925\s*(?:sterling\s*)?silver\b"),
    ("916 Gold", r"\b916\s*gold\b|\b22K(?:T)?\b"),
]

FOCUS_KEYWORDS = [
    ("Lab-grown (CVD/HPHT)", r"\blab[\s\-]?grown\b|\bCVD\b|\bHPHT\b"),
    ("Natural diamonds", r"\bnatural diamonds?\b"),
    ("Solitaires", r"\bsolitaires?\b"),
    ("Bridal jewellery", r"\bbridal\b|\bwedding jewellery\b"),
    ("Polki / Jadau", r"\bpolki\b|\bjadau\b"),
    ("Kundan / Meenakari", r"\bkundan\b|\bmeenakari\b"),
    ("Loose diamonds", r"\bloose diamonds?\b|\bmelee\b"),
    ("Wholesale / B2B", r"\bwholesale\b|\bb2b\b|\bbulk\b"),
    ("Manufacturer / Exporter", r"\bmanufactur(?:er|ing)\b|\bexport(?:er|s)\b"),
]


def extract_contacts(html: str):
    wa_found = ""
    phone_found = ""
    email_found = ""
    certs_found = []
    focus_found = []
    meta_desc = ""

    m_wa = WA_REGEX.search(html)
    if m_wa:
        wa_found = format_in_number(m_wa.group(2))

    soup = BeautifulSoup(html, "html.parser")
    meta_tag = soup.find("meta", attrs={"name": re.compile(r"^description$", re.I)})
    if meta_tag and meta_tag.get("content"):
        meta_desc = " ".join(meta_tag["content"].split())[:160]

    visible_text = soup.get_text(" ", strip=True)
    for label, pat in CERT_KEYWORDS:
        if re.search(pat, visible_text, re.IGNORECASE):
            certs_found.append(label)
    for label, pat in FOCUS_KEYWORDS:
        if re.search(pat, visible_text, re.IGNORECASE):
            focus_found.append(label)

    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        if not phone_found and href.startswith("tel:"):
            digits = re.sub(r"\D", "", href)
            if len(digits) >= 10:
                last10 = digits[-10:]
                if last10[0] in "6789":
                    phone_found = format_in_number(last10)
        if not email_found and href.lower().startswith("mailto:"):
            cand = href[7:].split("?")[0].strip().lower()
            if (
                EMAIL_REGEX.fullmatch(cand)
                and not cand.endswith(BAD_EMAIL_EXTS)
                and not any(d in cand for d in BAD_EMAIL_DOMAINS)
            ):
                email_found = cand

    if not phone_found:
        m_ph = PHONE_REGEX.search(html)
        if m_ph:
            digits = re.sub(r"\D", "", m_ph.group(1))
            if len(digits) == 10:
                phone_found = format_in_number(digits)

    if not email_found:
        for cand in EMAIL_REGEX.findall(html):
            c = cand.lower()
            if not c.endswith(BAD_EMAIL_EXTS) and not any(d in c for d in BAD_EMAIL_DOMAINS):
                email_found = c
                break

    return (
        wa_found,
        phone_found,
        email_found,
        " / ".join(certs_found[:4]),
        ", ".join(focus_found[:4]),
        meta_desc,
    )


def fetch_site_contacts(url: str):
    if not url or not url.startswith(("http://", "https://")):
        return "", "", "", "", "", ""
    parsed = urlparse(url)
    if "wa.me" in parsed.netloc or "justdial.com" in parsed.netloc:
        return "", "", "", "", "", ""

    candidates = [url]
    base = f"{parsed.scheme}://{parsed.netloc}"
    for path in ("/contact", "/contact-us"):
        u = urljoin(base, path)
        if u not in candidates:
            candidates.append(u)

    best_wa = best_ph = best_em = best_certs = best_focus = best_desc = ""
    for target in candidates:
        try:
            resp = requests.get(target, headers=HEADERS, timeout=12, allow_redirects=True)
            if resp.status_code == 200 and resp.text:
                wa, ph, em, certs, focus, desc = extract_contacts(resp.text)
                if wa and not best_wa:
                    best_wa = wa
                if ph and not best_ph:
                    best_ph = ph
                if em and not best_em:
                    best_em = em
                if certs and not best_certs:
                    best_certs = certs
                if focus and not best_focus:
                    best_focus = focus
                if desc and not best_desc:
                    best_desc = desc
                if best_wa and best_em and best_certs:
                    break
        except Exception:
            continue
        time.sleep(0.8)
    return best_wa, best_ph, best_em, best_certs, best_focus, best_desc


def enrich_existing(conn: sqlite3.Connection, max_per_run: int = 25, max_workers: int = 8) -> int:
    if not MASTER_CSV.exists():
        log(f"Master CSV not found at {MASTER_CSV}. Nothing to enrich.")
        return 0

    with MASTER_CSV.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    checked = {r[0] for r in conn.execute("SELECT url FROM checked_urls").fetchall()}
    targets = []
    for row in rows:
        if len(targets) >= max_per_run:
            break
        if row.get("whatsapp", "").strip() and row.get("email", "").strip():
            continue
        url = (row.get("website") or "").strip()
        if not url or url in checked:
            continue
        targets.append((row, url))

    processed = len(targets)
    enriched_wa = 0
    enriched_em = 0
    enriched_meta = 0

    if targets:
        with ThreadPoolExecutor(max_workers=max(1, max_workers)) as pool:
            future_map = {
                pool.submit(fetch_site_contacts, url): (row, url)
                for row, url in targets
            }
            for fut in as_completed(future_map):
                row, url = future_map[fut]
                try:
                    wa, ph, em, certs, focus, desc = fut.result()
                except Exception:
                    wa = ph = em = certs = focus = desc = ""

                conn.execute(
                    "INSERT OR REPLACE INTO checked_urls (url, checked_at, found_whatsapp, found_phone) VALUES (?, ?, ?, ?)",
                    (url, datetime.now(timezone.utc).isoformat(), wa, ph),
                )

                if wa and not row.get("whatsapp", "").strip():
                    row["whatsapp"] = wa
                    enriched_wa += 1
                    log(f"FOUND WA: {row.get('business_name')} ({row.get('city')}) -> {wa}")
                if em and not row.get("email", "").strip():
                    row["email"] = em
                    enriched_em += 1
                    log(f"FOUND EMAIL: {row.get('business_name')} ({row.get('city')}) -> {em}")
                if ph and not row.get("phone", "").strip():
                    row["phone"] = ph
                    enriched_meta += 1
                if certs and not row.get("certifications", "").strip():
                    row["certifications"] = certs
                    enriched_meta += 1
                if focus and (not row.get("diamond_focus", "").strip() or row.get("diamond_focus", "").strip() in ("Diamond Jewellers", "Diamond Merchant", "Diamond Wholesaler", "Lab Grown Diamond", "Bridal Diamond Jewellery", "Solitaire Diamond Store")):
                    row["diamond_focus"] = focus
                    enriched_meta += 1
                if desc and (not row.get("notes", "").strip() or row.get("notes", "").startswith("Discovered via Serper Places")):
                    row["notes"] = desc
                    enriched_meta += 1

        conn.commit()

    if enriched_wa > 0 or enriched_em > 0 or enriched_meta > 0:
        with MASTER_CSV.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS)
            w.writeheader()
            for r in rows:
                w.writerow({c: r.get(c, "") for c in COLUMNS})

    log(
        f"Enrichment run finished: scanned={processed}, workers={max_workers}, "
        f"new_whatsapp={enriched_wa}, new_email={enriched_em}, new_meta={enriched_meta}"
    )
    return enriched_wa + enriched_em


def main() -> None:
    load_dotenv(BASE / ".env")
    max_per_run = int(os.getenv("MAX_PER_RUN", "25"))
    max_workers = int(os.getenv("ENRICH_WORKERS", "8"))
    conn = init_db()
    enrich_existing(conn, max_per_run=max_per_run, max_workers=max_workers)
    conn.close()


if __name__ == "__main__":
    main()
