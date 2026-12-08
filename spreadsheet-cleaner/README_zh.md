# 表格自动整理

清洗、去重、合并 CSV / Excel 文件。

[English README](README.md)

## 安装

```bash
pip install -r requirements.txt
```

需要 Python 3.10+。

## 用法

```bash
# 整理单个文件
python cleaner.py input.csv --output cleaned.csv

# 合并两个文件，按 email 列去重
python cleaner.py a.csv b.csv --output merged.csv --on email

# 整理 Excel 文件（输出始终为 CSV）
python cleaner.py input.xlsx --output cleaned.csv
```

## 做了什么

- 列名统一成 `snake_case`（`"First Name"` → `first_name`）
- 去掉文本单元格首尾空白
- 删除全空行和重复行
- 用 `--on <列名>` 时，只按这些列去重，保留第一次出现的行

## 示例

`examples/sample_messy.csv` 是一个故意弄脏的小样例（有重复行、多余空格、列名不统一），可以拿它试手：

```bash
python cleaner.py examples/sample_messy.csv --output cleaned.csv
```
