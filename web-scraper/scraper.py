#!/usr/bin/env python3
"""Web scraper: collect quotes from a public demo site and save them to CSV.

Target: https://quotes.toscrape.com — a public site made for practising
web scraping. Each quote is saved with its text, author, and tags.

Usage:
    python scraper.py --pages 2 --output quotes.csv
    python scraper.py --url https://quotes.toscrape.com --pages 1
"""

from __future__ import annotations

import argparse
import csv
import sys
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

DEFAULT_URL = "https://quotes.toscrape.com"
HEADERS = {"User-Agent": "python-utilities-scraper/1.0 (+https://github.com/lieinbed/python-utilities)"}


def scrape_page(url: str, session: requests.Session) -> tuple[list[dict[str, str]], str | None]:
    """Fetch one page; return its quotes and the next page URL (or None)."""
    response = session.get(url, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = []
    for block in soup.select("div.quote"):
        text = block.select_one("span.text")
        author = block.select_one("small.author")
        tags = [tag.get_text(strip=True) for tag in block.select("a.tag")]
        quotes.append(
            {
                "text": text.get_text(strip=True) if text else "",
                "author": author.get_text(strip=True) if author else "",
                "tags": "; ".join(tags),
            }
        )

    next_link = soup.select_one("li.next a")
    next_url = urljoin(url, next_link["href"]) if next_link else None
    return quotes, next_url


def scrape(base_url: str, pages: int) -> list[dict[str, str]]:
    """Scrape up to ``pages`` pages, following the site's pagination."""
    all_quotes: list[dict[str, str]] = []
    session = requests.Session()
    session.headers.update(HEADERS)

    url: str | None = base_url
    for page in range(1, pages + 1):
        if url is None:
            break
        try:
            quotes, url = scrape_page(url, session)
        except requests.RequestException as exc:
            print(f"Failed to fetch page {page} ({url}): {exc}", file=sys.stderr)
            break
        if not quotes:
            break
        all_quotes.extend(quotes)
        print(f"Page {page}: {len(quotes)} quotes")
    return all_quotes


def save_csv(quotes: list[dict[str, str]], output: str) -> None:
    with open(output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "author", "tags"])
        writer.writeheader()
        writer.writerows(quotes)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_URL, help="Base URL to scrape")
    parser.add_argument("--pages", type=int, default=2, help="Max pages to scrape")
    parser.add_argument("--output", default="quotes.csv", help="Output CSV path")
    args = parser.parse_args()

    quotes = scrape(args.url.rstrip("/"), args.pages)
    if not quotes:
        print("No quotes collected.", file=sys.stderr)
        return 1
    save_csv(quotes, args.output)
    print(f"Saved {len(quotes)} quotes to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
