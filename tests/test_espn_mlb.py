import copy

from ots_scrape.espn.mlb import build_url, get, process


def _stat(name: str, value: int | float | str) -> dict[str, object]:
    return {"name": name, "value": value, "displayValue": str(value)}


def _sample_event_data() -> dict[str, object]:
    return {
        "header": {
            "id": "401814710",
            "season": {"year": 2026, "type": 2},
            "competitions": [
                {
                    "id": "401814710",
                    "date": "2026-03-28T23:15Z",
                    "status": {
                        "type": {"completed": True},
                        "featuredAthletes": [
                            {
                                "name": "winningPitcher",
                                "athlete": {
                                    "id": "5132624",
                                    "displayName": "Osvaldo Bido",
                                },
                            },
                            {
                                "name": "losingPitcher",
                                "athlete": {
                                    "id": "34861",
                                    "displayName": "Carlos Estevez",
                                },
                            },
                            {
                                "name": "savingPitcher",
                                "athlete": {
                                    "id": "34026",
                                    "displayName": "Tyler Rogers",
                                },
                            },
                        ],
                    },
                    "competitors": [
                        {
                            "homeAway": "home",
                            "score": "6",
                            "team": {"id": "15", "abbreviation": "ATL"},
                        },
                        {
                            "homeAway": "away",
                            "score": "2",
                            "team": {"id": "7", "abbreviation": "KC"},
                        },
                    ],
                }
            ],
        },
        "article": {"story": "Dominic Smith hit a walk-off grand slam."},
        "gameInfo": {
            "venue": {
                "fullName": "Truist Park",
                "address": {"city": "Atlanta", "state": "Georgia"},
            },
            "attendance": 39362,
            "officials": [
                {
                    "displayName": "Mike Muchlinski",
                    "position": {"name": "Home Plate Umpire"},
                },
                {
                    "displayName": "Gabe Morales",
                    "position": {"name": "First Base Umpire"},
                },
                {
                    "displayName": "Emil  Jimenez",
                    "position": {"name": "Second Base Umpire"},
                },
                {
                    "displayName": "Doug Eddings",
                    "position": {"name": "Third Base Umpire"},
                },
            ],
        },
        "plays": [
            {
                "id": "4018147100000000059",
                "sequenceNumber": "1",
                "type": {
                    "id": "59",
                    "text": "Start Inning",
                    "type": "start-inning",
                },
                "text": "Top of the 1st inning",
                "awayScore": 0,
                "homeScore": 0,
                "period": {
                    "type": "Top",
                    "number": 1,
                    "displayValue": "1st Inning",
                },
                "scoringPlay": False,
                "scoreValue": 0,
                "team": {"id": "7"},
                "pitchCount": {"balls": 0, "strikes": 0},
                "resultCount": {"balls": 0, "strikes": 0},
                "outs": 0,
            },
            {
                "id": "4018147100001010001",
                "sequenceNumber": "2",
                "type": {
                    "id": "1",
                    "text": "Start Batter/Pitcher",
                    "alternativeText": "Now at bat",
                    "type": "start-batterpitcher",
                },
                "text": "Reynaldo Lopez pitches to Maikel Garcia",
                "awayScore": 0,
                "homeScore": 0,
                "period": {
                    "type": "Top",
                    "number": 1,
                    "displayValue": "1st Inning",
                },
                "participants": [
                    {"athlete": {"id": "33860"}, "type": "pitcher"},
                    {"athlete": {"id": "4905884"}, "type": "batter"},
                ],
                "atBatId": "4018147100001",
                "pitchCount": {"balls": 0, "strikes": 0},
                "resultCount": {"balls": 0, "strikes": 0},
                "outs": 1,
            },
        ],
        "boxscore": {
            "teams": [
                {
                    "homeAway": "away",
                    "team": {"id": "7", "abbreviation": "KC"},
                    "statistics": [
                        {
                            "name": "batting",
                            "stats": [
                                _stat("hits", 5),
                                _stat("homeRuns", 1),
                                _stat("totalBases", 9),
                            ],
                        },
                        {
                            "name": "pitching",
                            "stats": [
                                _stat("strikeouts", 8),
                                _stat("strikes", 87),
                                _stat("hits", 9),
                                _stat("walks", 4),
                            ],
                        },
                        {"name": "fielding", "stats": [_stat("errors", 0)]},
                    ],
                    "details": [
                        {
                            "name": "battingDetails",
                            "stats": [{"name": "teamLOB", "displayValue": "6"}],
                        }
                    ],
                },
                {
                    "homeAway": "home",
                    "team": {"id": "15", "abbreviation": "ATL"},
                    "statistics": [
                        {
                            "name": "batting",
                            "stats": [
                                _stat("hits", 9),
                                _stat("homeRuns", 1),
                                _stat("totalBases", 12),
                            ],
                        },
                        {
                            "name": "pitching",
                            "stats": [
                                _stat("strikeouts", 8),
                                _stat("strikes", 86),
                                _stat("hits", 5),
                                _stat("walks", 3),
                            ],
                        },
                        {"name": "fielding", "stats": [_stat("errors", 1)]},
                    ],
                    "details": [
                        {
                            "name": "battingDetails",
                            "stats": [{"name": "teamLOB", "displayValue": "4"}],
                        }
                    ],
                },
            ],
            "players": [
                {
                    "team": {"id": "7", "abbreviation": "KC"},
                    "statistics": [
                        {
                            "type": "batting",
                            "keys": [
                                "hits-atBats",
                                "atBats",
                                "runs",
                                "hits",
                                "RBIs",
                                "homeRuns",
                                "walks",
                                "strikeouts",
                                "pitches",
                                "avg",
                                "onBasePct",
                                "slugAvg",
                            ],
                            "totals": [
                                "5-32",
                                "32",
                                "2",
                                "5",
                                "1",
                                "1",
                                "3",
                                "8",
                                "138",
                                "",
                                "",
                                "",
                            ],
                            "athletes": [
                                {
                                    "athlete": {
                                        "id": "42403",
                                        "displayName": "Bobby Witt Jr.",
                                        "shortName": "B. Witt Jr.",
                                    },
                                    "position": {"abbreviation": "SS"},
                                    "starter": True,
                                    "batOrder": 2,
                                    "stats": [
                                        "1-4",
                                        "4",
                                        "0",
                                        "1",
                                        "0",
                                        "0",
                                        "0",
                                        "1",
                                        "20",
                                        ".375",
                                        ".375",
                                        ".375",
                                    ],
                                }
                            ],
                        },
                        {
                            "type": "pitching",
                            "keys": [
                                "fullInnings.partInnings",
                                "hits",
                                "runs",
                                "earnedRuns",
                                "walks",
                                "strikeouts",
                                "homeRuns",
                                "pitches-strikes",
                                "ERA",
                                "pitches",
                            ],
                            "totals": [
                                "8.1",
                                "9",
                                "6",
                                "6",
                                "4",
                                "8",
                                "1",
                                "132-87",
                                "",
                                "132",
                            ],
                            "athletes": [
                                {
                                    "athlete": {
                                        "id": "32640",
                                        "displayName": "Michael Wacha",
                                        "shortName": "M. Wacha",
                                    },
                                    "position": {"abbreviation": "P"},
                                    "starter": True,
                                    "stats": [
                                        "6.0",
                                        "3",
                                        "0",
                                        "0",
                                        "1",
                                        "7",
                                        "0",
                                        "80-57",
                                        "0.00",
                                        "80",
                                    ],
                                }
                            ],
                        },
                    ],
                },
                {
                    "team": {"id": "15", "abbreviation": "ATL"},
                    "statistics": [
                        {
                            "type": "batting",
                            "keys": [
                                "hits-atBats",
                                "atBats",
                                "runs",
                                "hits",
                                "RBIs",
                                "homeRuns",
                                "walks",
                                "strikeouts",
                                "pitches",
                                "avg",
                                "onBasePct",
                                "slugAvg",
                            ],
                            "totals": [
                                "9-31",
                                "31",
                                "6",
                                "9",
                                "6",
                                "1",
                                "4",
                                "8",
                                "132",
                                "",
                                "",
                                "",
                            ],
                            "athletes": [
                                {
                                    "athlete": {
                                        "id": "36185",
                                        "displayName": "Ronald Acuna Jr.",
                                        "shortName": "R. Acuna Jr.",
                                    },
                                    "position": {"abbreviation": "RF"},
                                    "starter": True,
                                    "batOrder": 1,
                                    "stats": [
                                        "1-3",
                                        "3",
                                        "0",
                                        "1",
                                        "0",
                                        "0",
                                        "1",
                                        "0",
                                        "13",
                                        ".125",
                                        ".222",
                                        ".125",
                                    ],
                                }
                            ],
                        },
                        {
                            "type": "pitching",
                            "keys": [
                                "fullInnings.partInnings",
                                "hits",
                                "runs",
                                "earnedRuns",
                                "walks",
                                "strikeouts",
                                "homeRuns",
                                "pitches-strikes",
                                "ERA",
                                "pitches",
                            ],
                            "totals": [
                                "9.0",
                                "5",
                                "2",
                                "1",
                                "3",
                                "8",
                                "1",
                                "138-86",
                                "",
                                "138",
                            ],
                            "athletes": [
                                {
                                    "athlete": {
                                        "id": "33860",
                                        "displayName": "Reynaldo Lopez",
                                        "shortName": "R. Lopez",
                                    },
                                    "position": {"abbreviation": "P"},
                                    "starter": True,
                                    "stats": [
                                        "6.0",
                                        "3",
                                        "1",
                                        "1",
                                        "2",
                                        "3",
                                        "1",
                                        "77-47",
                                        "1.50",
                                        "77",
                                    ],
                                }
                            ],
                        },
                    ],
                },
            ],
        },
    }


