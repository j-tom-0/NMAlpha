"""
API adapter layer for NManager.

engine.py's simulation logic (race sim, silly season, history data builders,
etc.) is untouched and reused as-is. The ~17 functions in engine.py that used
input()/print() as a CLI menu loop are NOT called directly by the API --
instead, this module provides api_* functions that call the same underlying
data-building logic (create_race_session, run_qualifying, run_race,
build_season_recap, get_all_time_wins_leaderboard, etc.) and return plain
dicts/lists instead of printing formatted text.

Every function here assumes a game state has already been loaded into
engine.py's module globals via state.load_state() -- see main.py for where
that happens (once per request, via a dependency).
"""

from . import engine


# ---------------------------------------------------------------------------
# Menu state / league overview
# ---------------------------------------------------------------------------

def api_menu_state():
    season_complete = engine.current_race >= len(engine.schedule)
    next_race = None
    if not season_complete:
        track = engine.schedule[engine.current_race]
        next_race = {
            "race_number": engine.current_race + 1,
            "name": engine.get_race_display_name(track),
            "track": track.get("name"),
            "type": track.get("type"),
            "track_length": track.get("track_length"),
            "laps": track.get("laps"),
            "distance_miles": engine.get_race_distance_miles(track),
        }
    return {
        "current_year": engine.current_year,
        "current_race_index": engine.current_race,
        "total_races": len(engine.schedule),
        "regular_season_races": engine.REGULAR_SEASON_RACES,
        "season_complete": season_complete,
        "chase_active": engine.chase_active,
        "next_race": next_race,
    }


# ---------------------------------------------------------------------------
# Teams / Drivers / Ratings
# ---------------------------------------------------------------------------

def api_view_teams():
    visible_team_rows = []
    for team_data in engine.teams:
        visible_seats = [
            seat for seat in team_data.get("seats", [])
            if engine.get_seat_status(seat) != "inactive"
        ]
        if not visible_seats:
            continue
        visible_seats = sorted(
            visible_seats,
            key=lambda seat: engine.sort_car_number_value(seat.get("number", "?")),
        )
        rows = []
        for seat in visible_seats:
            driver_name = seat.get("driver", "")
            driver_data = engine.get_driver_data(driver_name) if driver_name else None
            rows.append({
                "number": seat.get("number", "?"),
                "driver": driver_name or None,
                "status": engine.get_view_team_seat_status_label(seat),
                "skill": driver_data.get("skill") if driver_data else None,
                "age": driver_data.get("age") if driver_data else None,
            })
        visible_team_rows.append({
            "name": team_data.get("name"),
            "manufacturer": team_data.get("manufacturer", "Unknown"),
            "car_rating": team_data.get("car_rating"),
            "rating": engine.get_team_view_rating(team_data, visible_seats),
            "seats": rows,
        })
    visible_team_rows.sort(key=lambda row: (-row["rating"], row["name"] or ""))
    return visible_team_rows


def api_view_drivers():
    driver_names = engine.get_current_driver_display_names(include_free_agents=True)
    driver_rows = []
    for driver_name in driver_names:
        driver_data = engine.get_driver_data(driver_name)
        if not driver_data:
            continue
        team_name = engine.get_driver_team_name(driver_name)
        car_number = engine.get_driver_number(driver_name)
        if team_name == "Free Agent":
            car_number = None
        driver_rows.append({
            "name": driver_name,
            "number": car_number,
            "team": team_name,
            "rating": driver_data.get("skill"),
            "age": driver_data.get("age"),
            "career_wins": engine.career_stats.get(driver_name, {}).get("wins", 0),
        })
    driver_rows.sort(
        key=lambda row: (
            str(row["team"] == "Free Agent"),
            str(row["team"]),
            str(row["number"]),
            row["name"],
        )
    )
    return driver_rows


def api_view_prospects():
    visible_prospects = [p for p in engine.prospects if p.get("age", 99) >= 17]
    visible_prospects.sort(
        key=lambda p: (p.get("skill", 0), p.get("age", 99), p.get("name", "")),
        reverse=True,
    )
    return [
        {
            "name": p.get("name", "Unknown"),
            "skill": p.get("skill"),
            "age": p.get("age"),
            "team": p.get("team", "None"),
            "intermediate": p.get("intermediate"),
            "short_track": p.get("short_track"),
            "superspeedway": p.get("superspeedway"),
            "road_course": p.get("road_course"),
        }
        for p in visible_prospects
    ]


