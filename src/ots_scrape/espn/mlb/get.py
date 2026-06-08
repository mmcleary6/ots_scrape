"""Raw ESPN MLB API fetch functions.

API map:
- `summary(event_id)` uses `urls["summary"]`.
- `play_by_play(event_id)` uses `urls["play_by_play"]`, which currently points
  to the same ESPN summary API because play-by-play rows are included in that
  payload under `plays`.
- `team_games(team, season, season_type)` uses `urls["team_games"]`.

Processing map:
- `process.summary(event_data)`, `process.batting(event_data)`,
  `process.pitching(event_data)`, and `process.play_by_play(event_data)` all
  accept the JSON returned by `get.summary(event_id)`.
- `process.team_games(games_data)` accepts the JSON returned by
  `get.team_games(team, season, season_type)`.
"""

from __future__ import annotations

import warnings
from typing import Any

import requests

from .urls import build_url

DEFAULT_TIMEOUT = 30
USER_AGENT = "ots-scrape/0.1"
REQUEST_FAILED = "request_failed"
INVALID_JSON = "invalid_json"


def _get_json(
    url: str, *, timeout: int | float = DEFAULT_TIMEOUT
) -> dict[str, Any] | int | str:
    """Fetch JSON from ESPN and return raw response content or a warning code."""
    headers = {"Accept": "application/json", "User-Agent": USER_AGENT}
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
    except requests.RequestException as exc:
        warnings.warn(f"ESPN request failed: {exc}", stacklevel=2)
        return REQUEST_FAILED

    if not response.ok:
        warnings.warn(
            f"ESPN request failed with status code {response.status_code}: {url}",
            stacklevel=2,
        )
        return response.status_code

    try:
        return response.json()
    except ValueError:
        warnings.warn(f"ESPN response was not valid JSON: {url}", stacklevel=2)
        return INVALID_JSON


def summary(
    event_id: str | int, *, timeout: int | float = DEFAULT_TIMEOUT
) -> dict[str, Any] | int | str:
    """Return raw ESPN MLB summary JSON for one event.

    API: `urls["summary"]`.
    Feeds: `process.summary`, `process.batting`, and `process.pitching`.
    """
    return _get_json(build_url("summary", event_id=str(event_id)), timeout=timeout)


def play_by_play(
    event_id: str | int, *, timeout: int | float = DEFAULT_TIMEOUT
) -> dict[str, Any] | int | str:
    """Return raw ESPN JSON containing play-by-play rows for one event.

    API: `urls["play_by_play"]`. ESPN currently includes MLB play-by-play data
    in the summary response under `plays`, so this returns the unprocessed
    summary JSON until a distinct useful endpoint is identified.
    """
    return _get_json(build_url("play_by_play", event_id=str(event_id)), timeout=timeout)


def team_games(
    team: str,
    season: int,
    season_type: int,
    *,
    timeout: int | float = DEFAULT_TIMEOUT,
) -> dict[str, Any] | int | str:
    """Return raw ESPN MLB event references for one team and season type.

    API: `urls["team_games"]`.
    Feeds: `process.team_games`.
    """
    normalized_team = team.upper()
    games_data = _get_json(
        build_url(
            "team_games",
            team=normalized_team,
            season=str(season),
            season_type=str(season_type),
        ),
        timeout=timeout,
    )
    if isinstance(games_data, dict):
        games_data["_ots_scrape"] = {
            "team": normalized_team,
            "season": season,
            "season_type": season_type,
        }
    return games_data


__all__ = [
    "DEFAULT_TIMEOUT",
    "INVALID_JSON",
    "REQUEST_FAILED",
    "USER_AGENT",
    "play_by_play",
    "summary",
    "team_games",
]