def test_build_url_formats_summary_url() -> None:
    assert build_url("summary", event_id="401814710").endswith(
        "summary?event=401814710"
    )


def test_build_url_formats_team_games_url() -> None:
    assert build_url("team_games", team="PHI", season="2026", season_type="2") == (
        "https://sports.core.api.espn.com/v2/sports/baseball/leagues/mlb/"
        "seasons/2026/types/2/teams/PHI/events?limit=1000"
    )


def test_get_team_games_adds_request_metadata(monkeypatch) -> None:
    def fake_get_json(url: str, *, timeout: int | float) -> dict[str, object]:
        return {"items": [{"$ref": url}], "timeout": timeout}

    monkeypatch.setattr(get, "_get_json", fake_get_json)

    games_data = get.team_games("phi", 2026, 2, timeout=12)

    assert games_data["_ots_scrape"] == {
        "team": "PHI",
        "season": 2026,
        "season_type": 2,
    }
    assert games_data["timeout"] == 12


def test_summary_matches_expected_sample_fields() -> None:
    summary = process.summary(_sample_event_data())

    home_away = {
        "event_id": "401814710",
        "date": "2026-03-28T23:15Z",
        "is_final": True,
        "season": 2026,
        "season_type": 2,
        "team_away": "KC",
        "team_home": "ATL",
        "score_away": 2,
        "score_home": 6,
        "venue_name": "Truist Park",
        "venue_city": "Atlanta",
        "venue_state": "Georgia",
        "attendance": 39362,
        "home_plate_umpire": "Mike Muchlinski",
        "first_base_umpire": "Gabe Morales",
        "second_base_umpire": "Emil  Jimenez",
        "third_base_umpire": "Doug Eddings",
        "starting_pitcher_home": "Reynaldo Lopez",
        "starting_pitcher_id_home": 33860,
        "total_hits_home": 9,
        "home_runs_home": 1,
        "total_bases_home": 12,
        "runners_lob_home": 4,
        "strikeouts_home": 8,
        "strikes_home": 86,
        "hits_allowed_home": 5,
        "walks_home": 3,
        "errors_home": 1,
        "starting_pitcher_away": "Michael Wacha",
        "starting_pitcher_id_away": 32640,
        "total_hits_away": 5,
        "home_runs_away": 1,
        "total_bases_away": 9,
        "runners_lob_away": 6,
        "strikeouts_away": 8,
        "strikes_away": 87,
        "hits_allowed_away": 9,
        "walks_away": 4,
        "errors_away": 0,
        "winner": "home",
        "winning_team": "ATL",
        "winning_pitcher": "Osvaldo Bido",
        "winning_pitcher_id": 5132624,
        "lossing_pitcher": "Carlos Estevez",
        "lossing_pitcher_id": 34861,
        "save_pitcher": "Tyler Rogers",
        "save_pitcher_id": 34026,
    }

    team_opp_columns = [
        "event_id",
        "date",
        "is_final",
        "season",
        "season_type",
        "team",
        "opp",
        "home_away",
        "score_team",
        "score_opp",
        "venue_name",
        "venue_city",
        "venue_state",
        "attendance",
        "home_plate_umpire",
        "first_base_umpire",
        "second_base_umpire",
        "third_base_umpire",
        "starting_pitcher_team",
        "starting_pitcher_opp",
        "starting_pitcher_id_team",
        "starting_pitcher_id_opp",
        "total_hits_team",
        "total_hits_opp",
        "home_runs_team",
        "home_runs_opp",
        "total_bases_team",
        "total_bases_opp",
        "runners_lob_team",
        "runners_lob_opp",
        "strikeouts_team",
        "strikeouts_opp",
        "strikes_team",
        "strikes_opp",
        "hits_allowed_team",
        "hits_allowed_opp",
        "walks_team",
        "walks_opp",
        "errors_team",
        "errors_opp",
        "winner",
        "winning_team",
        "winning_pitcher",
        "winning_pitcher_id",
        "lossing_pitcher",
        "lossing_pitcher_id",
        "save_pitcher",
        "save_pitcher_id",
    ]
    team_opp = [
        {
            "event_id": "401814710",
            "date": "2026-03-28T23:15Z",
            "is_final": True,
            "season": 2026,
            "season_type": 2,
            "team": "ATL",
            "opp": "KC",
            "home_away": True,
            "score_team": 6,
            "score_opp": 2,
            "venue_name": "Truist Park",
            "venue_city": "Atlanta",
            "venue_state": "Georgia",
            "attendance": 39362,
            "home_plate_umpire": "Mike Muchlinski",
            "first_base_umpire": "Gabe Morales",
            "second_base_umpire": "Emil  Jimenez",
            "third_base_umpire": "Doug Eddings",
            "starting_pitcher_team": "Reynaldo Lopez",
            "starting_pitcher_opp": "Michael Wacha",
            "starting_pitcher_id_team": 33860,
            "starting_pitcher_id_opp": 32640,
            "total_hits_team": 9,
            "total_hits_opp": 5,
            "home_runs_team": 1,
            "home_runs_opp": 1,
            "total_bases_team": 12,
            "total_bases_opp": 9,
            "runners_lob_team": 4,
            "runners_lob_opp": 6,
            "strikeouts_team": 8,
            "strikeouts_opp": 8,
            "strikes_team": 86,
            "strikes_opp": 87,
            "hits_allowed_team": 5,
            "hits_allowed_opp": 9,
            "walks_team": 3,
            "walks_opp": 4,
            "errors_team": 1,
            "errors_opp": 0,
            "winner": "home",
            "winning_team": "ATL",
            "winning_pitcher": "Osvaldo Bido",
            "winning_pitcher_id": 5132624,
            "lossing_pitcher": "Carlos Estevez",
            "lossing_pitcher_id": 34861,
            "save_pitcher": "Tyler Rogers",
            "save_pitcher_id": 34026,
        },
        {
            "event_id": "401814710",
            "date": "2026-03-28T23:15Z",
            "is_final": True,
            "season": 2026,
            "season_type": 2,
            "team": "KC",
            "opp": "ATL",
            "home_away": False,
            "score_team": 2,
            "score_opp": 6,
            "venue_name": "Truist Park",
            "venue_city": "Atlanta",
            "venue_state": "Georgia",
            "attendance": 39362,
            "home_plate_umpire": "Mike Muchlinski",
            "first_base_umpire": "Gabe Morales",
            "second_base_umpire": "Emil  Jimenez",
            "third_base_umpire": "Doug Eddings",
            "starting_pitcher_team": "Michael Wacha",
            "starting_pitcher_opp": "Reynaldo Lopez",
            "starting_pitcher_id_team": 32640,
            "starting_pitcher_id_opp": 33860,
            "total_hits_team": 5,
            "total_hits_opp": 9,
            "home_runs_team": 1,
            "home_runs_opp": 1,
            "total_bases_team": 9,
            "total_bases_opp": 12,
            "runners_lob_team": 6,
            "runners_lob_opp": 4,
            "strikeouts_team": 8,
            "strikeouts_opp": 8,
            "strikes_team": 87,
            "strikes_opp": 86,
            "hits_allowed_team": 9,
            "hits_allowed_opp": 5,
            "walks_team": 4,
            "walks_opp": 3,
            "errors_team": 0,
            "errors_opp": 1,
            "winner": "home",
            "winning_team": "ATL",
            "winning_pitcher": "Osvaldo Bido",
            "winning_pitcher_id": 5132624,
            "lossing_pitcher": "Carlos Estevez",
            "lossing_pitcher_id": 34861,
            "save_pitcher": "Tyler Rogers",
            "save_pitcher_id": 34026,
        },
    ]

    assert summary == {"home_away": home_away, "team_opp": team_opp}
    assert [list(row) for row in summary["team_opp"]] == [
        team_opp_columns,
        team_opp_columns,
    ]