def api_view_free_agents():
    seen = set()
    rows = []
    for driver_name in engine.free_agents:
        if not driver_name or driver_name in seen:
            continue
        seen.add(driver_name)
        driver_data = engine.get_driver_data(driver_name)
        if not driver_data:
            continue
        rows.append({
            "name": driver_name,
            "rating": driver_data.get("skill"),
            "age": driver_data.get("age"),
            "manufacturer": driver_data.get("manufacturer", "N/A"),
            "wins": engine.career_stats.get(driver_name, {}).get("wins", 0),
            "starts": engine.career_stats.get(driver_name, {}).get("starts", 0),
        })
    rows.sort(
        key=lambda row: (
            row["rating"] if isinstance(row["rating"], int) else -1,
            row["wins"],
            row["name"],
        ),
        reverse=True,
    )
    return rows


RATING_ALIASES = {
    "overall": ("skill", "Overall"),
    "skill": ("skill", "Overall"),
    "intermediate": ("intermediate", "Intermediate"),
    "short": ("short_track", "Short Track"),
    "short track": ("short_track", "Short Track"),
    "short_track": ("short_track", "Short Track"),
    "superspeedway": ("superspeedway", "Superspeedway"),
    "plate": ("superspeedway", "Superspeedway"),
    "road": ("road_course", "Road Course"),
    "road course": ("road_course", "Road Course"),
    "road_course": ("road_course", "Road Course"),
}


def api_view_ratings_by_type(rating_key: str, title: str):
    rows = []
    for driver_name in engine.get_current_driver_display_names(include_free_agents=True):
        driver_data = engine.get_driver_data(driver_name)
        if not driver_data:
            continue
        rows.append({
            "rating": driver_data.get(rating_key, 0),
            "driver": driver_name,
            "number": engine.get_driver_number(driver_name),
            "team": engine.get_driver_team_name(driver_name),
        })
    rows.sort(key=lambda row: row["rating"], reverse=True)
    return {"title": title, "rating_key": rating_key, "rows": rows}


def api_driver_full_ratings(driver_name: str):
    driver_data = engine.get_driver_data(driver_name)
    if not driver_data:
        return None
    return {
        "name": driver_data["name"],
        "team": engine.get_driver_team_name(driver_name),
        "number": engine.get_driver_number(driver_name)
        if engine.get_driver_team_name(driver_name) != "Free Agent" else None,
        "age": driver_data.get("age"),
        "skill": driver_data.get("skill"),
        "consistency": driver_data.get("consistency"),
        "aggression": driver_data.get("aggression"),
        "intermediate": driver_data.get("intermediate"),
        "short_track": driver_data.get("short_track"),
        "superspeedway": driver_data.get("superspeedway"),
        "road_course": driver_data.get("road_course"),
        "manufacturer": driver_data.get("manufacturer"),
        "contract_years": driver_data.get("contract_years"),
    }


def api_search_drivers_by_name(query: str):
    query = query.strip().lower()
    matches = []
    for driver_name in engine.get_current_driver_display_names(include_free_agents=True):
        if query in driver_name.lower():
            matches.append(driver_name)
    return matches


# ---------------------------------------------------------------------------
# Race weekend
# ---------------------------------------------------------------------------

def api_race_weekend_info():
    if engine.current_race >= len(engine.schedule):
        return None
    track = engine.schedule[engine.current_race]
    return {
        "race_number": engine.current_race + 1,
        "name": engine.get_race_display_name(track),
        "track": track.get("name"),
        "type": track.get("type"),
        "track_length": track.get("track_length"),
        "laps": track.get("laps"),
        "distance_miles": engine.get_race_distance_miles(track),
    }


def _session_to_dict(session, race_index):
    """Strip the session down to JSON-safe, frontend-useful fields."""
    return {
        "race_index": race_index,
        "track": {
            "name": session["track"].get("name"),
            "display_name": engine.get_race_display_name(session["track"]),
            "type": session["track"].get("type"),
            "laps": session["track"].get("laps"),
            "track_length": session["track"].get("track_length"),
        },
        "qualifying_done": session["qualifying_done"],
        "race_done": session["race_done"],
        "qualifying_results": session.get("qualifying_results", []),
        "dnq_results": session.get("dnq_results", []),
        "race_results": session.get("race_results", []),
        "stage_1_results": session.get("stage_1_results", []),
        "stage_2_results": session.get("stage_2_results", []),
        "incidents": session.get("incidents", []),
        "cautions": session.get("cautions", 0),
        "weather_note": session.get("weather_note", ""),
        "weather_type": session.get("weather_type", "clear"),
        "lead_changes": session.get("lead_changes", 0),
        "overtime": session.get("overtime", False),
        "rookie_of_race": session.get("rookie_of_race"),
        "article": session.get("article", ""),
    }


