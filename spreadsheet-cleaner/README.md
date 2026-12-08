# Spreadsheet Cleaner

Cleans, de-duplicates, and merges CSV / Excel files.

[中文 README](README_zh.md)

## Install

```bash
pip install -r requirements.txt
```

Requires Python 3.10+.

## Usage

```bash
# Clean one file
python cleaner.py input.csv --output cleaned.csv

# Merge two files, de-duplicating on the email column
python cleaner.py a.csv b.csv --output merged.csv --on email

# Clean an Excel file (output is always CSV)
python cleaner.py input.xlsx --output cleaned.csv
```

## What it does

- Normalises column names to `snake_case` (`"First Name"` → `first_name`)
- Strips leading/trailing whitespace from text cells
- Drops fully empty rows and duplicate rows
- With `--on <column>`, de-duplicates on those columns only, keeping the first row

## Example

`examples/sample_messy.csv` is a small messy file (duplicate rows, extra spaces, inconsistent column names) you can try it on:

```bash
python cleaner.py examples/sample_messy.csv --output cleaned.csv
```
