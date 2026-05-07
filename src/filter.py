from __future__ import annotations

import logging

from src.config import AI_KEYWORDS
from src.models import Project

logger = logging.getLogger(__name__)


def filter_ai_projects(
    projects: list[Project],
    keywords: list[str] | None = None,
) -> list[Project]:
    """Filter projects to those related to AI / ML / coding assistants.

    Args:
        projects: All trending projects to filter.
        keywords: Custom keyword list. Defaults to AI_KEYWORDS from config.

    Returns:
        Subset of projects whose name or description matches at least one keyword.
    """
    kw_list = [kw.lower() for kw in (keywords if keywords is not None else AI_KEYWORDS)]
    result = [p for p in projects if _is_ai_project(p, kw_list)]
    logger.info("Filter: %d / %d projects matched AI keywords", len(result), len(projects))
    return result


def _is_ai_project(project: Project, keywords: list[str]) -> bool:
    """Return True if the project name or description contains any AI keyword."""
    haystack = f"{project.name} {project.description}".lower()
    return any(kw in haystack for kw in keywords)
