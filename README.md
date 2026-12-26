# ZVD Jewellery Pipeline

An autonomous, isolated, **100% cloud-run B2B pipeline** for building a verified diamond & jewellery business database with **phone numbers**, **WhatsApp numbers (`wa.me`)**, and **business emails** — auto-synced to **Google Sheets** in `RAW` mode.

Designed for **Zero Port Conflicts** and **Zero Disruption** to existing VPS projects: runs strictly as a low-priority hourly cron job inside `/opt/zvd-jewellers`.

---

## Features

- **Automated Discovery (`discover.py`):** Queries **Serper Places API** across city lists & diamond trade terms, paginates (`p1–p3`), tracks completed queries in SQLite (`state.db`) so credits are never wasted twice.
- **Automated Enrichment (`collector.py`):** Crawls each business's public **homepage**, `/contact`, and `/contact-us` to extract:
  - Published **WhatsApp numbers** (`wa.me/...`, `api.whatsapp.com/send?phone=...`)
  - Published **phone numbers** (`tel:` links & regex)
  - Published **business emails** (`mailto:` links & regex, filtering out junk domains like `sentry.io`, `wixpress.com`, `example.com`, `.png`, `.js`)
- **Cloud Auto-Sync (`sync.py`):** Pushes the full 14-column dataset (`A:N`) to **Google Sheets** using **`RAW` input mode** (so `+91`, `+971`, `+1`, `+44` phone/WhatsApp values never trigger `#ERROR!` formula parse errors).
- **Safe VPS Isolation (`setup.sh`):**
  - No `apt-get` upgrades or system package modifications
  - Zero open ports (no web server, no Nginx/Docker/PM2 changes)
  - Isolated Python `venv` inside `/opt/zvd-jewellers`
  - `flock` prevents overlapping runs
  - `nice -n 19 ionice -c 3` runs at lowest CPU & disk priority

---

## Architecture

```text
Hostinger VPS — /opt/zvd-jewellers (cron: 0 * * * *)
   │
   ├── 1. discover.py   → Serper Places API → appends deduplicated rows to CSV
   ├── 2. collector.py  → scans websites    → extracts WhatsApp, phone & email
   └── 3. sync.py       → Google Sheets API → syncs A1:N in RAW mode
```

State is persisted in `data/state.db` (SQLite tables: `queries_done`, `checked_urls`).

---

## Repository Structure

```text
.
├── README.md                                # Repo overview & multi-country guide
├── india_diamond_jewellers_batch1.csv       # Master Batch 1 dataset (10 major hubs)
├── india_diamond_jewellers_batch1.xlsx      # Excel workbook (Summary + Master + city tabs)
├── india_diamond_jewellers_batch2.csv       # Seeded Batch 2 dataset (10 regional hubs)
├── cities/                                  # Per-city CSV exports (Mumbai, Surat, etc.)
└── vps/
    ├── discover.py                          # Serper Places discovery worker
    ├── collector.py                         # Website WhatsApp, phone & email enricher
    ├── sync.py                              # Google Sheets RAW-mode sync
    ├── setup.sh                             # Safe, isolated Ubuntu installer & cron setup
    └── README.md                            # VPS quick reference
```

---

## Output Schema (14 Columns — `A:N`)

| Col | Field | Description |
| :---: | :--- | :--- |
| A | `business_name` | Registered/listed business name |
| B | `business_type` | Manufacturer, Wholesaler, Exporter, Retailer, Studio, etc. |
| C | `city` | Target hub city |
| D | `state` | State / region / emirate |
| E | `hub_area` | Market / district / street address |
| F | `diamond_focus` | Product focus (natural, lab-grown, CVD, solitaire, bridal, etc.) |
| G | `certifications` | GIA / IGI / SGL / BIS Hallmark / trade memberships |
| H | `website` | Official business website URL |
| I | `source_url` | Verification link (Google Maps CID / directory / `wa.me`) |
| J | `notes` | Discovery query & additional contacts |
| K | `phone` | Published phone number (stored as `RAW` text) |
| L | `whatsapp` | Published WhatsApp number (stored as `RAW` text) |
| M | `email` | Published business email (filtered for junk domains) |
| N | `date_verified` | Date added (`YYYY-MM-DD`) |

---

## Quick Start (Ubuntu VPS)

### 1. Upload scripts
```bash
ssh root@YOUR_VPS_IP "mkdir -p /opt/zvd-jewellers/data"
scp vps/* root@YOUR_VPS_IP:/opt/zvd-jewellers/
scp india_diamond_jewellers_batch1.csv root@YOUR_VPS_IP:/opt/zvd-jewellers/data/
```

### 2. Configure `/opt/zvd-jewellers/.env`
Never commit `.env` or `service-account.json` to Git.
```env
SERPER_API_KEY=your_serper_api_key
MAX_QUERIES_PER_RUN=10
MAX_PER_RUN=100
GOOGLE_SHEET_ID=your_google_sheet_id
GOOGLE_SERVICE_ACCOUNT_JSON=/opt/zvd-jewellers/service-account.json
```

