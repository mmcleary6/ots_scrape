"""ESPN MLB URL templates.

The `urls` dictionary is re-exported from `ots_scrape.espn.mlb` so callers can
inspect the relevant endpoint map directly.
"""

urls = {
    "summary": (
        "https://site.api.espn.com/apis/site/v2/sports/baseball/mlb/"
        "summary?event={event_id}"
    ),
    "play_by_play": (
        "https://site.api.espn.com/apis/site/v2/sports/baseball/mlb/"
        "summary?event={event_id}"
    ),
    "team_games": (
        "https://sports.core.api.espn.com/v2/sports/baseball/leagues/mlb/"
        "seasons/{season}/types/{season_type}/teams/{team}/events?limit=1000"
    ),
    "box_score_web": "https://www.espn.com/mlb/boxscore/_/gameId/{event_id}",
}

URL_NOTES = {
    "summary": "Raw ESPN site API summary JSON for one MLB event.",
    "play_by_play": (
        "The ESPN summary JSON currently includes play-by-play rows under "
        "`plays`; this template intentionally reuses the summary endpoint."
    ),
    "box_score_web": (
        "Reference ESPN web page. Hitting and pitching box score rows are "
        "currently processed from the summary API response, so no separate get "
        "function uses this URL yet."
    ),
    "team_games": (
        "ESPN core API event references for one team, season, and season type."
    ),
}


def build_url(name: str, **params: str) -> str:
    """Return a formatted ESPN MLB URL by template name."""
    try:
        template = urls[name]
    except KeyError as exc:
        valid_names = ", ".join(sorted(urls))
        msg = f"Unknown ESPN MLB URL template {name!r}. Expected one of: {valid_names}"
        raise KeyError(msg) from exc
    return template.format(**params)


__all__ = ["URL_NOTES", "build_url", "urls"]