def test_summary_errors_fall_back_to_competitor_totals() -> None:
    event_data = copy.deepcopy(_sample_event_data())
    competition = event_data["header"]["competitions"][0]
    for competitor in competition["competitors"]:
        competitor["errors"] = 4 if competitor["homeAway"] == "home" else 2

    for team in event_data["boxscore"]["teams"]:
        team["statistics"] = [
            category
            for category in team["statistics"]
            if category.get("name") != "fielding"
        ]

    summary = process.summary(event_data)

    assert summary["home_away"]["errors_home"] == 4
    assert summary["home_away"]["errors_away"] == 2
    assert summary["team_opp"][0]["errors_team"] == 4
    assert summary["team_opp"][0]["errors_opp"] == 2
    assert summary["team_opp"][1]["errors_team"] == 2
    assert summary["team_opp"][1]["errors_opp"] == 4


def test_batting_filters_team_total_rows() -> None:
    rows = process.batting(_sample_event_data())
    assert rows[0]["athlete_name"] == "Bobby Witt Jr."
    assert rows[0]["athlete_id"] == 42403
    assert rows[0]["team"] == "KC"
    assert rows[0]["at_bats"] == 4
    assert rows[0]["avg"] == ".375"
    assert [row["athlete_name"] for row in rows] == [
        "Bobby Witt Jr.",
        "Ronald Acuna Jr.",
    ]
    assert all(row["athlete_name"] != "TEAM" for row in rows)


