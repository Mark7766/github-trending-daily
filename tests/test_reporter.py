from __future__ import annotations

from datetime import date
from pathlib import Path

from freezegun import freeze_time

from src.models import Project
from src.reporter import _format_report, write_daily_report


def _make_project(name: str = "owner/repo", stars_today: int = 100) -> Project:
    return Project(
        name=name,
        url=f"https://github.com/{name}",
        description=f"Description of {name}",
        language="Python",
        stars_total=1000,
        stars_today=stars_today,
    )


class TestWriteDailyReport:
    def test_creates_file_with_correct_name(self, tmp_path: Path, ai_project: Project) -> None:
        report_date = date(2026, 5, 7)
        output = write_daily_report([ai_project], report_date=report_date, output_dir=tmp_path)
        assert output == tmp_path / "2026-05-07.txt"
        assert output.exists()

    def test_creates_output_dir_if_missing(self, tmp_path: Path, ai_project: Project) -> None:
        nested = tmp_path / "deeply" / "nested"
        write_daily_report([ai_project], report_date=date(2026, 5, 7), output_dir=nested)
        assert nested.is_dir()

    @freeze_time("2026-05-07")
    def test_defaults_to_today_when_no_date_given(self, tmp_path: Path, ai_project: Project) -> None:
        output = write_daily_report([ai_project], output_dir=tmp_path)
        assert output.name == "2026-05-07.txt"

    def test_file_contains_project_name(self, tmp_path: Path, ai_project: Project) -> None:
        output = write_daily_report([ai_project], report_date=date(2026, 5, 7), output_dir=tmp_path)
        content = output.read_text(encoding="utf-8")
        assert "openai/gpt-researcher" in content

    def test_file_contains_project_url(self, tmp_path: Path, ai_project: Project) -> None:
        output = write_daily_report([ai_project], report_date=date(2026, 5, 7), output_dir=tmp_path)
        content = output.read_text(encoding="utf-8")
        assert "https://github.com/openai/gpt-researcher" in content

    def test_file_contains_stars_today(self, tmp_path: Path, ai_project: Project) -> None:
        output = write_daily_report([ai_project], report_date=date(2026, 5, 7), output_dir=tmp_path)
        content = output.read_text(encoding="utf-8")
        assert "+1,234" in content

    def test_empty_projects_writes_no_items_message(self, tmp_path: Path) -> None:
        output = write_daily_report([], report_date=date(2026, 5, 7), output_dir=tmp_path)
        content = output.read_text(encoding="utf-8")
        assert "No AI-related projects found" in content

    def test_file_is_utf8_encoded(self, tmp_path: Path) -> None:
        project = Project(
            name="owner/repo",
            url="https://github.com/owner/repo",
            description="支持中文描述的项目",
            language="Python",
            stars_total=100,
            stars_today=10,
        )
        output = write_daily_report([project], report_date=date(2026, 5, 7), output_dir=tmp_path)
        content = output.read_text(encoding="utf-8")
        assert "支持中文描述的项目" in content


class TestFormatReport:
    def test_contains_date_header(self) -> None:
        content = _format_report([], date(2026, 5, 7))
        assert "2026-05-07" in content

    def test_contains_total_count(self) -> None:
        projects = [_make_project(), _make_project("b/c")]
        content = _format_report(projects, date(2026, 5, 7))
        assert "2 AI-related project(s)" in content

    def test_projects_are_numbered(self) -> None:
        projects = [_make_project("a/first"), _make_project("b/second")]
        content = _format_report(projects, date(2026, 5, 7))
        assert " 1." in content
        assert " 2." in content

    def test_zero_stars_today_shows_na(self) -> None:
        project = _make_project(stars_today=0)
        content = _format_report([project], date(2026, 5, 7))
        assert "N/A" in content