def api_get_or_create_pending_session(pending_session: dict):
    """Returns the in-progress race weekend session, creating a fresh one
    for the next scheduled race if none exists yet (or if the previously
    pending session is for a race that's already been completed some other
    way, e.g. via Skip Ahead -- in which case it's stale and discarded).

    pending_session is whatever main.py is currently holding in
    CURRENT_STATE[state.PENDING_RACE_SESSION_KEY] -- this function doesn't
    touch global state itself (there's nowhere in engine.py for it to
    live), so the caller is responsible for persisting whatever this
    returns back into that slot afterward. race_index is stored directly
    on the session dict (create_race_session doesn't use that key).
    """
    if engine.current_race >= len(engine.schedule):
        return None

    if pending_session and pending_session.get("race_index") == engine.current_race:
        return pending_session

    race_index = engine.current_race
    track = engine.schedule[race_index]
    session = engine.create_race_session(track, None)
    session["race_index"] = race_index
    return session


def api_race_weekend_entry_list(pending_session: dict):
    """Step 1: View Entry List. Builds (and caches, via build_race_entry_list's
    own session-level caching) the field for the next race without running
    qualifying yet."""
    session = api_get_or_create_pending_session(pending_session)
    if session is None:
        return None, pending_session

    entries = engine.build_race_entry_list(session)
    entry_rows = [
        {
            "number": e.get("number", "?"),
            "driver": e.get("driver"),
            "team": e.get("team"),
            "entry_status": e.get("entry_status", "open"),
            "replacement_for": e.get("replacement_for") or None,
        }
        for e in entries
    ]
    entry_rows.sort(key=lambda r: engine.sort_car_number_value(r["number"]))

    result = {
        "race_index": session["race_index"],
        "track": {
            "name": session["track"].get("name"),
            "display_name": engine.get_race_display_name(session["track"]),
            "type": session["track"].get("type"),
            "laps": session["track"].get("laps"),
            "track_length": session["track"].get("track_length"),
        },
        "qualifying_done": session["qualifying_done"],
        "race_done": session["race_done"],
        "entries": entry_rows,
        "max_field_size": engine.MAX_RACE_FIELD_SIZE,
    }
    return result, session


def api_race_weekend_run_qualifying(pending_session: dict):
    """Step 2: Run Qualifying. Produces the starting lineup + DNQs."""
    session = api_get_or_create_pending_session(pending_session)
    if session is None:
        return None, pending_session

    if not session["qualifying_done"]:
        engine.run_qualifying(session)

    result = {
        "race_index": session["race_index"],
        "track": {
            "name": session["track"].get("name"),
            "display_name": engine.get_race_display_name(session["track"]),
            "type": session["track"].get("type"),
            "laps": session["track"].get("laps"),
            "track_length": session["track"].get("track_length"),
        },
        "qualifying_done": session["qualifying_done"],
        "race_done": session["race_done"],
        "starting_lineup": session.get("qualifying_results", []),
        "dnq_results": session.get("dnq_results", []),
        "max_field_size": engine.MAX_RACE_FIELD_SIZE,
    }
    return result, session


def api_race_weekend_run_race(pending_session: dict):
    """Step 3: Run Race. Runs qualifying first if it somehow hasn't
    happened yet (matches run_race()'s own safety check), then the race
    itself, saves race history, advances current_race, and clears the
    pending session since this race weekend is now complete."""
    session = api_get_or_create_pending_session(pending_session)
    if session is None:
        return None, None

    race_index = session["race_index"]
    if not session["race_done"]:
        engine.run_race(session)

    engine.race_history[race_index] = engine.build_saved_race_result(session, race_index)

    if race_index == engine.REGULAR_SEASON_RACES - 1:
        engine.apply_chase_reset()

    engine.current_race = race_index + 1

    result = _session_to_dict(session, race_index)
    result["season_complete"] = engine.current_race >= len(engine.schedule)
    # Race weekend is complete -- nothing left pending.
    return result, None



# ---------------------------------------------------------------------------
# Standings / Schedule
# ---------------------------------------------------------------------------

def api_standings():
    # Standings for the CURRENT season should include anyone who actually
    # started a race this season, regardless of whether they're still on
    # an active roster right now -- a driver who suffers a career-ending
    # injury (or retires, or loses their ride) mid-season genuinely raced
    # those races and earned those points, and disappearing from the
    # season's own standings is wrong even though they're no longer
    # active going forward. (Previously also required the driver to be in
    # get_active_driver_names(), which incorrectly hid exactly this case.)
    active_standings = {
        driver: points
        for driver, points in engine.standings.items()
        if engine.season_stats.get(driver, {}).get("starts", 0) > 0
    }
    sorted_standings = engine.sort_standings_items(active_standings.items())
    rows = []
    for position, (driver, points) in enumerate(sorted_standings, start=1):
        stats = engine.season_stats.get(driver, {
            "wins": 0, "top5": 0, "top10": 0, "starts": 0, "laps_led": 0,
        })
        rows.append({
            "position": position,
            "driver": driver,
            "number": engine.get_driver_number(driver),
            "team": engine.get_driver_team_name(driver),
            "points": points,
            "avg_finish": engine.format_avg_finish(stats),
            "chase_label": engine.get_chase_label(driver).strip(),
            "starts": stats["starts"],
            "wins": stats["wins"],
            "top5": stats["top5"],
            "top10": stats["top10"],
        })
    races_left = max(0, engine.REGULAR_SEASON_RACES - engine.current_race)
    return {
        "chase_active": engine.chase_active,
        "regular_season_races_left": races_left,
        "rows": rows,
    }


