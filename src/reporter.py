from __future__ import annotations

import logging
from datetime import date
from pathlib import Path

from src.config import OUTPUT_DIR
from src.models import Project

logger = logging.getLogger(__name__)

_SEPARATOR = "=" * 72
_DIVIDER = "-" * 72


def write_daily_report(
    projects: list[Project],
    report_date: date | None = None,
    output_dir: Path = OUTPUT_DIR,
) -> Path:
    """Write a daily AI-trending report to a txt file.

    Args:
        projects: AI-related projects to include in the report.
        report_date: Report date. Defaults to today.
        output_dir: Directory to write into. Created automatically if missing.

    Returns:
        Path of the written file.
    """
    if report_date is None:
        report_date = date.today()

    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{report_date.isoformat()}.txt"

    content = _format_report(projects, report_date)
    output_path.write_text(content, encoding="utf-8")

    logger.info("Report written: %s (%d projects)", output_path, len(projects))
    return output_path


def _format_report(projects: list[Project], report_date: date) -> str:
    """Format the full report as a string."""
    lines: list[str] = [
        _SEPARATOR,
        f"GitHub AI Trending — {report_date.isoformat()}",
        f"Total: {len(projects)} AI-related project(s) found today",
        _SEPARATOR,
        "",
    ]

    if not projects:
        lines.append("  No AI-related projects found today.")
        lines.append("")
    else:
        for idx, project in enumerate(projects, start=1):
            lines.extend(_format_project(idx, project))

    lines.append(_SEPARATOR)
    lines.append("")
    return "\n".join(lines)


def _format_project(idx: int, project: Project) -> list[str]:
    """Format a single project entry."""
    stars_today_str = f"+{project.stars_today:,}" if project.stars_today else "N/A"
    lang_str = f"[{project.language}]" if project.language else ""
    header = f" {idx:>2}. {project.name} {lang_str} ({stars_today_str} stars today)"

    lines = [
        header,
        f"     {project.url}",
    ]
    if project.description:
        lines.append(f"     {project.description}")
    lines.append("")
    lines.append(_DIVIDER)
    lines.append("")
    return lines
