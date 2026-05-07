from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Project:
    """A GitHub trending repository."""

    name: str
    url: str
    description: str
    language: str
    stars_total: int
    stars_today: int
