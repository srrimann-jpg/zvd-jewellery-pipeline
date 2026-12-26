# Diamond & Jewellery B2B Database — Autonomous VPS Pipeline

An isolated, 100% cloud-run pipeline that **discovers** diamond & jewellery businesses via **Serper Places API**, **enriches** their websites for published **WhatsApp (`wa.me`) & phone numbers**, deduplicates everything in SQLite (`state.db`), and **auto-syncs** to **Google Sheets** in `RAW` mode (preventing `#ERROR!` formula parse errors on international `+` phone numbers).

Currently deployed in `/opt/zvd-jewellers` on a Hostinger Ubuntu VPS, running **every 1 hour** with zero open ports and lowest CPU/disk priority (`nice -n 19 ionice -c 3`).

---

## Architecture

```
cron (0 * * * *) + flock + nice -n 19 ionice -c 3
   │
   ├── 1. discover.py   → Serper Places API → appends deduplicated new businesses to CSV
   ├── 2. collector.py  → scans homepage, /contact, /contact-us → extracts WhatsApp & phone
   └── 3. sync.py       → pushes full CSV to Google Sheets (RAW mode) via Service Account
```

- **Master State:** `data/state.db` (SQLite tracks `queries_done` and `checked_urls` so API credits and websites are never processed twice).
- **Zero Port Conflicts:** Pure CLI cron worker — no web server, no Nginx/Docker/PM2/firewall changes.
- **No Secret Leakage:** All keys live exclusively in `.env` and `service-account.json` (never committed to Git).

---

## Quick Start (Ubuntu VPS)

```bash
# 1. Upload scripts (never commit .env or service-account.json)
ssh root@YOUR_VPS_IP "mkdir -p /opt/zvd-jewellers/data"
scp vps/* root@YOUR_VPS_IP:/opt/zvd-jewellers/

# 2. Configure /opt/zvd-jewellers/.env
SERPER_API_KEY=your_serper_api_key
MAX_QUERIES_PER_RUN=10
MAX_PER_RUN=100
GOOGLE_SHEET_ID=your_google_sheet_id
GOOGLE_SERVICE_ACCOUNT_JSON=/opt/zvd-jewellers/service-account.json

# 3. Run safe isolated setup (zero apt-get changes, zero ports, 1-hour cron)
ssh root@YOUR_VPS_IP "bash /opt/zvd-jewellers/setup.sh"

# 4. Run first test immediately
ssh root@YOUR_VPS_IP "cd /opt/zvd-jewellers && ./venv/bin/python discover.py && ./venv/bin/python collector.py && ./venv/bin/python sync.py"
```

---

## Adapting to Other Countries (UAE, USA, UK, Europe & More)

To target a new country, you only need to update **3 places**:

1. **`discover.py` → `CITIES`** list (city, region/state).
2. **`discover.py` → `gl` (country code)** & **`hl` (language)** in the Serper Places JSON payload:
   ```python
   json={"q": q, "gl": "ae", "hl": "en", "page": page}
   ```
3. **`collector.py` → `WA_REGEX` & `format_in_number()`** to match that country's dialing code and digit length.

### Country Configuration Reference

