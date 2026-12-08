# Website Monitor

Checks a web page for changes and notifies you when it changes.

[中文 README](README_zh.md)

## Install

```bash
pip install -r requirements.txt
```

Requires Python 3.10+. No notification credentials are needed to try it.

## Usage

```bash
# First run records the page's current state
python monitor.py --url https://example.com --dry-run

# Later runs compare against the recorded state
python monitor.py --url https://example.com --dry-run
```

Options:

- `--url` — URL to monitor (required)
- `--state` — state file storing the last hash (default: `.monitor_state.json`)
- `--dry-run` — report changes without sending notifications

Run it on a schedule, for example every hour with cron:

```
0 * * * * cd /path/to/website-monitor && python monitor.py --url https://example.com
```

## Notifications

Set credentials as environment variables (never commit them):

```bash
# Telegram
export TELEGRAM_BOT_TOKEN="..."
export TELEGRAM_CHAT_ID="..."

# Email (SMTP)
export SMTP_HOST="smtp.example.com"
export SMTP_PORT="587"
export SMTP_USER="you@example.com"
export SMTP_PASSWORD="..."
export EMAIL_TO="you@example.com"
# EMAIL_FROM defaults to SMTP_USER
```

Copy `.env.example` to `.env` and fill it in if you use a tool that loads `.env` files. If no channel is configured, changes are printed to stdout instead.
