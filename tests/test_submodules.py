from ots_scrape import espn
from ots_scrape.espn import mlb


def test_espn_submodule_is_available() -> None:
    assert espn.SOURCE_NAME == "espn"


def test_espn_mlb_submodule_is_available() -> None:
    assert mlb.SOURCE_NAME == "espn_mlb"
    assert "summary" in mlb.urls


def test_espn_mlb_teams_returns_team_object() -> None:
    teams = mlb.teams()
    assert len(teams) == 30
    team_abbreviations = {team["team"] for team in teams}
    assert "ATL" in team_abbreviations
    assert "ATH" in team_abbreviations
    assert {"team": "KC", "team_id": 7, "team_name": "Kansas City Royals"} in teams
