"""Static ESPN MLB team metadata."""

MLB_TEAMS = (
    {"team": "ARI", "team_id": 29, "team_name": "Arizona Diamondbacks"},
    {"team": "ATH", "team_id": 11, "team_name": "Athletics"},
    {"team": "ATL", "team_id": 15, "team_name": "Atlanta Braves"},
    {"team": "BAL", "team_id": 1, "team_name": "Baltimore Orioles"},
    {"team": "BOS", "team_id": 2, "team_name": "Boston Red Sox"},
    {"team": "CHC", "team_id": 16, "team_name": "Chicago Cubs"},
    {"team": "CHW", "team_id": 4, "team_name": "Chicago White Sox"},
    {"team": "CIN", "team_id": 17, "team_name": "Cincinnati Reds"},
    {"team": "CLE", "team_id": 5, "team_name": "Cleveland Guardians"},
    {"team": "COL", "team_id": 27, "team_name": "Colorado Rockies"},
    {"team": "DET", "team_id": 6, "team_name": "Detroit Tigers"},
    {"team": "HOU", "team_id": 18, "team_name": "Houston Astros"},
    {"team": "KC", "team_id": 7, "team_name": "Kansas City Royals"},
    {"team": "LAA", "team_id": 3, "team_name": "Los Angeles Angels"},
    {"team": "LAD", "team_id": 19, "team_name": "Los Angeles Dodgers"},
    {"team": "MIA", "team_id": 28, "team_name": "Miami Marlins"},
    {"team": "MIL", "team_id": 8, "team_name": "Milwaukee Brewers"},
    {"team": "MIN", "team_id": 9, "team_name": "Minnesota Twins"},
    {"team": "NYM", "team_id": 21, "team_name": "New York Mets"},
    {"team": "NYY", "team_id": 10, "team_name": "New York Yankees"},
    {"team": "PHI", "team_id": 22, "team_name": "Philadelphia Phillies"},
    {"team": "PIT", "team_id": 23, "team_name": "Pittsburgh Pirates"},
    {"team": "SD", "team_id": 25, "team_name": "San Diego Padres"},
    {"team": "SF", "team_id": 26, "team_name": "San Francisco Giants"},
    {"team": "SEA", "team_id": 12, "team_name": "Seattle Mariners"},
    {"team": "STL", "team_id": 24, "team_name": "St. Louis Cardinals"},
    {"team": "TB", "team_id": 30, "team_name": "Tampa Bay Rays"},
    {"team": "TEX", "team_id": 13, "team_name": "Texas Rangers"},
    {"team": "TOR", "team_id": 14, "team_name": "Toronto Blue Jays"},
    {"team": "WSH", "team_id": 20, "team_name": "Washington Nationals"},
)


def teams() -> list[dict[str, object]]:
    """Return ESPN MLB teams as JSON-compatible rows."""
    return [dict(team) for team in MLB_TEAMS]


__all__ = ["MLB_TEAMS", "teams"]
