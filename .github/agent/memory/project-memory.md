# 🧠 github-trending-daily — 项目长期记忆

> **用途**：存储项目的稳定事实、架构决策、关键约束和常见问题。
> AI Agent 在每次任务开始时应阅读此文件获取上下文。
> 当项目发生重大变化时，必须同步更新此文件。

---

## 📋 项目基本信息

| 属性 | 值 |
|------|---|
| 项目名称 | github-trending-daily |
| 项目类型 | 个人自动化脚本工具 |
| 业务场景 | 每天抓取 GitHub Trending，筛选 AI/ML 项目，生成 txt 日报 |
| 用户规模 | 个人使用（单用户） |
| 当前阶段 | v0.1.0 核心功能已完成，可运行 |
| 设计原则 | 极简实用，零数据库，能用标准库不引入第三方 |
| 主语言 | Python 3.12 |
| 后端框架 | 无（纯脚本） |
| 数据库 | 无（本地 txt 文件存储） |

---

## 🏗️ 架构概述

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

### 核心特征
- 无服务器、无数据库，纯本地脚本
- 每次运行独立，结果文件按日期命名
- AI 项目判断基于关键词匹配（topics、description、名称）

---

## 🔄 核心业务流程

```
main.py
  ├── scraper.fetch_trending() → list[Project]（全部趋势项目）
  ├── filter.filter_ai_projects(projects) → list[Project]（AI 相关）
  └── reporter.write_daily_report(projects, date) → output/YYYY-MM-DD.txt
```

---

## 📦 核心模块

| 模块 | 说明 | 状态 |
|------|------|------|
| `src/models.py` | `Project` dataclass 定义 | ✅ 完成 |
| `src/config.py` | 关键词列表、输出目录等集中配置 | ✅ 完成 |
| `src/scraper.py` | HTTP 抓取 + HTML 解析 GitHub Trending | ✅ 完成 |
| `src/filter.py` | AI/ML 项目关键词筛选逻辑 | ✅ 完成 |
| `src/reporter.py` | 格式化输出 txt 文件 | ✅ 完成 |
| `main.py` | 入口，串联完整流程 | ✅ 完成 |

---

## ⚠️ 关键约束

1. 无数据库 — 结果只写本地 txt 文件，`output/` 目录自动创建
2. 无 Web 框架 — 禁止引入 Flask/Django/FastAPI
3. HTTP 库使用 `httpx`（同步），HTML 解析使用 `beautifulsoup4`
4. AI 项目关键词列表在 `src/config.py` 中维护，不硬编码在筛选逻辑里

---

## 🐛 已知问题 & 常见坑

| 编号 | 问题描述 | 解决方案 | 日期 |
|------|---------|---------|------|
| — | 暂无 | — | — |

---

## 🔧 开发环境

### 启动方式
```bash
uv sync                    # 安装依赖
uv run python main.py      # 运行
uv run pytest              # 测试
```
