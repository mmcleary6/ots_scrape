"""Processors for ESPN MLB summary JSON.

Input map:
- `summary(event_data)` accepts raw JSON from `get.summary(event_id)`.
- `batting(event_data)` accepts raw JSON from `get.summary(event_id)`.
- `pitching(event_data)` accepts raw JSON from `get.summary(event_id)`.
- `play_by_play(event_data)` accepts raw JSON from `get.summary(event_id)`.
- `story(event_data)` accepts raw JSON from `get.summary(event_id)`.
- `team_games(games_data)` accepts raw JSON from `get.team_games(...)`.
"""

from __future__ import annotations

import re
from typing import Any
from urllib.parse import urlparse

COMMON_FIELDS = ("event_id", "date", "is_final", "season", "season_type")
PLAY_BY_PLAY_FIELDS = (
    *COMMON_FIELDS,
    "play_index",
    "alternative_play",
    "alternative_type_abbreviation",
    "alternative_type_alternative_text",
    "alternative_type_id",
    "alternative_type_text",
    "alternative_type_type",
    "at_bat_id",
    "at_bat_pitch_number",
    "away_score",
    "bat_order",
    "bats_abbreviation",
    "bats_display_value",
    "bats_type",
    "hit_coordinate_x",
    "hit_coordinate_y",
    "home_score",
    "id",
    "on_first_athlete_id",
    "on_second_athlete_id",
    "on_third_athlete_id",
    "outs",
    "participants_0_athlete_id",
    "participants_0_type",
    "participants_1_athlete_id",
    "participants_1_type",
    "participants_2_athlete_id",
    "participants_2_type",
    "participants_3_athlete_id",
    "participants_3_type",
    "participants_4_athlete_id",
    "participants_4_type",
    "period_display_value",
    "period_number",
    "period_type",
    "pitch_coordinate_x",
    "pitch_coordinate_y",
    "pitch_count_balls",
    "pitch_count_strikes",
    "pitch_type_abbreviation",
    "pitch_type_id",
    "pitch_type_text",
    "pitch_velocity",
    "result_count_balls",
    "result_count_strikes",
    "score_value",
    "scoring_play",
    "sequence_number",
    "summary_type",
    "team_id",
    "text",
    "trajectory",
    "type_abbreviation",
    "type_alternative_text",
    "type_id",
    "type_text",
    "type_type",
    "wallclock",
)


def _as_int(value: Any) -> int | None:
    if value in (None, ""):
        return None
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


def _as_float(value: Any) -> float | None:
    if value in (None, ""):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _clean_count(value: Any) -> int | str | None:
    if value in (None, ""):
        return value
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value) if value.is_integer() else value
    text = str(value)
    if text.isdigit():
        return int(text)
    return text


def _first_competition(event_data: dict[str, Any]) -> dict[str, Any]:
    return event_data.get("header", {}).get("competitions", [{}])[0]


def _common_fields(event_data: dict[str, Any]) -> dict[str, Any]:
    header = event_data.get("header", {})
    competition = _first_competition(event_data)
    status = competition.get("status", {}).get("type", {})
    season = header.get("season", {})
    return {
        "event_id": str(header.get("id") or competition.get("id") or ""),
        "date": competition.get("date"),
        "is_final": bool(status.get("completed")),
        "season": season.get("year"),
        "season_type": season.get("type"),
    }