def test_pitching_filters_team_total_rows_and_returns_pitch_counts() -> None:
    rows = process.pitching(_sample_event_data())
    assert rows[0]["athlete_name"] == "Michael Wacha"
    assert rows[0]["athlete_id"] == 32640
    assert rows[0]["innings_pitched"] == 6.0
    assert rows[0]["pc_st"] == "80-57"
    assert rows[0]["pitches"] == 80
    assert rows[0]["strikes"] == 57
    assert [row["athlete_name"] for row in rows] == [
        "Michael Wacha",
        "Reynaldo Lopez",
    ]
    assert all(row["athlete_name"] != "TEAM" for row in rows)


def test_play_by_play_returns_flat_play_rows() -> None:
    rows = process.play_by_play(_sample_event_data())
    assert len(rows) == 2
    assert list(rows[0]) == list(process.PLAY_BY_PLAY_FIELDS)
    assert {frozenset(row) for row in rows} == {frozenset(process.PLAY_BY_PLAY_FIELDS)}
    assert rows[0]["event_id"] == "401814710"
    assert rows[0]["play_index"] == 0
    assert rows[0]["id"] == "4018147100000000059"
    assert rows[0]["sequence_number"] == "1"
    assert rows[0]["type_id"] == "59"
    assert rows[0]["type_text"] == "Start Inning"
    assert rows[0]["period_display_value"] == "1st Inning"
    assert rows[0]["pitch_count_balls"] == 0
    assert rows[0]["participants_0_athlete_id"] is None
    assert rows[1]["scoring_play"] is None
    assert rows[1]["participants_0_athlete_id"] == "33860"
    assert rows[1]["participants_0_type"] == "pitcher"
    assert rows[1]["participants_1_athlete_id"] == "4905884"
    assert all(
        not isinstance(value, (dict, list)) for row in rows for value in row.values()
    )


