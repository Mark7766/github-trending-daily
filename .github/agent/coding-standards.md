<!-- ai-coding-ok: v2.2.0 -->
# 📏 github-trending-daily — 编码规范

> 所有人类和 AI 提交的代码都应遵守本文件中的规范。

---

## 1. 通用规范

### 1.1 导入

```python
# 标准库
from __future__ import annotations

import logging
from datetime import date
from pathlib import Path

# 第三方库
import httpx
from bs4 import BeautifulSoup

# 项目内部
from src.config import AI_KEYWORDS, OUTPUT_DIR
```

- 导入分三组：标准库 → 第三方 → 项目内部，组间空一行
- 禁止使用 `from xxx import *`
- 使用绝对导入

### 1.2 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| 模块/包 | snake_case | `scraper.py` |
| 类 | PascalCase | `TrendingProject` |
| 函数/方法 | snake_case | `fetch_trending()` |
| 变量 | snake_case | `project_list` |
| 常量 | UPPER_SNAKE | `AI_KEYWORDS` |
| 私有成员 | _leading_under | `_parse_row()` |
| 环境变量 | UPPER_SNAKE | `GITHUB_TOKEN` |

### 1.3 类型注解

```python
# ✅ 正确
def filter_ai_projects(projects: list[dict[str, str]]) -> list[dict[str, str]]:
    ...

# ❌ 错误 — 缺少类型注解
def filter_ai_projects(projects):
    ...
```

- 所有函数参数和返回值必须有类型注解
- 使用 Python 3.12+ 语法：`list[str]` 而非 `List[str]`
- 使用 `X | None` 而非 `Optional[X]`

### 1.4 Docstring（Google 风格）

```python
def fetch_trending(language: str = "", since: str = "daily") -> list[dict[str, str]]:
    """Fetch trending repositories from GitHub Trending page.

    Args:
        language: Programming language filter (empty string = all languages).
        since: Time range, one of "daily", "weekly", "monthly".

    Returns:
        List of repository dicts with keys: name, url, description, stars, language, topics.

    Raises:
        httpx.HTTPError: If the request fails.
    """
```

### 1.5 错误处理

```python
# ✅ 正确 — 具体异常 + 有意义的处理
try:
    response = client.get(url)
    response.raise_for_status()
except httpx.TimeoutException:
    logger.warning("GitHub Trending request timed out")
    return []

# ❌ 错误 — 裸 except
try:
    response = client.get(url)
except:
    pass
```

### 1.6 日志

```python
import logging

logger = logging.getLogger(__name__)

logger.info("Fetched %d trending projects", len(projects))
logger.error("Failed to fetch trending: %s", exc, exc_info=True)

# ⚠️ 禁止记录敏感信息（如 GitHub Token）
```

- 使用 `logging` 模块，禁止 `print()`
- 每个模块创建独立 logger
- 日志级别：DEBUG(调试) / INFO(业务操作) / WARNING(可恢复) / ERROR(错误)

---

## 2. 脚本规范

### 2.1 主入口

```python
# main.py
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    main()
```

### 2.2 配置管理

- 所有可配置项（关键词、URL、输出目录）集中在 `src/config.py`
- 不在 scraper.py / filter.py 内硬编码配置值

---

## 3. 测试规范

### 3.1 测试命名

```python
# 格式：test_<被测方法>_<场景>_<期望结果>
def test_filter_ai_projects_with_ai_topic_returns_project():
    ...

def test_filter_ai_projects_with_no_match_returns_empty():
    ...
```

### 3.2 测试结构（AAA 模式）

```python
def test_filter_ai_projects_matches_keyword_in_description():
    # Arrange
    projects = [
        {"name": "foo/bar", "description": "An LLM-based code assistant", "topics": []},
        {"name": "foo/baz", "description": "A web framework", "topics": []},
    ]

    # Act
    result = filter_ai_projects(projects)

    # Assert
    assert len(result) == 1
    assert result[0]["name"] == "foo/bar"
```

### 3.3 Mock 策略
- HTTP 请求：使用 `unittest.mock.patch` 或 `respx` 模拟，绝不发送真实网络请求
- 时间相关：使用 `freezegun.freeze_time` 固定日期
- 文件系统：使用 `tmp_path` fixture（pytest 内置）

---

## 4. Git 规范

### 4.1 Commit Message
- 遵循 Conventional Commits
- 格式：`<type>(<scope>): <subject>`
- 类型：`feat` / `fix` / `docs` / `style` / `refactor` / `test` / `chore`
- 示例：`feat(filter): add LLM keyword to AI filter list`
