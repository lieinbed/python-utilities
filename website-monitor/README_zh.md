# 网站监控

检查网页是否变化，变化时通知你。

[English README](README.md)

## 安装

```bash
pip install -r requirements.txt
```

需要 Python 3.10+。试用不需要任何通知凭证。

## 用法

```bash
# 第一次运行，记录网页当前状态
python monitor.py --url https://example.com --dry-run

# 之后运行，与记录的状态对比
python monitor.py --url https://example.com --dry-run
```

参数：

- `--url` — 要监控的网址（必填）
- `--state` — 保存上次哈希值的状态文件（默认：`.monitor_state.json`）
- `--dry-run` — 只报告变化，不发通知

定时运行，例如用 cron 每小时检查一次：

```
0 * * * * cd /path/to/website-monitor && python monitor.py --url https://example.com
```

## 通知

凭证用环境变量设置（不要提交到仓库）：

```bash
# Telegram
export TELEGRAM_BOT_TOKEN="..."
export TELEGRAM_CHAT_ID="..."

# 邮件（SMTP）
export SMTP_HOST="smtp.example.com"
export SMTP_PORT="587"
export SMTP_USER="you@example.com"
export SMTP_PASSWORD="..."
export EMAIL_TO="you@example.com"
# EMAIL_FROM 默认等于 SMTP_USER
```

如果用了能加载 `.env` 文件的工具，可以把 `.env.example` 复制为 `.env` 再填。没有配置任何通知渠道时，变化会直接打印到终端。
