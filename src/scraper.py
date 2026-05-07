from __future__ import annotations

import logging

import httpx
from bs4 import BeautifulSoup, Tag

from src.config import REQUEST_HEADERS, REQUEST_TIMEOUT, TRENDING_URL
from src.models import Project

logger = logging.getLogger(__name__)


def fetch_trending(language: str = "", since: str = "daily") -> list[Project]:
    """Fetch trending repositories from GitHub Trending.

    Args:
        language: Filter by programming language (empty string = all languages).
        since: Time range — one of "daily", "weekly", "monthly".

    Returns:
        List of trending projects. Returns empty list on any network or parse error.
    """
    url = f"{TRENDING_URL}/{language}".rstrip("/")
    params = {"since": since}

    try:
        response = httpx.get(
            url,
            params=params,
            headers=REQUEST_HEADERS,
            timeout=REQUEST_TIMEOUT,
            follow_redirects=True,
        )
        response.raise_for_status()
    except httpx.TimeoutException:
        logger.warning("Request timed out fetching %s", url)
        return []
    except httpx.HTTPStatusError as exc:
        logger.error("HTTP %s fetching %s", exc.response.status_code, url)
        return []
    except httpx.RequestError as exc:
        logger.error("Network error fetching %s: %s", url, exc)
        return []

    return _parse_trending_page(response.text)


def _parse_trending_page(html: str) -> list[Project]:
    """Parse the GitHub Trending HTML page into a list of Projects."""
    soup = BeautifulSoup(html, "html.parser")
    articles = soup.find_all("article", class_="Box-row")

    if not articles:
        logger.warning("No trending articles found in page HTML")
        return []

    projects: list[Project] = []
    for article in articles:
        if not isinstance(article, Tag):
            continue
        project = _parse_article(article)
        if project:
            projects.append(project)

    logger.info("Parsed %d projects from trending page", len(projects))
    return projects


def _parse_article(article: Tag) -> Project | None:
    """Parse a single <article class='Box-row'> into a Project."""
    link_el = article.select_one("h2 a")
    if not isinstance(link_el, Tag):
        return None

    href = str(link_el.get("href", "")).strip()
    if not href:
        return None

    name = href.lstrip("/")
    url = f"https://github.com{href}"

    desc_el = article.select_one("p")
    description = desc_el.get_text(strip=True) if isinstance(desc_el, Tag) else ""

    lang_el = article.find(attrs={"itemprop": "programmingLanguage"})
    language = lang_el.get_text(strip=True) if isinstance(lang_el, Tag) else ""  # type: ignore[union-attr]

    stars_today, stars_total = _parse_star_counts(article)

    return Project(
        name=name,
        url=url,
        description=description,
        language=language,
        stars_total=stars_total,
        stars_today=stars_today,
    )


def _parse_star_counts(article: Tag) -> tuple[int, int]:
    """Extract today's star gain and total stars from an article."""
    stars_today = 0
    stars_total = 0

    for span in article.find_all("span"):
        if not isinstance(span, Tag):
            continue
        text = span.get_text(strip=True)
        if "stars today" in text or "star today" in text:
            raw = text.replace("stars today", "").replace("star today", "").strip()
            stars_today = _parse_count(raw)
        elif stars_total == 0 and not text.endswith("today"):
            candidate = _parse_count(text)
            if candidate > 0:
                stars_total = candidate

    return stars_today, stars_total


def _parse_count(text: str) -> int:
    """Parse a count string like '1,234' or '1.2k' into an integer."""
    text = text.strip().replace(",", "").lower()
    if text.endswith("k"):
        try:
            return int(float(text[:-1]) * 1_000)
        except ValueError:
            return 0
    try:
        return int(text)
    except ValueError:
        return 0
