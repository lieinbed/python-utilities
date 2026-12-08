# Web Scraper

Scrapes quotes from a public demo site (`quotes.toscrape.com`) and saves them to CSV.

[中文 README](README_zh.md)

## Install

```bash
pip install -r requirements.txt
```

Requires Python 3.10+.

## Usage

```bash
python scraper.py --pages 2 --output quotes.csv
```

Options:

- `--url` — base URL to scrape (default: `https://quotes.toscrape.com`)
- `--pages` — maximum pages to follow (default: `2`)
- `--output` — output CSV path (default: `quotes.csv`)

## Output

A CSV with three columns:

| text | author | tags |
| --- | --- | --- |
| “The world as we have created it...” | Albert Einstein | change; deep-thoughts; thinking; world |

## Notes

The target site is made for practising scraping. Always check a site's `robots.txt` and terms of use before scraping it in production, and keep request rates reasonable.