def api_schedule():
    rows = []
    for i, race in enumerate(engine.schedule):
        saved = engine.race_history[i] if i < len(engine.race_history) else None
        rows.append({
            "race_number": i + 1,
            "name": engine.get_race_display_name(race),
            "type": race.get("type"),
            "track_length": race.get("track_length"),
            "laps": race.get("laps"),
            "completed": bool(saved),
            "winner": engine.format_saved_winner(saved) if saved else None,
            # Raw driver name (not the "#35 Riley Herbst" formatted string
            # above) so the frontend can make it clickable -- format_saved_winner
            # is for display text, this is for identity/lookup.
            "winner_name": saved.get("winner") if saved else None,
            "is_next": (i == engine.current_race) and not saved,
        })
    return rows


def api_race_result_detail(race_index: int):
    if race_index < 0 or race_index >= len(engine.race_history):
        return None
    saved = engine.race_history[race_index]
    if not saved:
        return None
    return saved


def api_race_result_detail_by_year(year: int, race_index: int):
    """Like api_race_result_detail, but for any completed season, not just
    the current one in progress -- race_history resets every offseason, so
    looking up a past year's race needs race_winner_history instead, which
    keeps a full copy of each season's race_history at the moment it
    completed (same build_saved_race_result shape, including the recap
    article). Falls back to the current season's race_history if the
    requested year IS the current year (which isn't in race_winner_history
    yet, since that only gets written once a season fully completes)."""
    if year == engine.current_year:
        return api_race_result_detail(race_index)
    season_results = engine.race_winner_history.get(year)
    if not season_results or race_index < 0 or race_index >= len(season_results):
        return None
    return season_results[race_index]


def api_nascar_news():
    """Mirrors view_nascar_news()'s caching behavior: regenerate the 2-3
    headline stories only when the year or race index has actually moved
    on since they were last generated, so revisiting the menu/news box
    repeatedly doesn't reroll different headlines every time."""
    race_index = engine.current_race
    cache = engine.nascar_news_cache
    if (
        cache.get("year") != engine.current_year
        or cache.get("race_index") != race_index
        or not cache.get("stories")
    ):
        engine.nascar_news_cache = {
            "year": engine.current_year,
            "race_index": race_index,
            "stories": engine.generate_weekly_nascar_news(),
        }

    if race_index < len(engine.schedule):
        race_name = engine.get_race_display_name(engine.schedule[race_index])
        heading = f"{engine.current_year} Race Week {race_index + 1}: {race_name}"
    else:
        heading = f"{engine.current_year} Offseason"

    return {
        "heading": heading,
        "stories": engine.nascar_news_cache.get("stories", []),
    }


# ---------------------------------------------------------------------------
# Offseason / Silly Season
# ---------------------------------------------------------------------------

def api_offseason_status():
    return {
        "season_complete": engine.current_race >= len(engine.schedule),
        "is_offseason_running": engine.is_offseason_running,
        "current_year": engine.current_year,
    }


def api_run_silly_season():
    """Mirrors the offseason_menu's 'Silly Season' option:
    save_completed_season_history() -> offseason() -> reset state -> advance year.
    Returns the season recap + this year's silly season events for display.
    """
    completed_year = engine.current_year

    engine.save_completed_season_history()
    engine.offseason()

    recap = engine.season_recap_history.get(completed_year)
    events = engine.silly_season_history.get(completed_year, list(engine.current_offseason_events))
    # silly_season_history is populated at end of offseason(); fall back to
    # current_offseason_events if this year's bucket isn't there yet.
    if completed_year not in engine.silly_season_history:
        engine.silly_season_history[completed_year] = list(engine.current_offseason_events)
        events = engine.silly_season_history[completed_year]

    engine.current_race = 0
    engine.reset_race_history()
    engine.reset_chase_state()
    engine.advance_to_next_year()

    return {
        "completed_year": completed_year,
        "new_year": engine.current_year,
        "season_recap": recap,
        "silly_season_events": events,
        "known_driver_names": sorted(_get_all_known_driver_names()),
    }


# ---------------------------------------------------------------------------
# Skip Ahead
# ---------------------------------------------------------------------------
# These reuse the exact same building blocks as the race weekend step
# functions above (create_race_session/run_qualifying/run_race, via
# _run_one_race_quietly) and api_run_silly_season() (create_race_session/
# run_qualifying/run_race, and the save->offseason->reset->advance
# sequence), just looped, so a Skip Ahead run produces identical state to
# clicking through every race and offseason manually -- nothing here is a
# separate/shortcut simulation path.

