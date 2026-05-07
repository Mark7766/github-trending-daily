<!-- ai-coding-ok: v2.2.0 -->
# AGENTS.md — github-trending-daily

## ⚠️ AI Agent 必读规范（每次任务必须执行）

本项目使用 [ai-coding-ok](https://github.com/Mark7766/ai-coding-ok) 三层记忆系统。**在执行任何任务之前，必须完成以下步骤：**

### Plan 阶段（强制，任务开始前）
1. 读取 `.github/agent/memory/project-memory.md` — 了解项目事实和架构约束
2. 读取 `.github/agent/memory/decisions-log.md` — 了解历史技术决策
3. 读取 `.github/agent/memory/task-history.md` — 了解近期任务上下文

### Act 阶段（强制，任务结束后）
1. 更新 `.github/agent/memory/task-history.md` — 记录本次任务摘要
2. 如有架构决策变化 → 更新 `.github/agent/memory/decisions-log.md`
3. 如有项目事实变化 → 更新 `.github/agent/memory/project-memory.md`

> ⛔ 以上步骤不可跳过。若在使用 superpowers brainstorming / writing-plans，
> 在调用这些 skill **之前**先完成 Plan 阶段，**结束后**完成 Act 阶段。

---

## 项目概述

github-trending-daily 是一个 **个人自动化脚本工具**。每天自动抓取 GitHub Trending 榜单，筛选 AI 编程相关项目，生成每日 txt 报告文件，供个人快速了解 AI 开发动态。

## 系统架构与数据流

```
定时触发（cron / 手动执行）
        │
        ▼
  src/scraper.py ──▶ GitHub Trending 页面 (HTTPS)
        │
        ▼
  src/filter.py ── AI 关键词匹配筛选
        │
        ▼
  src/reporter.py ── 生成 output/YYYY-MM-DD.txt
```

- **`main.py`** — 入口文件，串联抓取 → 筛选 → 生成报告
- **`src/scraper.py`** — HTTP 请求 GitHub Trending 页面并解析 HTML
- **`src/filter.py`** — 基于关键词判断项目是否属于 AI/ML/编程辅助类
- **`src/reporter.py`** — 将筛选结果格式化写入每日 txt 文件

## 常用命令

```bash
# 安装 & 运行
uv sync
uv run python main.py

# 测试
uv run pytest
uv run pytest --cov=src --cov-report=term-missing

# 代码检查 & 格式化
uv run ruff check src tests
uv run ruff format src tests

# 构建 / 部署
# 无构建步骤；部署方式为 cron job 或手动执行
```

## 约定与模式

- **所有文件** 开头必须有 `from __future__ import annotations`。
- **同步脚本**：本项目为一次性运行脚本，不使用 async/await（httpx 用同步客户端）。
- **日志**：使用 `logging.getLogger(__name__)`，禁止 `print()`。
- **配置**：关键词列表、输出目录等通过 `src/config.py` 集中管理，禁止散落硬编码。
- **输出文件**：每日一个文件，路径为 `output/YYYY-MM-DD.txt`，目录不存在时自动创建。
- **无数据库**：结果仅存储为本地 txt 文件，不引入任何数据库。

## 测试模式

```python
# 时间相关测试使用 freezegun
from freezegun import freeze_time

@freeze_time("2026-05-07")
def test_reporter_filename():
    ...

# HTTP 请求使用 respx 或 unittest.mock 模拟，不发送真实网络请求
```

## 重要约束

- **禁止重量级依赖** — 禁止引入 Django、Flask、SQLAlchemy 等与本项目无关的框架
- **敏感数据** — 无 API Key；若未来需要 GitHub Token，通过环境变量管理
- **数据库迁移** — 无数据库，不适用
- **代码限制** — 行宽 120 字符，单函数不超过 50 行，单文件不超过 300 行
