from __future__ import annotations

from src.filter import _is_ai_project, filter_ai_projects
from src.models import Project


def _make_project(name: str = "owner/repo", description: str = "") -> Project:
    return Project(
        name=name,
        url=f"https://github.com/{name}",
        description=description,
        language="Python",
        stars_total=0,
        stars_today=0,
    )


class TestIsAiProject:
    def test_matches_keyword_in_description(self) -> None:
        project = _make_project(description="An LLM-based code assistant")
        assert _is_ai_project(project, ["llm"]) is True

    def test_matches_keyword_in_name(self) -> None:
        project = _make_project(name="owner/gpt-tools")
        assert _is_ai_project(project, ["gpt"]) is True

    def test_no_match_returns_false(self) -> None:
        project = _make_project(name="owner/web-framework", description="A fast HTTP router")
        assert _is_ai_project(project, ["llm", "gpt", "transformer"]) is False

    def test_case_insensitive_match(self) -> None:
        project = _make_project(description="Built with PyTorch and CUDA")
        assert _is_ai_project(project, ["pytorch"]) is True

    def test_empty_keywords_never_matches(self) -> None:
        project = _make_project(description="An LLM-based assistant")
        assert _is_ai_project(project, []) is False


class TestFilterAiProjects:
    def test_returns_only_matching_projects(self, ai_project: Project, non_ai_project: Project) -> None:
        result = filter_ai_projects([ai_project, non_ai_project])
        assert len(result) == 1
        assert result[0].name == "openai/gpt-researcher"

    def test_empty_input_returns_empty(self) -> None:
        assert filter_ai_projects([]) == []

    def test_no_matches_returns_empty(self, non_ai_project: Project) -> None:
        assert filter_ai_projects([non_ai_project]) == []

    def test_all_match_returns_all(self, ai_project: Project) -> None:
        projects = [ai_project, _make_project(description="Train a transformer model")]
        result = filter_ai_projects(projects)
        assert len(result) == 2

    def test_custom_keywords_override_defaults(self, non_ai_project: Project) -> None:
        result = filter_ai_projects([non_ai_project], keywords=["web-framework"])
        assert len(result) == 1

    def test_preserves_order(self) -> None:
        projects = [
            _make_project("a/llm-tool", "llm"),
            _make_project("b/gpt-thing", "gpt"),
            _make_project("c/other", "nothing"),
            _make_project("d/rag-app", "rag"),
        ]
        result = filter_ai_projects(projects)
        assert [p.name for p in result] == ["a/llm-tool", "b/gpt-thing", "d/rag-app"]