MAX_SKIP_YEARS = 100  # matches the original CLI's "Skip Way Ahead" cap


def _run_one_race_quietly():
    """One race weekend, advancing current_race by one. Returns the saved
    race result dict (same shape as api_race_result_detail), or None if the
    season is already complete."""
    if engine.current_race >= len(engine.schedule):
        return None
    race_index = engine.current_race
    track = engine.schedule[race_index]
    session = engine.create_race_session(track, None)
    engine.run_qualifying(session)
    engine.run_race(session)
    engine.race_history[race_index] = engine.build_saved_race_result(session, race_index)
    if race_index == engine.REGULAR_SEASON_RACES - 1:
        engine.apply_chase_reset()
    engine.current_race = race_index + 1
    return engine.race_history[race_index]


def _build_skip_ahead_summary(races_simulated, season_recaps, starting_year, starting_race_index):
    """Shared result shape for every Skip Ahead variant (race-count, to end
    of season, to chase, or multi-year). season_recaps is a list of
    {year, recap} for each season that was fully completed during this run,
    in chronological order -- the frontend shows these newest-first."""
    standings = api_standings()
    current_leader = standings["rows"][0] if standings["rows"] else None

    recent_winners = []
    for i in range(engine.current_race - 1, max(-1, engine.current_race - 6), -1):
        if i < 0 or i >= len(engine.race_history):
            continue
        saved = engine.race_history[i]
        if saved:
            recent_winners.append({
                "race_number": i + 1,
                "race_name": saved.get("race_name"),
                "winner": engine.format_saved_winner(saved),
                "winner_name": saved.get("winner"),
            })

    champions = []
    for entry in reversed(season_recaps):
        recap = entry["recap"] or {}
        champions.append({
            "year": entry["year"],
            "champion": recap.get("champion"),
            "champion_number": None,  # filled in below if available
            "champion_team": recap.get("champion_team"),
            "champion_wins": recap.get("most_wins") if recap.get("most_wins_driver") == recap.get("champion") else None,
        })
        # standings_history has the number; recap doesn't carry it directly
        year_standings = engine.standings_history.get(entry["year"], [])
        if year_standings:
            champions[-1]["champion_number"] = year_standings[0].get("number")
            champions[-1]["champion_wins"] = year_standings[0].get("wins")

    return {
        "starting_year": starting_year,
        "starting_race_number": starting_race_index + 1,
        "ending_year": engine.current_year,
        "ending_race_number": engine.current_race,
        "races_simulated": races_simulated,
        "seasons_completed": len(season_recaps),
        "season_complete": engine.current_race >= len(engine.schedule),
        "champions": champions,
        "current_leader": current_leader,
        "recent_winners": recent_winners,
    }


def api_skip_ahead_races(races_to_sim: int):
    """Simulate forward by a fixed number of races, running full offseasons
    (and starting fresh seasons) along the way if the count crosses a
    season boundary. Mirrors simulate_multiple_races(), generalized to also
    cross into the next season the way Skip Way Ahead's year-based sim does,
    since the original 'Sim to End of Season' / 'Sim to Chase' options are
    just specific race counts that happen to land exactly on a boundary.
    """
    starting_year = engine.current_year
    starting_race_index = engine.current_race
    races_simulated = 0
    season_recaps = []

    remaining = max(0, races_to_sim)
    while remaining > 0:
        if engine.current_race >= len(engine.schedule):
            # Season's over -- run the offseason to start the next one,
            # exactly like clicking "Run Silly Season" in the Offseason page.
            year_completed = engine.current_year
            result = api_run_silly_season()
            season_recaps.append({"year": year_completed, "recap": result["season_recap"]})
            continue
        _run_one_race_quietly()
        races_simulated += 1
        remaining -= 1

    return _build_skip_ahead_summary(races_simulated, season_recaps, starting_year, starting_race_index)


def api_skip_ahead_years(years_to_sim: int):
    """Simulate forward by N full seasons (race weekends + offseason each),
    capped at MAX_SKIP_YEARS for the same reason the original CLI capped
    'Skip Way Ahead' at 100 -- an unbounded year count from a web request
    has no natural stopping point otherwise."""
    years_to_sim = max(0, min(int(years_to_sim), MAX_SKIP_YEARS))

    starting_year = engine.current_year
    starting_race_index = engine.current_race
    races_simulated = 0
    season_recaps = []

    for _ in range(years_to_sim):
        while engine.current_race < len(engine.schedule):
            _run_one_race_quietly()
            races_simulated += 1
        year_completed = engine.current_year
        result = api_run_silly_season()
        season_recaps.append({"year": year_completed, "recap": result["season_recap"]})

    return _build_skip_ahead_summary(races_simulated, season_recaps, starting_year, starting_race_index)


