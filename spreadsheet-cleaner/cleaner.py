#!/usr/bin/env python3
"""Spreadsheet cleaner: clean, de-duplicate, and merge CSV / Excel files.

- Normalises column names to snake_case
- Strips whitespace from text cells and drops fully empty rows
- Drops duplicate rows (optionally only on selected columns)
- Merges several files with the same columns into one output

Usage:
    python cleaner.py input.csv --output cleaned.csv
    python cleaner.py a.csv b.csv --output merged.csv --on email
    python cleaner.py input.xlsx --output cleaned.csv
"""

from __future__ import annotations

import argparse
import re
import sys

import pandas as pd


def normalise_column(name: str) -> str:
    name = name.strip().lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name.strip("_")


def load(path: str) -> pd.DataFrame:
    if path.lower().endswith((".xlsx", ".xls")):
        return pd.read_excel(path)
    return pd.read_csv(path)


def clean(df: pd.DataFrame, dedupe_on: list[str] | None) -> pd.DataFrame:
    df = df.copy()
    df.columns = [normalise_column(str(c)) for c in df.columns]
    # Merging a raw file with an already-cleaned one can create duplicate
    # columns after normalisation (e.g. "First Name" and "first_name").
    df = df.loc[:, ~df.columns.duplicated()]
    # Strip whitespace from text cells.
    df = df.map(lambda v: v.strip() if isinstance(v, str) else v)
    # Empty strings count as missing, so all-empty rows can be dropped.
    df = df.replace(r"^\s*$", pd.NA, regex=True)
    df = df.dropna(how="all")
    before = len(df)
    if dedupe_on:
        missing = [c for c in dedupe_on if c not in df.columns]
        if missing:
            print(f"Warning: dedupe column(s) not found: {', '.join(missing)}", file=sys.stderr)
            dedupe_on = [c for c in dedupe_on if c in df.columns]
        if dedupe_on:
            df = df.drop_duplicates(subset=dedupe_on, keep="first")
    else:
        df = df.drop_duplicates(keep="first")
    print(f"Rows: {before} -> {len(df)} ({before - len(df)} duplicates/empty removed)")
    return df


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", help="Input CSV or Excel file(s)")
    parser.add_argument("--output", required=True, help="Output CSV path")
    parser.add_argument("--on", nargs="+", default=None,
                        help="Column(s) to de-duplicate on (default: whole row)")
    args = parser.parse_args()

    frames = []
    for path in args.inputs:
        try:
            frames.append(load(path))
        except Exception as exc:  # noqa: BLE001 - report the file and stop
            print(f"Failed to read {path}: {exc}", file=sys.stderr)
            return 1

    merged = pd.concat(frames, ignore_index=True) if len(frames) > 1 else frames[0]
    cleaned = clean(merged, args.on)
    cleaned.to_csv(args.output, index=False, encoding="utf-8")
    print(f"Saved {len(cleaned)} rows x {len(cleaned.columns)} columns to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
