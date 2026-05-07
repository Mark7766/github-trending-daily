<!-- ai-coding-ok: v2.2.0 -->
# 🔄 github-trending-daily — Agent 工作流指南

> 定义 AI Agent 在不同场景下的标准工作流程。

---

## 场景 1：实现新功能（Feature）

```
Step 1: 理解需求
  ├── 阅读 Issue 描述和验收标准
  ├── 阅读 project-memory.md 获取上下文
  ├── 确认功能是否符合项目原则（极简、无数据库）
  └── 如有不明确之处，列出假设并确认

Step 2: 设计方案
  ├── 确定涉及的模块（scraper / filter / reporter / config）
  ├── 选择最简实现方案
  └── 评估对已有功能的影响

Step 3: 实现
  ├── 修改/创建对应模块
  ├── 更新 src/config.py（如有新配置项）
  └── 确保 main.py 入口正确串联

Step 4: 测试
  ├── 编写单元测试（mock HTTP 请求）
  ├── 编写边界测试（空列表、无匹配、网络超时）
  └── 运行全部测试确认无回归

Step 5: 收尾 ⚠️ 不可跳过
  ├── 更新 task-history.md ← 必须
  ├── 如有架构决策 → 更新 decisions-log.md
  ├── 如有项目事实变化 → 更新 project-memory.md
  └── 提交代码（Conventional Commits 格式）
```

---

## 场景 2：修复 Bug（Fix）

```
Step 1: 复现
  ├── 理解 Bug 描述和复现步骤
  └── 编写一个失败的测试用例来复现 Bug

Step 2: 定位
  ├── 分析错误日志/堆栈
  ├── 追踪代码调用链（main → scraper/filter/reporter）
  └── 确定根因（root cause）

Step 3: 修复
  ├── 修复代码
  ├── 确保之前失败的测试通过
  └── 检查是否有类似问题需一并修复

Step 4: 验证
  ├── 运行全部测试
  └── 确认无副作用

Step 5: 收尾 ⚠️ 不可跳过
  ├── 更新 task-history.md ← 必须
  └── 如果是常见坑 → 更新 project-memory.md
```

---

## 场景 3：更新 AI 关键词列表

```
Step 1: 确认需要新增/删除的关键词
  └── 说明理由（为什么这个词能标识 AI 项目）

Step 2: 修改 src/config.py
  └── 更新 AI_KEYWORDS 列表

Step 3: 验证
  ├── 运行 test_filter.py 确认无回归
  └── 可选：本地运行 main.py 查看筛选结果变化

Step 4: 收尾 ⚠️ 不可跳过
  └── 更新 task-history.md ← 必须
```

---

## 场景 4：调整报告输出格式

```
Step 1: 明确新格式要求
  └── 确认字段、排版、编码等细节

Step 2: 修改 src/reporter.py
  └── 更新格式化逻辑

Step 3: 测试
  ├── 更新 test_reporter.py 中的期望输出
  └── 运行测试

Step 4: 收尾 ⚠️ 不可跳过
  └── 更新 task-history.md ← 必须
```

---

## 场景 5：部署与发布（定时运行）

```
Step 1: 确认运行方式
  ├── 方式 A：本地 cron job（macOS launchd / Linux crontab）
  └── 方式 B：GitHub Actions workflow（定时触发）

Step 2: 部署检查清单
  ├── uv sync 确保依赖安装
  ├── output/ 目录权限可写
  ├── 网络可访问 github.com
  └── 测试通过
```