# ---------------------------------------------------------------------------
# History menu
# ---------------------------------------------------------------------------

def api_driver_lookup(driver_name: str):
    """Looks up a driver by exact name. Must find active, retired, AND
    historical (driver_yearly_stats-only) drivers -- a driver who retired
    or left the league should never disappear from lookup, only from the
    active-roster views (Teams/Drivers/Free Agents). This previously only
    matched engine.get_driver_data() (active drivers), which silently
    broke lookup for anyone retired -- fixed by checking the same three
    sources api_search_drivers_for_lookup() already searches."""
    is_known_driver = (
        engine.get_driver_data(driver_name) is not None
        or any(r.get("name") == driver_name for r in engine.retired_drivers_history)
        or driver_name in engine.driver_yearly_stats
        or driver_name in engine.career_stats
    )
    if not is_known_driver:
        return None

    bio = engine.get_driver_bio_info(driver_name)
    total = engine.career_stats.get(driver_name)
    if not total:
        for retired in engine.retired_drivers_history:
            if retired["name"] == driver_name:
                total = retired.get("stats", {})
                break

    yearly = engine.driver_yearly_stats.get(driver_name, {})
    yearly_rows = []
    for year in sorted(yearly.keys()):
        stats = dict(yearly[year])
        stats["year"] = year
        yearly_rows.append(stats)

    career_wins = engine.get_driver_career_race_wins(driver_name)
    # get_driver_career_race_wins() only reads race_winner_history, which is
    # populated once a season completes (save_completed_season_history()).
    # Mid-season, the current year's wins live in race_history instead --
    # without this, a driver's win list would silently omit any race they
    # won so far in the season currently in progress. Guarded by checking
    # current_year isn't already in race_winner_history, so this can't
    # double-count if ever called in a state where both happen to be
    # populated for the same year.
    if engine.current_year not in engine.race_winner_history:
        current_year_wins = [
            {
                "year": engine.current_year,
                "race_number": saved.get("race_number", i + 1),
                "track": saved.get("track", "Unknown"),
                "race_name": saved.get("race_name"),
            }
            for i, saved in enumerate(engine.race_history)
            if saved and saved.get("winner") == driver_name
        ]
        career_wins = career_wins + current_year_wins
    accomplishments = engine.get_driver_accomplishments(driver_name)

    return {
        "name": driver_name,
        "bio": bio,
        "career_totals": total or {},
        "yearly_stats": yearly_rows,
        "career_wins": career_wins,
        "accomplishments": accomplishments,
    }


def _get_all_known_driver_names():
    """Every driver name that could plausibly appear anywhere in the UI:
    active drivers, prospects (who show up in offseason promotion/loan
    text before they're full Cup drivers), retired drivers, and anyone
    with historical year-by-year stats. Shared by search and by the
    offseason-events driver-name highlighting (silly_season_events'
    known_driver_names field)."""
    all_driver_names = set()
    for driver in engine.drivers:
        all_driver_names.add(driver["name"])
    for prospect in engine.prospects:
        all_driver_names.add(prospect["name"])
    for retired in engine.retired_drivers_history:
        all_driver_names.add(retired["name"])
    for name in engine.driver_yearly_stats:
        all_driver_names.add(name)
    for name in engine.career_stats:
        all_driver_names.add(name)
    return all_driver_names


def api_search_drivers_for_lookup(query: str):
    """Search across active drivers, retired drivers, and historical stats --
    matches the search scope driver_lookup() used in the original CLI."""
    search = query.strip().lower()
    all_driver_names = _get_all_known_driver_names()
    return sorted(name for name in all_driver_names if search in name.lower())


def api_standings_lookup(year: int):
    return engine.standings_history.get(year)


def api_series_history():
    if not engine.standings_history:
        return []
    rows = []
    for year in sorted(engine.standings_history.keys()):
        standings_list = engine.standings_history.get(year, [])
        recap = engine.season_recap_history.get(year, {})
        champion_entry = standings_list[0] if standings_list else None
        rows.append({
            "year": year,
            "champion": champion_entry.get("driver") if champion_entry else None,
            "champion_number": champion_entry.get("number") if champion_entry else None,
            "champion_team": champion_entry.get("team") if champion_entry else None,
            "champion_wins": champion_entry.get("wins") if champion_entry else None,
            "oreilly_series_champion": recap.get("oreilly_series_champion", "N/A"),
            "truck_series_champion": recap.get("truck_series_champion", "N/A"),
            "rookie_of_year": recap.get("rookie_of_year"),
        })
    return rows


