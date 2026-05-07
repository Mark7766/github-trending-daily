from __future__ import annotations

import pytest

from src.models import Project

MOCK_HTML_WITH_AI = """
<html><body>
<article class="Box-row">
  <h2 class="h3 lh-condensed">
    <a href="/openai/gpt-researcher">
      <span class="text-normal">openai / </span>gpt-researcher
    </a>
  </h2>
  <p class="col-9 color-fg-muted my-1 pr-4">GPT-based autonomous research agent for LLM</p>
  <div class="f6 color-fg-muted mt-2">
    <span class="d-inline-block ml-0 mr-3">12,345</span>
    <span class="d-inline-block ml-0 mr-3">
      <span itemprop="programmingLanguage">Python</span>
    </span>
    <span class="d-inline-block float-sm-right">1,234 stars today</span>
  </div>
</article>
<article class="Box-row">
  <h2 class="h3 lh-condensed">
    <a href="/some/web-framework">
      <span class="text-normal">some / </span>web-framework
    </a>
  </h2>
  <p class="col-9 color-fg-muted my-1 pr-4">A fast web framework for building APIs</p>
  <div class="f6 color-fg-muted mt-2">
    <span class="d-inline-block ml-0 mr-3">5,678</span>
    <span class="d-inline-block ml-0 mr-3">
      <span itemprop="programmingLanguage">Go</span>
    </span>
    <span class="d-inline-block float-sm-right">89 stars today</span>
  </div>
</article>
</body></html>
"""

MOCK_HTML_EMPTY = "<html><body></body></html>"


@pytest.fixture
def ai_project() -> Project:
    return Project(
        name="openai/gpt-researcher",
        url="https://github.com/openai/gpt-researcher",
        description="GPT-based autonomous research agent for LLM",
        language="Python",
        stars_total=12345,
        stars_today=1234,
    )


@pytest.fixture
def non_ai_project() -> Project:
    return Project(
        name="some/web-framework",
        url="https://github.com/some/web-framework",
        description="A fast web framework for building APIs",
        language="Go",
        stars_total=5678,
        stars_today=89,
    )
