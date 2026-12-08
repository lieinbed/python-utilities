# python-utilities

A collection of small, practical Python tools for automation, data cleaning, and monitoring. Built for freelance work: each tool is self-contained, documented, and runnable with a single command.

**Python:** 3.10+ (developed and tested on Python 3.12)

[中文 README](README_zh.md)

## Tools

| Tool | What it does | Run it |
| --- | --- | --- |
| [web-scraper](web-scraper/) | Scrapes quotes from a public demo site and saves them to CSV | `python scraper.py --pages 2 --output quotes.csv` |
| [spreadsheet-cleaner](spreadsheet-cleaner/) | Cleans, de-duplicates, and merges CSV / Excel files | `python cleaner.py examples/sample_messy.csv --output cleaned.csv` |
| [website-monitor](website-monitor/) | Checks a web page for changes and notifies you (Telegram or email) | `python monitor.py --url https://example.com --dry-run` |

Each folder has its own `README.md` with full usage and its own `requirements.txt`.

## Quick start

```bash
git clone https://github.com/lieinbed/python-utilities.git
cd python-utilities

# Example: scrape 2 pages of quotes
cd web-scraper
pip install -r requirements.txt
python scraper.py --pages 2 --output quotes.csv
```

## Notes

- No API keys, credentials, or personal data are included in this repository. The monitor tool reads notification credentials from environment variables only — see `website-monitor/.env.example`.
- The scraper targets `quotes.toscrape.com`, a public site made for practising web scraping. Always check a site's `robots.txt` and terms of use before scraping it in production.
- Contributions and issues are welcome.
