# 📝 github-trending-daily — 技术决策日志 (ADR)

> **用途**：记录项目中的每个重要技术决策，使决策可追溯、可理解。
> 格式参考 [Architecture Decision Records](https://adr.github.io/)。

---

## ADR 模板

复制以下模板记录新决策：

```markdown
### ADR-{编号}: {标题}

- **日期**：YYYY-MM-DD
- **状态**：✅ 已采纳 / ❌ 已废弃 / 🔄 已替代
- **决策者**：{人员/Agent}

#### 背景
> 为什么需要做这个决策？遇到了什么问题？

#### 方案对比

| 方案 | 优点 | 缺点 |
|------|------|------|
| 方案 A | ... | ... |
| 方案 B | ... | ... |

#### 决策
> 选择了哪个方案？

#### 理由
> 为什么选这个方案？

#### 影响
> 这个决策会影响什么？
```

---

## 决策记录

### ADR-001: 使用本地 txt 文件存储，而非数据库

- **日期**：2026-05-07
- **状态**：✅ 已采纳
- **决策者**：用户 + AI Agent（初始化时）

#### 背景
> 项目为个人日报工具，单用户使用，无并发需求，无历史查询需求。

#### 方案对比

| 方案 | 优点 | 缺点 |
|------|------|------|
| 本地 txt 文件 | 零依赖、可直接阅读、无需迁移 | 不支持查询/历史聚合 |
| SQLite | 支持查询 | 引入 ORM 复杂度，对个人日报过度设计 |

#### 决策
> 选择 **本地 txt 文件**，每日一个文件，路径 `output/YYYY-MM-DD.txt`。

#### 理由
> 个人工具极简优先，txt 文件打开即看，无需任何工具依赖。

#### 影响
> reporter.py 负责创建 output/ 目录并写入文件；无数据库迁移问题。

---

### ADR-002: 使用 httpx（同步）+ beautifulsoup4 抓取解析

- **日期**：2026-05-07
- **状态**：✅ 已采纳
- **决策者**：AI Agent（初始化时）

#### 背景
> 需要 HTTP 请求 GitHub Trending 页面并解析 HTML 提取项目信息。

#### 方案对比

| 方案 | 优点 | 缺点 |
|------|------|------|
| httpx + beautifulsoup4 | 现代 API、同步简单、html.parser 无需额外依赖 | — |
| requests + lxml | 成熟稳定 | lxml 需要 C 编译，跨平台安装偶有问题 |
| Playwright/Selenium | 支持 JS 渲染 | 过重，GitHub Trending 为静态 HTML |

#### 决策
> 选择 **httpx（同步客户端）+ beautifulsoup4（html.parser）**。

#### 理由
> GitHub Trending 页面是服务端渲染的静态 HTML，无需 JS 执行。httpx 比 requests 更现代，API 更一致。

#### 影响
> 依赖：`httpx`, `beautifulsoup4`（pyproject.toml）。
