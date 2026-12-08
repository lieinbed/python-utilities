#!/usr/bin/env python3
"""Website monitor: check a page for changes and notify you.

On the first run it records the page's content hash in a state file.
On later runs it compares the new hash with the stored one and, if the
page changed, sends a notification.

Notifications (credentials come from environment variables only):
- Telegram: set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID
- Email: set SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, EMAIL_TO
  (EMAIL_FROM defaults to SMTP_USER)
- No credentials set: the change is printed to stdout instead.

Usage:
    python monitor.py --url https://example.com --dry-run
    python monitor.py --url https://example.com --state state.json
    # Then schedule it, e.g. every hour with cron:
    # 0 * * * * cd /path/to/website-monitor && python monitor.py --url https://example.com
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path

import requests

HEADERS = {"User-Agent": "python-utilities-monitor/1.0 (+https://github.com/lieinbed/python-utilities)"}


def fetch_text(url: str) -> str:
    response = requests.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()
    # Normalise whitespace so trivial formatting changes don't trigger alerts.
    text = re.sub(r"\s+", " ", response.text)
    return text.strip()


def content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_state(state_path: Path) -> str | None:
    if not state_path.exists():
        return None
    try:
        return json.loads(state_path.read_text(encoding="utf-8")).get("hash")
    except (json.JSONDecodeError, OSError):
        return None


def save_state(state_path: Path, url: str, digest: str) -> None:
    state_path.write_text(
        json.dumps({"url": url, "hash": digest}, indent=2), encoding="utf-8"
    )


def notify_telegram(message: str) -> bool:
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        return False
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    response = requests.post(url, json={"chat_id": chat_id, "text": message}, timeout=15)
    response.raise_for_status()
    return True


def notify_email(subject: str, body: str) -> bool:
    host = os.environ.get("SMTP_HOST")
    user = os.environ.get("SMTP_USER")
    password = os.environ.get("SMTP_PASSWORD")
    to_addr = os.environ.get("EMAIL_TO")
    if not (host and user and password and to_addr):
        return False
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = os.environ.get("EMAIL_FROM", user)
    msg["To"] = to_addr
    msg.set_content(body)
    port = int(os.environ.get("SMTP_PORT", "587"))
    with smtplib.SMTP(host, port, timeout=20) as smtp:
        smtp.starttls()
        smtp.login(user, password)
        smtp.send_message(msg)
    return True


def notify(url: str, dry_run: bool) -> None:
    message = f"Website changed: {url}"
    if dry_run:
        print(f"[dry-run] Would notify: {message}")
        return
    sent = False
    for sender in (notify_telegram,):
        try:
            if sender(message):
                print("Notified via Telegram.")
                sent = True
        except Exception as exc:  # noqa: BLE001 - keep the other channel working
            print(f"Telegram notification failed: {exc}", file=sys.stderr)
    try:
        if notify_email("Website changed", message):
            print("Notified via email.")
            sent = True
    except Exception as exc:  # noqa: BLE001 - report, don't crash the check
        print(f"Email notification failed: {exc}", file=sys.stderr)
    if not sent:
        print(f"No notification channel configured. Change detected: {url}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True, help="URL to monitor")
    parser.add_argument("--state", default=".monitor_state.json",
                        help="State file storing the last hash")
    parser.add_argument("--dry-run", action="store_true",
                        help="Report changes without sending notifications")
    args = parser.parse_args()

    state_path = Path(args.state)
    try:
        text = fetch_text(args.url)
    except requests.RequestException as exc:
        print(f"Failed to fetch {args.url}: {exc}", file=sys.stderr)
        return 1

    digest = content_hash(text)
    previous = load_state(state_path)
    if previous is None:
        save_state(state_path, args.url, digest)
        print(f"First run: recorded hash for {args.url} (no previous state to compare).")
        return 0
    if digest == previous:
        print(f"No change: {args.url}")
        return 0

    print(f"Changed: {args.url}")
    notify(args.url, args.dry_run)
    save_state(state_path, args.url, digest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