def api_race_winner_lookup_by_year(year: int):
    if year not in engine.race_winner_history:
        return None
    season_results = engine.race_winner_history[year]
    rows = []
    for i, race in enumerate(engine.schedule):
        saved_result = season_results[i] if i < len(season_results) else None
        rows.append({
            "race_number": i + 1,
            "race_name": (saved_result.get("race_name") if saved_result else None)
                or engine.get_race_display_name(race),
            "type": race.get("type"),
            "completed": bool(saved_result),
            "winner": engine.format_saved_winner(saved_result) if saved_result else None,
            "winner_name": saved_result.get("winner") if saved_result else None,
            "pole": saved_result.get("pole") if saved_result else None,
            "most_laps_led_driver": saved_result.get("most_laps_led_driver") if saved_result else None,
            "most_laps_led": saved_result.get("most_laps_led") if saved_result else None,
            "lead_changes": saved_result.get("lead_changes") if saved_result else None,
            "stage_1_winner": saved_result.get("stage_1_winner") if saved_result else None,
            "stage_2_winner": saved_result.get("stage_2_winner") if saved_result else None,
        })
    return rows


def api_race_winner_lookup_by_track(query: str):
    track_query = query.strip().lower()
    matches = []
    for item in engine.get_completed_race_stream():
        race = item.get("race", {})
        track = str(race.get("track", ""))
        race_name = str(race.get("race_name", ""))
        if track_query in track.lower() or track_query in race_name.lower():
            matches.append({
                "year": item.get("year"),
                "race_number": item.get("race_number"),
                "race_name": race.get("race_name", race.get("track", "Unknown")),
                "winner": engine.format_saved_winner(race),
                "winner_name": race.get("winner"),
                "pole": race.get("pole", "N/A"),
                "full_result": race,
            })
    return matches


def api_season_recap_lookup(year: int):
    recap = engine.season_recap_history.get(year)
    silly_events = engine.silly_season_history.get(year, [])
    if recap is None and not silly_events:
        return None
    return {
        "season_recap": recap,
        "silly_season_events": silly_events,
        "known_driver_names": sorted(_get_all_known_driver_names()),
    }


def api_team_lookup(query: str):
    search = query.strip().lower()
    # Exact match first (case-insensitive) -- this is what click-through
    # uses, passing the team's real name verbatim, and must be
    # deterministic even if that name happens to be a substring of another
    # team's name (e.g. a newly-created manufacturer team during silly
    # season). Substring search below is the fallback for the manual
    # Team Lookup search box, where the user may type a partial name.
    current_match = next(
        (team_data for team_data in engine.teams if team_data.get("name", "").lower() == search),
        None,
    )
    if not current_match:
        current_match = next(
            (team_data for team_data in engine.teams if search in team_data.get("name", "").lower()),
            None,
        )
    history_name = None
    if current_match:
        history_name = current_match["name"]
    else:
        exact_history_matches = [name for name in engine.team_history.keys() if name.lower() == search]
        if exact_history_matches:
            history_name = exact_history_matches[0]
        else:
            matches = [name for name in engine.team_history.keys() if search in name.lower()]
            if matches:
                history_name = matches[0]
    if not history_name:
        return None

    record = engine.build_team_history_record(history_name)
    current_team = current_match or next(
        (team_data for team_data in engine.teams if team_data.get("name") == history_name),
        None,
    )

    driver_history_rows = []
    for driver_name in sorted(record.get("drivers", {}).keys()):
        info = record["drivers"][driver_name]
        years = sorted(info.get("years", []))
        driver_history_rows.append({
            "driver": driver_name,
            "numbers": sorted(
                info.get("numbers", []),
                key=lambda value: int(value) if str(value).isdigit() else 999,
            ),
            "years": years,
            "starts": info.get("starts", 0),
            "wins": info.get("wins", 0),
            "top5": info.get("top5", 0),
            "top10": info.get("top10", 0),
            "championships": info.get("championships", 0),
        })

    current_lineup = []
    if current_team:
        for seat in current_team.get("seats", []):
            if engine.is_inactive_seat(seat):
                continue
            current_lineup.append({
                "number": seat.get("number", "?"),
                "driver": seat.get("driver") or "Open",
                "status": engine.get_seat_status(seat),
            })

    return {
        "name": history_name,
        "manufacturer": current_team.get("manufacturer") if current_team else None,
        "car_rating": current_team.get("car_rating") if current_team else None,
        "is_active": current_team is not None,
        "starts": record.get("starts", 0),
        "wins": record.get("wins", 0),
        "top5": record.get("top5", 0),
        "top10": record.get("top10", 0),
        "championships": record.get("championships", 0),
        "driver_history": driver_history_rows,
        "current_lineup": current_lineup,
    }


def api_known_driver_names():
    """Standalone endpoint for the full known-driver-names list, for any
    frontend view that needs to highlight driver names inside free text
    (HighlightedText) but doesn't already get the list bundled into its
    main response the way silly season results / season recap do."""
    return sorted(_get_all_known_driver_names())


