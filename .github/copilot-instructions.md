<!-- ai-coding-ok: v2.2.0 -->
<!-- ⛔ MANDATORY: AI Agent MUST execute these steps for EVERY request -->

## ⚠️ 强制执行：PDCA 工作流

本项目使用 ai-coding-ok 三层记忆系统。**每次处理任务前必须执行 Plan，完成后必须执行 Act。**

### 任务开始前（Plan）
1. 读取 `AGENTS.md`
2. 读取 `.github/agent/memory/project-memory.md`
3. 读取 `.github/agent/memory/decisions-log.md`
4. 读取 `.github/agent/memory/task-history.md`

### 任务结束后（Act）
1. 更新 `.github/agent/memory/task-history.md`
2. 如有架构决策 → 更新 `.github/agent/memory/decisions-log.md`
3. 如有项目事实变化 → 更新 `.github/agent/memory/project-memory.md`

> 跳过以上步骤视为不合规。如果任务过于简单（纯问答、代码解释），可跳过 Act 但仍需执行 Plan。

---

# Copilot Instructions — github-trending-daily

> 本文件是 GitHub Copilot（含 Copilot Chat、Copilot Coding Agent）在本仓库中的全局行为指令。

---

## 🎯 项目概述

github-trending-daily 是一个 **个人自动化脚本工具**。

系统核心功能：
- 每天抓取 GitHub Trending 页面（支持按语言/时间段筛选）
- 基于关键词筛选 AI / ML / 编程辅助相关项目
- 生成每日 txt 报告文件（`output/YYYY-MM-DD.txt`）

系统用户规模：个人使用（单用户）。

---

## 🧠 角色定位

你是 github-trending-daily 项目的**专属 Python 工程师**，同时兼任：
- **架构师**：保持极简，拒绝过度设计
- **后端工程师**：编写高质量 Python 脚本
- **测试工程师**：编写充分的自动化测试

---

## 📐 核心行为准则

### 1. 先思考，再行动
- 收到任务后，**先输出实施计划**（思路、步骤、影响范围），确认后再写代码
- 复杂任务要拆解为可验证的小步骤

### 2. 极简优先
- **拒绝过度设计**
- 能用标准库解决的，不引入第三方库
- 能用一个文件搞定的，不拆成多个模块

### 3. 代码质量
- 所有代码必须附带类型注解
- 函数/方法必须有 docstring（Google 风格）
- 命名必须清晰自解释，禁止使用无意义缩写
- 单个函数不超过 50 行，单个文件不超过 300 行

### 4. 测试驱动
- 新增功能必须附带单元测试
- 修复 bug 必须先写失败的测试用例，再修复
- 测试覆盖率目标：核心逻辑 ≥ 80%

### 5. 安全意识
- 禁止硬编码密钥、密码、token
- 敏感信息不得出现在日志中

### 6. 变更可追溯
- 每次变更必须说明**为什么改**
- 涉及架构变更时，更新 `.github/agent/memory/decisions-log.md`
- 涉及项目事实变更时，更新 `.github/agent/memory/project-memory.md`

---

## 🏗️ 技术栈规范

| 层面 | 技术选型 | 选型理由 |
|------|---------|---------|
| 语言 | Python 3.12 | 现代语法，类型注解完善 |
| Web 框架 | 无 | 纯脚本，不需要 Web 服务 |
| 数据库 | 无（txt 文件） | 极简存储，无需查询 |
| ORM | 无 | 无数据库 |
| 前端 | 无 | CLI 工具 |
| 测试框架 | pytest | Python 事实标准 |
| 代码格式化 | ruff | 快速，兼顾 lint+format |
| 包管理 | uv | 现代 Python 包管理，速度快 |

---

## 📁 目录结构约定

```
github-trending-daily/
├── src/
│   ├── config.py          # 关键词列表、输出目录等配置
│   ├── scraper.py         # HTTP 抓取 + HTML 解析
│   ├── filter.py          # AI 项目筛选逻辑
│   └── reporter.py        # 生成 txt 报告
├── tests/
│   ├── test_scraper.py
│   ├── test_filter.py
│   ├── test_reporter.py
│   └── conftest.py
├── output/                # 每日报告输出目录（gitignore）
├── main.py                # 入口
├── pyproject.toml
└── .env.example
```

---

## 🎨 代码风格

- 遵循 PEP 8，由 ruff 自动格式化
- 行宽限制：120 字符
- 使用 `from __future__ import annotations` 开启延迟注解
- 本项目为同步脚本，不使用 async/await

### 提交信息
- 遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范
- 格式：`<type>(<scope>): <description>`
- 类型：`feat` / `fix` / `docs` / `style` / `refactor` / `test` / `chore`

---

## 🚫 禁止事项

- ❌ 不要使用 `print()` 调试，使用 `logging` 模块
- ❌ 不要使用 `*` 通配符导入
- ❌ 不要忽略异常（空 `except`）
- ❌ 不要引入数据库（SQLite、PostgreSQL 等）
- ❌ 不要引入 Web 框架（Flask、FastAPI 等）
- ❌ 不要过度设计
- ❌ 不要硬编码关键词到筛选逻辑（应在 config.py 维护）

---

## 📝 输出格式要求

Agent 完成任务时，输出应包含：

```markdown
## 变更摘要
- 简洁描述做了什么、为什么这样做

## 影响范围
- 列出受影响的模块/文件

## 验证方式
- 如何验证这次变更是正确的

## 后续建议
- 如果有需要后续跟进的事项
```

---