def test_story_returns_article_story() -> None:
    assert process.story(_sample_event_data()) == (
        "Dominic Smith hit a walk-off grand slam."
    )


def test_team_games_processes_event_references() -> None:
    games_data = {
        "_ots_scrape": {"team": "PHI", "season": 2026, "season_type": 2},
        "items": [
            {
                "$ref": (
                    "http://sports.core.api.espn.com/v2/sports/baseball/"
                    "leagues/mlb/events/401814694?lang=en&region=us"
                )
            },
            {
                "$ref": (
                    "http://sports.core.api.espn.com/v2/sports/baseball/"
                    "leagues/mlb/events/401814713?lang=en&region=us"
                )
            },
        ],
    }

    assert process.team_games(games_data) == [
        {
            "games": (
                "http://sports.core.api.espn.com/v2/sports/baseball/"
                "leagues/mlb/events/401814694?lang=en&region=us"
            ),
            "event_id": "401814694",
            "team": "PHI",
            "season": 2026,
            "season_type": 2,
        },
        {
            "games": (
                "http://sports.core.api.espn.com/v2/sports/baseball/"
                "leagues/mlb/events/401814713?lang=en&region=us"
            ),
            "event_id": "401814713",
            "team": "PHI",
            "season": 2026,
            "season_type": 2,
        },
    ]
