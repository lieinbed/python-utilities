# python-utilities

一组小巧实用的 Python 工具，用于自动化、数据整理和网站监控。面向自由职业接单：每个工具独立成篇、有文档、一条命令就能跑。

**Python：** 3.10+（在 Python 3.12 上开发和测试）

[English README](README.md)

## 工具

| 工具 | 功能 | 运行方式 |
| --- | --- | --- |
| [web-scraper](web-scraper/) | 从公开演示网站抓取名言，保存为 CSV | `python scraper.py --pages 2 --output quotes.csv` |
| [spreadsheet-cleaner](spreadsheet-cleaner/) | 清洗、去重、合并 CSV / Excel 文件 | `python cleaner.py examples/sample_messy.csv --output cleaned.csv` |
| [website-monitor](website-monitor/) | 检查网页是否变化，变化时发通知（Telegram 或邮件） | `python monitor.py --url https://example.com --dry-run` |

每个文件夹都有自己的中文 `README_zh.md`（含完整用法）和 `requirements.txt`。

## 快速上手

```bash
git clone https://github.com/lieinbed/python-utilities.git
cd python-utilities

# 示例：抓 2 页名言
cd web-scraper
pip install -r requirements.txt
python scraper.py --pages 2 --output quotes.csv
```

## 说明

- 仓库里不含任何 API 密钥、账号密码或个人信息。监控工具的通知凭证只从环境变量读取，见 `website-monitor/.env.example`。
- 爬虫的目标网站是 `quotes.toscrape.com`，一个专门用来练习爬虫的公开网站。实际生产中爬取任何网站前，请先查看该站的 `robots.txt` 和使用条款。
- 欢迎提 issue 和贡献代码。