def _competitors_by_side(event_data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    competition = _first_competition(event_data)
    return {
        competitor.get("homeAway", ""): competitor
        for competitor in competition.get("competitors", [])
    }


def _boxscore_teams_by_side(event_data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {
        team.get("homeAway", ""): team
        for team in event_data.get("boxscore", {}).get("teams", [])
    }


def _team_abbreviation(team_data: dict[str, Any]) -> str | None:
    return team_data.get("team", {}).get("abbreviation")


def _stat_category(team_data: dict[str, Any], category_name: str) -> dict[str, Any]:
    for category in team_data.get("statistics", []):
        if (
            category.get("name") == category_name
            or category.get("type") == category_name
        ):
            return category
    return {}


def _team_stat(team_data: dict[str, Any], category_name: str, stat_name: str) -> Any:
    category = _stat_category(team_data, category_name)
    for stat in category.get("stats", []):
        if stat.get("name") == stat_name:
            return _clean_count(stat.get("value", stat.get("displayValue")))
    return None


def _team_detail(team_data: dict[str, Any], detail_name: str, stat_name: str) -> Any:
    for detail in team_data.get("details", []):
        if detail.get("name") != detail_name:
            continue
        for stat in detail.get("stats", []):
            if stat.get("name") == stat_name:
                return _clean_count(stat.get("displayValue"))
    return None


def _team_errors(team_data: dict[str, Any], competitor: dict[str, Any]) -> Any:
    errors = _team_stat(team_data, "fielding", "errors")
    if errors not in (None, ""):
        return errors

    if "errors" in competitor:
        return _clean_count(competitor.get("errors"))

    line_score_errors = []
    for line_score in competitor.get("linescores", []):
        errors = _as_int(line_score.get("errors"))
        if errors is not None and errors >= 0:
            line_score_errors.append(errors)

    return sum(line_score_errors) if line_score_errors else None


def _player_groups_by_side(event_data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    competitors = _competitors_by_side(event_data)
    team_id_to_side = {
        competitor.get("team", {}).get("id"): side
        for side, competitor in competitors.items()
    }
    groups = {}
    for group in event_data.get("boxscore", {}).get("players", []):
        side = team_id_to_side.get(group.get("team", {}).get("id"))
        if side:
            groups[side] = group
    return groups


def _player_stat_group(player_group: dict[str, Any], stat_type: str) -> dict[str, Any]:
    for stat_group in player_group.get("statistics", []):
        if stat_group.get("type") == stat_type:
            return stat_group
    return {}


def _starting_pitcher(player_group: dict[str, Any]) -> dict[str, Any]:
    pitching_group = _player_stat_group(player_group, "pitching")
    athletes = pitching_group.get("athletes", [])
    for athlete in athletes:
        if athlete.get("starter"):
            return athlete
    return athletes[0] if athletes else {}


def _winner(away_score: int | None, home_score: int | None) -> str:
    if away_score is None or home_score is None or away_score == home_score:
        return "tie"
    return "home" if home_score > away_score else "away"


def _featured_athlete(
    competition: dict[str, Any],
    name: str,
) -> dict[str, Any]:
    for featured_athlete in competition.get("status", {}).get(
        "featuredAthletes",
        [],
    ):
        if featured_athlete.get("name") == name:
            return featured_athlete.get("athlete", {})
    return {}


def _official_name(game_info: dict[str, Any], position_name: str) -> str | None:
    for official in game_info.get("officials", []):
        position = official.get("position", {})
        if position.get("name") == position_name:
            return official.get("displayName")
    return None


def _side_key(name: str, side: str) -> str:
    return f"{name}_{side}"


def _summary_home_away(event_data: dict[str, Any]) -> dict[str, Any]:
    """Return one home/away game-level summary record."""
    common = _common_fields(event_data)
    competition = _first_competition(event_data)
    competitors = _competitors_by_side(event_data)
    game_info = event_data.get("gameInfo", {})
    teams = _boxscore_teams_by_side(event_data)
    player_groups = _player_groups_by_side(event_data)

    record: dict[str, Any] = dict(common)

    away_competitor = competitors.get("away", {})
    home_competitor = competitors.get("home", {})
    away_score = _as_int(away_competitor.get("score"))
    home_score = _as_int(home_competitor.get("score"))

    record.update(
        {
            _side_key("team", "away"): _team_abbreviation(away_competitor),
            _side_key("team", "home"): _team_abbreviation(home_competitor),
            _side_key("score", "away"): away_score,
            _side_key("score", "home"): home_score,
            "venue_name": game_info.get("venue", {}).get("fullName"),
            "venue_city": game_info.get("venue", {}).get("address", {}).get("city"),
            "venue_state": game_info.get("venue", {}).get("address", {}).get("state"),
            "attendance": _as_int(game_info.get("attendance")),
            "home_plate_umpire": _official_name(game_info, "Home Plate Umpire"),
            "first_base_umpire": _official_name(game_info, "First Base Umpire"),
            "second_base_umpire": _official_name(game_info, "Second Base Umpire"),
            "third_base_umpire": _official_name(game_info, "Third Base Umpire"),
        }
    )

    for side in ("home", "away"):
        team_data = teams.get(side, {})
        competitor = competitors.get(side, {})
        pitcher = _starting_pitcher(player_groups.get(side, {}))
        athlete = pitcher.get("athlete", {})
        record.update(
            {
                _side_key("starting_pitcher", side): athlete.get("displayName"),
                _side_key("starting_pitcher_id", side): _as_int(athlete.get("id")),
                _side_key("total_hits", side): _team_stat(
                    team_data,
                    "batting",
                    "hits",
                ),
                _side_key("home_runs", side): _team_stat(
                    team_data,
                    "batting",
                    "homeRuns",
                ),
                _side_key("total_bases", side): _team_stat(
                    team_data,
                    "batting",
                    "totalBases",
                ),
                _side_key("runners_lob", side): _team_detail(
                    team_data,
                    "battingDetails",
                    "teamLOB",
                ),
                _side_key("strikeouts", side): _team_stat(
                    team_data,
                    "pitching",
                    "strikeouts",
                ),
                _side_key("strikes", side): _team_stat(
                    team_data,
                    "pitching",
                    "strikes",
                ),
                _side_key("hits_allowed", side): _team_stat(
                    team_data,
                    "pitching",
                    "hits",
                ),
                _side_key("walks", side): _team_stat(team_data, "pitching", "walks"),
                _side_key("errors", side): _team_errors(team_data, competitor),
            }
        )

    winner = _winner(away_score, home_score)
    record["winner"] = winner
    record["winning_team"] = (
        record.get(_side_key("team", winner)) if winner != "tie" else "tie"
    )

    featured_pitchers = {
        "winning": _featured_athlete(competition, "winningPitcher"),
        "lossing": _featured_athlete(competition, "losingPitcher"),
        "save": _featured_athlete(competition, "savingPitcher"),
    }
    for output_name, athlete in featured_pitchers.items():
        record[f"{output_name}_pitcher"] = athlete.get("displayName")
        record[f"{output_name}_pitcher_id"] = _as_int(athlete.get("id"))

    return record


def _summary_team_row(record: dict[str, Any], team_side: str) -> dict[str, Any]:
    opp_side = "away" if team_side == "home" else "home"
    side_suffixes = ("_home", "_away")
    side_keys = {_side_key("team", team_side), _side_key("team", opp_side)}
    row: dict[str, Any] = {}
    processed_bases: set[str] = set()

    for field in COMMON_FIELDS:
        row[field] = record.get(field)

    row["team"] = record.get(_side_key("team", team_side))
    row["opp"] = record.get(_side_key("team", opp_side))
    row["home_away"] = team_side == "home"

    for key, value in record.items():
        if key in COMMON_FIELDS or key in side_keys:
            continue

        if key.endswith(side_suffixes):
            base, side = key.rsplit("_", 1)
            if side not in {"home", "away"} or base in processed_bases:
                continue

            team_key = _side_key(base, team_side)
            opp_key = _side_key(base, opp_side)
            if team_key in record:
                row[f"{base}_team"] = record.get(team_key)
            if opp_key in record:
                row[f"{base}_opp"] = record.get(opp_key)
            processed_bases.add(base)
            continue

        row[key] = value

    return row


def summary(event_data: dict[str, Any]) -> dict[str, Any]:
    """Return home/away and team/opponent summary records from ESPN JSON."""
    home_away = _summary_home_away(event_data)
    return {
        "home_away": home_away,
        "team_opp": [
            _summary_team_row(home_away, "home"),
            _summary_team_row(home_away, "away"),
        ],
    }


def batting(event_data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return ESPN MLB batting box score rows from summary JSON."""
    return _box_score_rows(
        event_data,
        stat_type="batting",
        include_team_totals=False,
        columns={
            "atBats": "at_bats",
            "runs": "runs",
            "hits": "hits",
            "RBIs": "rbi",
            "homeRuns": "home_runs",
            "walks": "walks",
            "strikeouts": "strikeouts",
            "avg": "avg",
            "onBasePct": "obp",
            "slugAvg": "slg",
        },
    )


def pitching(event_data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return ESPN MLB pitching box score rows from summary JSON."""
    rows = _box_score_rows(
        event_data,
        stat_type="pitching",
        include_team_totals=False,
        columns={
            "fullInnings.partInnings": "innings_pitched",
            "hits": "hits",
            "runs": "runs",
            "earnedRuns": "earned_runs",
            "walks": "walks",
            "strikeouts": "strikeouts",
            "homeRuns": "home_runs",
            "pitches-strikes": "pc_st",
            "ERA": "era",
        },
    )
    for row in rows:
        row["innings_pitched"] = _as_float(row.get("innings_pitched"))
        pc_st = row.get("pc_st")
        if isinstance(pc_st, str) and "-" in pc_st:
            pitches, strikes = pc_st.split("-", maxsplit=1)
            row["pitches"] = _clean_count(pitches)
            row["strikes"] = _clean_count(strikes)
        else:
            row["pitches"] = None
            row["strikes"] = None
    return rows


def play_by_play(event_data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return flattened ESPN MLB play-by-play rows from summary JSON.

    Known fields were checked against ESPN event IDs 401815527, 401815519,
    401815520, 401815528, and 401815518. Event ID 20260526 returned 404 from
    the ESPN summary endpoint when checked.
    """
    common = _common_fields(event_data)
    rows = []
    for play_index, play in enumerate(event_data.get("plays", [])):
        row = dict(common)
        row["play_index"] = play_index
        row.update(_flatten_json(play))
        rows.append(row)
    return _normalize_keys(rows, PLAY_BY_PLAY_FIELDS)


def story(event_data: dict[str, Any]) -> str | None:
    """Return the ESPN recap story string from summary JSON."""
    story_value = event_data.get("article", {}).get("story")
    return story_value if isinstance(story_value, str) else None


def team_games(games_data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return team game event references from ESPN core API JSON."""
    metadata = games_data.get("_ots_scrape", {})
    rows = []
    for game in games_data.get("items", []):
        game_url = game.get("$ref", game) if isinstance(game, dict) else game
        rows.append(
            {
                "games": game_url,
                "event_id": _event_id_from_ref(game_url)
                if isinstance(game_url, str)
                else None,
                "team": metadata.get("team"),
                "season": metadata.get("season"),
                "season_type": metadata.get("season_type"),
            }
        )
    return rows


def _box_score_rows(
    event_data: dict[str, Any],
    *,
    stat_type: str,
    columns: dict[str, str],
    include_team_totals: bool = True,
) -> list[dict[str, Any]]:
    common = _common_fields(event_data)
    player_groups = _player_groups_by_side(event_data)
    rows = []

    for side in ("away", "home"):
        group = player_groups.get(side, {})
        stat_group = _player_stat_group(group, stat_type)
        keys = stat_group.get("keys", [])
        team = group.get("team", {})

        for athlete_row in stat_group.get("athletes", []):
            athlete = athlete_row.get("athlete", {})
            values = dict(zip(keys, athlete_row.get("stats", []), strict=False))
            row = _base_box_score_row(common, side, team, athlete_row)
            row.update(
                {
                    "athlete_id": _as_int(athlete.get("id")),
                    "athlete_name": athlete.get("displayName"),
                    "athlete_short_name": athlete.get("shortName"),
                    "position": athlete_row.get("position", {}).get("abbreviation"),
                    "is_team_total": False,
                }
            )
            row.update(_selected_stats(values, columns))
            rows.append(row)

        if not include_team_totals:
            continue

        totals = dict(zip(keys, stat_group.get("totals", []), strict=False))
        row = _base_box_score_row(common, side, team, {})
        row.update(
            {
                "athlete_id": None,
                "athlete_name": "TEAM",
                "athlete_short_name": "TEAM",
                "position": None,
                "bat_order": None,
                "is_starter": None,
                "is_team_total": True,
            }
        )
        row.update(_selected_stats(totals, columns))
        rows.append(row)

    return rows


def _base_box_score_row(
    common: dict[str, Any],
    side: str,
    team: dict[str, Any],
    athlete_row: dict[str, Any],
) -> dict[str, Any]:
    row = dict(common)
    row.update(
        {
            "home_away": side,
            "team": team.get("abbreviation"),
            "team_id": _as_int(team.get("id")),
            "bat_order": athlete_row.get("batOrder"),
            "is_starter": athlete_row.get("starter"),
        }
    )
    return row


def _selected_stats(values: dict[str, Any], columns: dict[str, str]) -> dict[str, Any]:
    return {
        output_key: _clean_count(values.get(input_key))
        for input_key, output_key in columns.items()
    }


def _flatten_json(value: Any, prefix: str = "") -> dict[str, Any]:
    if isinstance(value, dict):
        row = {}
        for key, child_value in value.items():
            child_prefix = _join_key(prefix, str(key))
            row.update(_flatten_json(child_value, child_prefix))
        return row

    if isinstance(value, list):
        row = {}
        for index, child_value in enumerate(value):
            child_prefix = _join_key(prefix, str(index))
            row.update(_flatten_json(child_value, child_prefix))
        return row

    return {prefix: value}


def _normalize_keys(
    rows: list[dict[str, Any]],
    known_fields: tuple[str, ...],
) -> list[dict[str, Any]]:
    discovered_fields = set()
    for row in rows:
        discovered_fields.update(row)

    ordered_fields = [
        *known_fields,
        *sorted(discovered_fields.difference(known_fields)),
    ]
    return [{field: row.get(field) for field in ordered_fields} for row in rows]


def _event_id_from_ref(game_url: str) -> str | None:
    path_parts = urlparse(game_url).path.strip("/").split("/")
    try:
        events_index = path_parts.index("events")
    except ValueError:
        return None

    if events_index + 1 >= len(path_parts):
        return None
    return path_parts[events_index + 1]


def _join_key(prefix: str, key: str) -> str:
    normalized_key = _to_snake_case(key)
    return f"{prefix}_{normalized_key}" if prefix else normalized_key


def _to_snake_case(value: str) -> str:
    value = value.replace("$", "")
    value = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", value)
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", value)
    value = re.sub(r"[^0-9a-zA-Z]+", "_", value)
    value = re.sub(r"_+", "_", value)
    return value.strip("_").lower()


__all__ = [
    "COMMON_FIELDS",
    "PLAY_BY_PLAY_FIELDS",
    "batting",
    "pitching",
    "play_by_play",
    "story",
    "summary",
    "team_games",
]
