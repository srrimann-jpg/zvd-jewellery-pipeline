#!/usr/bin/env bash
set -euo pipefail

APP_DIR="/opt/zvd-jewellers"
mkdir -p "$APP_DIR/data"

# Safety check: do NOT run apt-get upgrade/install automatically so existing
# projects, system Python packages, and running services are never disturbed.
for cmd in python3 crontab flock; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "ERROR: '$cmd' is not installed. Please install it manually if safe for other projects."
    exit 1
  fi
done

if [ ! -d "$APP_DIR/venv" ]; then
  python3 -m venv "$APP_DIR/venv"
fi

"$APP_DIR/venv/bin/pip" install --quiet --upgrade pip
"$APP_DIR/venv/bin/pip" install --quiet requests beautifulsoup4 python-dotenv gspread google-auth

# Create default .env if missing
if [ ! -f "$APP_DIR/.env" ]; then
  cat > "$APP_DIR/.env" <<EOF
MAX_PER_RUN=25
GOOGLE_SHEET_ID=18uUZ3E1XI_p6k95KHH16k453v0B0xnymw4PF_bbRIek
GOOGLE_SERVICE_ACCOUNT_JSON=$APP_DIR/service-account.json
EOF
fi

# Install isolated cron job (every 1 hour, low CPU/IO priority, flock prevents overlap)
CRON_LINE="0 * * * * flock -n $APP_DIR/data/collector.lock nice -n 19 ionice -c 3 sh -c 'cd $APP_DIR && $APP_DIR/venv/bin/python discover.py >> $APP_DIR/data/cron.log 2>&1 && $APP_DIR/venv/bin/python collector.py >> $APP_DIR/data/cron.log 2>&1 && $APP_DIR/venv/bin/python sync.py >> $APP_DIR/data/cron.log 2>&1' # zvd-jewellers"
(crontab -l 2>/dev/null | grep -v "zvd-jewellers" || true; echo "$CRON_LINE") | crontab -

echo "Safe isolated setup complete in $APP_DIR."
echo "No system packages were modified and no other cron jobs or services were touched."
echo "Test run:"
echo "  cd $APP_DIR && $APP_DIR/venv/bin/python collector.py"
echo "Logs:"
echo "  tail -f $APP_DIR/data/collector.log"