### 3. Enable Google Sheets Sync
1. In **Google Cloud Console**, enable **Google Sheets API**.
2. Create a **Service Account** and download its JSON key to `/opt/zvd-jewellers/service-account.json` (`chmod 600`).
3. Share your target Google Sheet as **Editor** with the service account's `client_email`.

### 4. Install isolated hourly cron & run first test
```bash
ssh root@YOUR_VPS_IP "bash /opt/zvd-jewellers/setup.sh"
ssh root@YOUR_VPS_IP "cd /opt/zvd-jewellers && ./venv/bin/python discover.py && ./venv/bin/python collector.py && ./venv/bin/python sync.py"
```

---

## Multi-Country Expansion Guide

To run this pipeline for **UAE, USA, UK, Europe**, or any other country:

1. Update **`CITIES`** in `vps/discover.py`.
2. Update **`gl` (country code)** & **`hl` (language)** in the Serper Places request payload.
3. Update **`WA_REGEX`** in `vps/collector.py` to match any international number:
   ```python
   WA_REGEX = re.compile(
       r"(?:wa\.me/|api\.whatsapp\.com/send\?(?:[^\"'\s]*&)?phone=)\+?(\d{10,15})",
       re.IGNORECASE,
   )
   ```

| Region / Country | `gl` | `hl` | Dial Code | Key Diamond & Jewellery Hubs |
| :--- | :---: | :---: | :---: | :--- |
| **India** *(active)* | `in` | `en` | `+91` | Batch 1: Mumbai, Surat, Delhi/NCR, Jaipur, Hyderabad, Bengaluru, Chennai, Kolkata, Ahmedabad, Pune<br>Batch 2: Thrissur, Coimbatore, Rajkot, Indore, Lucknow, Chandigarh, Nagpur, Kochi, Vijayawada, Visakhapatnam |
| **UAE** | `ae` | `en` / `ar` | `+971` | Dubai (Deira Gold Souk, DMCC, Almas Tower), Abu Dhabi, Sharjah, Ajman |
| **USA** | `us` | `en` | `+1` | New York (47th St), Los Angeles, Miami, Dallas, Chicago, Houston, Las Vegas, San Francisco, Atlanta, Boston |
| **UK** | `gb` | `en` | `+44` | London (Hatton Garden), Birmingham (Jewellery Quarter), Manchester, Glasgow, Edinburgh, Leeds, Liverpool |
| **Belgium** | `be` | `en` / `nl` / `fr` | `+32` | Antwerp (Diamond Quarter), Brussels, Ghent |
| **France** | `fr` | `fr` / `en` | `+33` | Paris (Place Vendôme, Rue de la Paix), Lyon, Marseille, Nice |
| **Germany** | `de` | `de` / `en` | `+49` | Pforzheim, Idar-Oberstein, Frankfurt, Munich, Hamburg, Berlin, Düsseldorf |
| **Italy** | `it` | `it` / `en` | `+39` | Valenza, Vicenza, Arezzo, Milan, Rome, Florence |
| **Spain** | `es` | `es` / `en` | `+34` | Madrid, Barcelona, Valencia, Seville, Bilbao |
| **Netherlands** | `nl` | `nl` / `en` | `+31` | Amsterdam, Rotterdam, The Hague, Utrecht |
| **Switzerland** | `ch` | `de` / `fr` / `en` | `+41` | Geneva, Zurich, Basel, Lucerne |

### Recommended Local Search Terms
- **English:** `diamond jewellers`, `diamond merchant`, `diamond wholesaler`, `lab grown diamond`, `bridal diamond jewellery`, `solitaire diamond store`
- **Arabic (UAE):** `مجوهرات ألماس`, `تاجر ألماس`
- **French:** `joaillier diamants`, `grossiste diamants`, `diamantaire`
- **German:** `Juwelier Diamanten`, `Diamantengroßhandel`, `Goldschmiede`
- **Italian:** `gioielleria diamanti`, `ingrosso diamanti`
- **Spanish:** `joyería diamantes`, `mayorista diamantes`

---

## Monitoring

```bash
# Confirm hourly cron job
ssh root@YOUR_VPS_IP "crontab -l | grep zvd-jewellers"

# View latest discovery & enrichment logs
ssh root@YOUR_VPS_IP "tail -n 20 /opt/zvd-jewellers/data/discover.log"
ssh root@YOUR_VPS_IP "tail -n 20 /opt/zvd-jewellers/data/collector.log"

# Count totals (rows, phone, WhatsApp, email)
ssh root@YOUR_VPS_IP "python3 -c 'import csv; r=list(csv.DictReader(open(\"/opt/zvd-jewellers/data/india_diamond_jewellers_batch1.csv\", encoding=\"utf-8-sig\"))); print(\"Total:\", len(r), \"| Phone:\", sum(1 for x in r if x.get(\"phone\")), \"| WA:\", sum(1 for x in r if x.get(\"whatsapp\")), \"| Email:\", sum(1 for x in r if x.get(\"email\")))'"
```

---

## Security Best Practices
- Keep `.env`, `service-account.json`, `data/state.db`, and `*.log` out of Git.
- Rotate API keys and Google Service Account credentials periodically.
- Use **separate Google Sheets** and `data/` folders for each new country.
