# 网页爬虫

从公开演示网站（`quotes.toscrape.com`）抓取名言，保存为 CSV。

[English README](README.md)

## 安装

```bash
pip install -r requirements.txt
```

需要 Python 3.10+。

## 用法

```bash
python scraper.py --pages 2 --output quotes.csv
```

参数：

- `--url` — 要抓取的起始网址（默认：`https://quotes.toscrape.com`）
- `--pages` — 最多跟进几页（默认：`2`）
- `--output` — 输出 CSV 路径（默认：`quotes.csv`）

## 输出

CSV 有三列：

| text | author | tags |
| --- | --- | --- |
| “The world as we have created it...” | Albert Einstein | change; deep-thoughts; thinking; world |

## 说明

目标网站是专门用来练习爬虫的。实际生产中爬取任何网站前，请先查看该站的 `robots.txt` 和使用条款，并保持合理的请求频率。