def api_misc_flips():
    return list(engine.flip_database)


def api_misc_photo_finishes():
    return sorted(engine.photo_finish_database, key=lambda finish: finish.get("margin", 999))


def api_misc_injury_history():
    return list(engine.injury_history)


def api_misc_suspension_history():
    return list(engine.suspension_history)


def api_misc_win_streaks():
    races = engine.get_completed_race_stream()
    streaks = []
    current_driver = None
    current_streak = []
    for item in races:
        winner = item["race"].get("winner")
        if not winner:
            continue
        if winner == current_driver:
            current_streak.append(item)
        else:
            if current_driver and len(current_streak) >= 2:
                streaks.append((current_driver, list(current_streak)))
            current_driver = winner
            current_streak = [item]
    if current_driver and len(current_streak) >= 2:
        streaks.append((current_driver, list(current_streak)))
    streaks.sort(key=lambda item: len(item[1]), reverse=True)

    rows = []
    for driver, streak in streaks:
        first, last = streak[0], streak[-1]
        rows.append({
            "driver": driver,
            "length": len(streak),
            "start_year": first["year"],
            "start_race_number": first["race_number"],
            "start_race_name": first["race"].get("race_name", first["race"].get("track", "Unknown")),
            "end_year": last["year"],
            "end_race_number": last["race_number"],
            "end_race_name": last["race"].get("race_name", last["race"].get("track", "Unknown")),
        })
    return rows


def api_misc_winless_streaks():
    races = engine.get_completed_race_stream()
    if not races:
        return []
    active_names = engine.get_active_driver_names()
    previous_winners = {item["race"].get("winner") for item in races if item["race"].get("winner")}
    eligible = [name for name in active_names if name in previous_winners]
    total_races = len(races)
    rows = []
    for driver_name in eligible:
        last_win_position = None
        last_win_item = None
        for position, item in enumerate(races, start=1):
            if item["race"].get("winner") == driver_name:
                last_win_position = position
                last_win_item = item
        if last_win_position is None:
            continue
        rows.append({
            "driver": driver_name,
            "races_since_win": total_races - last_win_position,
            "last_win_year": last_win_item["year"],
            "last_win_race_number": last_win_item["race_number"],
            "last_win_race_name": last_win_item["race"].get(
                "race_name", last_win_item["race"].get("track", "Unknown")
            ),
        })
    rows.sort(key=lambda row: row["races_since_win"], reverse=True)
    return rows[:10]


def api_misc_most_wins():
    return engine.get_all_time_wins_leaderboard(limit=25)


def api_misc_transfer_history():
    years = sorted(set(engine.charter_transfer_history.keys()) | set(engine.manufacturer_change_history.keys()))
    return [
        {
            "year": year,
            "charter_transfers": engine.charter_transfer_history.get(year, []),
            "manufacturer_changes": engine.manufacturer_change_history.get(year, []),
        }
        for year in years
    ]


def api_misc_first_time_winners():
    races = engine.get_completed_race_stream()
    if not races:
        return []

    known_driver_names = set()
    known_driver_names.update(d.get("name") for d in engine.drivers if d.get("name"))
    known_driver_names.update(r.get("name") for r in engine.retired_drivers_history if r.get("name"))
    known_driver_names.update(engine.driver_yearly_stats.keys())
    known_driver_names.update(engine.career_stats.keys())
    for item in races:
        winner_name = item.get("race", {}).get("winner")
        if winner_name and winner_name != "N/A":
            known_driver_names.add(winner_name)

    known_win_totals = {
        name: engine.get_pre_2026_cup_stats(name).get("wins", 0) for name in known_driver_names
    }

    first_time_winners = []
    for item in races:
        race = item.get("race", {})
        winner = race.get("winner")
        if not winner or winner == "N/A":
            continue
        previous_wins = known_win_totals.get(winner, engine.get_pre_2026_cup_stats(winner).get("wins", 0))
        is_first_time_winner = race.get("first_time_winner")
        if is_first_time_winner is None:
            is_first_time_winner = previous_wins == 0
        if is_first_time_winner:
            winner_result = next(
                (r for r in race.get("results", []) if r.get("driver") == winner), {}
            )
            first_time_winners.append({
                "driver": winner,
                "number": race.get("winner_number", winner_result.get("number", "?")),
                "team": winner_result.get("team", engine.get_driver_team_name(winner)),
                "year": item.get("year", "?"),
                "race_number": item.get("race_number", race.get("race_number", "?")),
                "race_name": race.get("race_name", race.get("track", "Unknown")),
                "track": race.get("track", "Unknown"),
            })
        known_win_totals[winner] = previous_wins + 1
    return first_time_winners
