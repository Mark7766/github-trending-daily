from __future__ import annotations

from unittest.mock import MagicMock, patch

import httpx

from src.scraper import _parse_count, _parse_trending_page, fetch_trending
from tests.conftest import MOCK_HTML_EMPTY, MOCK_HTML_WITH_AI


class TestParseCount:
    def test_plain_integer(self) -> None:
        assert _parse_count("1234") == 1234

    def test_comma_separated(self) -> None:
        assert _parse_count("1,234") == 1234

    def test_k_suffix(self) -> None:
        assert _parse_count("1.2k") == 1200

    def test_invalid_returns_zero(self) -> None:
        assert _parse_count("abc") == 0

    def test_empty_returns_zero(self) -> None:
        assert _parse_count("") == 0


class TestParseTrendingPage:
    def test_parses_project_name(self) -> None:
        projects = _parse_trending_page(MOCK_HTML_WITH_AI)
        assert any(p.name == "openai/gpt-researcher" for p in projects)

    def test_parses_project_url(self) -> None:
        projects = _parse_trending_page(MOCK_HTML_WITH_AI)
        ai_proj = next(p for p in projects if p.name == "openai/gpt-researcher")
        assert ai_proj.url == "https://github.com/openai/gpt-researcher"

    def test_parses_description(self) -> None:
        projects = _parse_trending_page(MOCK_HTML_WITH_AI)
        ai_proj = next(p for p in projects if p.name == "openai/gpt-researcher")
        assert "LLM" in ai_proj.description

    def test_parses_language(self) -> None:
        projects = _parse_trending_page(MOCK_HTML_WITH_AI)
        ai_proj = next(p for p in projects if p.name == "openai/gpt-researcher")
        assert ai_proj.language == "Python"

    def test_parses_stars_today(self) -> None:
        projects = _parse_trending_page(MOCK_HTML_WITH_AI)
        ai_proj = next(p for p in projects if p.name == "openai/gpt-researcher")
        assert ai_proj.stars_today == 1234

    def test_returns_all_articles(self) -> None:
        projects = _parse_trending_page(MOCK_HTML_WITH_AI)
        assert len(projects) == 2

    def test_empty_page_returns_empty_list(self) -> None:
        assert _parse_trending_page(MOCK_HTML_EMPTY) == []


class TestFetchTrending:
    def _mock_response(self, html: str, status: int = 200) -> MagicMock:
        resp = MagicMock()
        resp.text = html
        resp.status_code = status
        if status >= 400:
            resp.raise_for_status.side_effect = httpx.HTTPStatusError("error", request=MagicMock(), response=resp)
        else:
            resp.raise_for_status = MagicMock()
        return resp

    def test_returns_projects_on_success(self) -> None:
        with patch("src.scraper.httpx.get", return_value=self._mock_response(MOCK_HTML_WITH_AI)):
            projects = fetch_trending()
        assert len(projects) == 2

    def test_returns_empty_on_timeout(self) -> None:
        with patch("src.scraper.httpx.get", side_effect=httpx.TimeoutException("timeout")):
            projects = fetch_trending()
        assert projects == []

    def test_returns_empty_on_http_error(self) -> None:
        with patch("src.scraper.httpx.get", return_value=self._mock_response("", status=403)):
            projects = fetch_trending()
        assert projects == []

    def test_returns_empty_on_network_error(self) -> None:
        with patch("src.scraper.httpx.get", side_effect=httpx.RequestError("network")):
            projects = fetch_trending()
        assert projects == []

    def test_passes_since_param(self) -> None:
        with patch("src.scraper.httpx.get", return_value=self._mock_response(MOCK_HTML_EMPTY)) as mock_get:
            fetch_trending(since="weekly")
        call_kwargs = mock_get.call_args
        assert call_kwargs.kwargs["params"]["since"] == "weekly"

    def test_passes_language_in_url(self) -> None:
        with patch("src.scraper.httpx.get", return_value=self._mock_response(MOCK_HTML_EMPTY)) as mock_get:
            fetch_trending(language="python")
        called_url = mock_get.call_args.args[0]
        assert called_url.endswith("/python")
