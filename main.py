from __future__ import annotations

import logging

from src.filter import filter_ai_projects
from src.reporter import write_daily_report
from src.scraper import fetch_trending


def main() -> None:
    """Run the daily GitHub AI Trending scrape and report generation."""
    logger = logging.getLogger(__name__)

    logger.info("Fetching GitHub Trending...")
    projects = fetch_trending()
    logger.info("Fetched %d trending project(s)", len(projects))

    ai_projects = filter_ai_projects(projects)
    logger.info("Found %d AI-related project(s)", len(ai_projects))

    output_path = write_daily_report(ai_projects)
    logger.info("Done. Report saved to: %s", output_path)


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    main()