| Region / Country | Serper `gl` | Serper `hl` | Dial Code | Example `WA_REGEX` Pattern | Key Diamond & Jewellery Hubs |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **India** *(default)* | `in` | `en` | `+91` | `(?:wa\.me/\|phone=)\+?(91)?([6-9]\d{9})` | Mumbai, Surat, Delhi/NCR, Jaipur, Hyderabad, Bengaluru, Chennai, Kolkata, Ahmedabad, Pune, Thrissur, Coimbatore, Rajkot, Indore, Lucknow, Chandigarh, Nagpur, Kochi, Vijayawada, Visakhapatnam |
| **UAE** | `ae` | `en` / `ar` | `+971` | `(?:wa\.me/\|phone=)\+?(971)([5]\d{8})` | Dubai (Deira Gold Souk, DMCC, Almas Tower), Abu Dhabi, Sharjah, Ajman |
| **USA** | `us` | `en` | `+1` | `(?:wa\.me/\|phone=)\+?(1)?(\d{10})` | New York (47th St Diamond District), Los Angeles, Miami, Dallas, Chicago, Houston, Las Vegas, San Francisco, Atlanta, Boston |
| **UK** | `gb` | `en` | `+44` | `(?:wa\.me/\|phone=)\+?(44)([7]\d{9})` | London (Hatton Garden), Birmingham (Jewellery Quarter), Manchester, Glasgow, Edinburgh, Leeds, Liverpool |
| **Belgium** | `be` | `en` / `nl` / `fr` | `+32` | `(?:wa\.me/\|phone=)\+?(32)([4]\d{8})` | Antwerp (Diamond Quarter), Brussels, Ghent |
| **France** | `fr` | `fr` / `en` | `+33` | `(?:wa\.me/\|phone=)\+?(33)([67]\d{8})` | Paris (Place Vendôme, Rue de la Paix), Lyon, Marseille, Nice |
| **Germany** | `de` | `de` / `en` | `+49` | `(?:wa\.me/\|phone=)\+?(49)(1\d{9,10})` | Pforzheim, Idar-Oberstein, Frankfurt, Munich, Hamburg, Berlin, Düsseldorf |
| **Italy** | `it` | `it` / `en` | `+39` | `(?:wa\.me/\|phone=)\+?(39)(3\d{8,9})` | Valenza, Vicenza, Arezzo, Milan, Rome, Florence |
| **Spain** | `es` | `es` / `en` | `+34` | `(?:wa\.me/\|phone=)\+?(34)([67]\d{8})` | Madrid, Barcelona, Valencia, Seville, Bilbao |
| **Netherlands** | `nl` | `nl` / `en` | `+31` | `(?:wa\.me/\|phone=)\+?(31)(6\d{8})` | Amsterdam, Rotterdam, The Hague, Utrecht |
| **Switzerland** | `ch` | `de` / `fr` / `en` | `+41` | `(?:wa\.me/\|phone=)\+?(41)(7\d{8})` | Geneva, Zurich, Basel, Lucerne |

### Generalizing `collector.py` for Any Country (Recommended)
To capture **all international WhatsApp links** regardless of country code (e.g., UAE suppliers operating in India or global buyers), replace `WA_REGEX` with:
```python
WA_REGEX = re.compile(
    r"(?:wa\.me/|api\.whatsapp\.com/send\?(?:[^\"'\s]*&)?phone=)\+?(\d{10,15})",
    re.IGNORECASE,
)
```
Then format the match simply as `f"+{m_wa.group(1)}"`.

---

## Multi-Country Search Terms

Translate or add local trade terms in `TERMS` inside `discover.py` for higher local yield:
- **English (India, UAE, US, UK):** `diamond jewellers`, `diamond merchant`, `diamond wholesaler`, `lab grown diamond`, `bridal diamond jewellery`, `solitaire diamond store`
- **French:** `joaillier diamants`, `grossiste diamants`, `diamantaire`
- **German:** `Juwelier Diamanten`, `Diamantengroßhandel`, `Goldschmiede`
- **Italian:** `gioielleria diamanti`, `ingrosso diamanti`
- **Spanish:** `joyería diamantes`, `mayorista diamantes`
- **Arabic (UAE):** `مجوهرات ألماس`, `تاجر ألماس`

---

## Monitoring Commands

```bash
# Check scheduled cron job
crontab -l | grep zvd-jewellers

# Watch discovery & enrichment logs
tail -n 30 /opt/zvd-jewellers/data/discover.log
tail -n 30 /opt/zvd-jewellers/data/collector.log

# Count total rows, phone numbers, and WhatsApp numbers
python3 -c 'import csv; r=list(csv.DictReader(open("/opt/zvd-jewellers/data/india_diamond_jewellers_batch1.csv", encoding="utf-8-sig"))); print("Total:", len(r), "| Phone:", sum(1 for x in r if x["phone"]), "| WA:", sum(1 for x in r if x["whatsapp"]))'
```

---

## Security Checklist
- Never commit `.env`, `service-account.json`, `*.log`, or `data/state.db` to Git.
- Rotate API keys and Google Service Account keys periodically.
- Use **separate Google Sheets** (and separate `data/` subfolders) per country so datasets stay clean and fast.
