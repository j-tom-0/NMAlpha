"""
Game state management for NManager.

The original NManager game (engine.py) was written as a single-player CLI
script: all game data lives in ~50 module-level global variables that are
read and mutated directly by hundreds of functions throughout the file.

Rather than rewrite all 405 functions to pass state explicitly (a massive,
error-prone undertaking), this module takes a different approach: it treats
engine.py's module globals AS the "currently active game," and provides
load_state()/dump_state() to swap a saved game's data in and out of those
globals before/after each request is handled.

This means: one game is "live" in the engine module at a time per server
process. For a local single-user app this is the right tradeoff -- it
preserves the original game logic untouched while giving us clean,
serializable save/load.

STATE_VARS below is the verified, complete list of mutable game-state
variables in engine.py. It was derived by:
  1. Parsing the module for all top-level assignments (ast.parse)
  2. Cross-checking every `global X` declaration inside functions
  3. Classifying each as either a fixed constant (ALL_CAPS tuning numbers,
     name pools, etc. -- shared and never reassigned during play) or real
     mutable game state (lowercase, mutated or reassigned during play)

`schedule` is included here (not treated as a fixed constant) because the
offseason schedule-shuffling system reassigns it via `global schedule`.

`current_race` and `team` are included even though they aren't initialized
at module level in engine.py -- they're created inside main(), which we
don't call. We initialize them ourselves in new_state().

PENDING_RACE_SESSION is a related but separate concept: it's NOT one of
engine.py's module globals (the original CLI held its in-progress race
weekend `session` dict as a local variable inside race_weekend_menu(),
never as global state, since the whole menu loop ran in one Python call).
For the web app, viewing the entry list, running qualifying, and running
the race are three separate HTTP requests, so that in-progress session has
to be held somewhere between them -- and per-request testing confirmed the
player wants it to survive save/load too (so saving mid-race-weekend and
reloading later resumes exactly where they left off, not a fresh restart).
It's handled by the same load_state()/dump_state()/serialize_for_json()/
deserialize_from_json() functions as everything else, just stored under
its own key alongside the STATE_VARS dict rather than as a 51st engine
global, since it isn't one.
"""

import copy
from . import engine

STATE_VARS = [
    "schedule",
    "race_history",
    "current_year",
    "standings_history",
    "race_winner_history",
    "driver_yearly_stats",
    "season_recap_history",
    "schedule_change_history",
    "silly_season_history",
    "flip_database",
    "photo_finish_database",
    "current_offseason_events",
    "is_offseason_running",
    "offseason_locked_seats",
    "offseason_locked_drivers",
    "offseason_displaced_full_time_drivers",
    "pending_announced_retirement_moves",
    "nascar_news_cache",
    "manufacturer_change_history",
    "charter_transfer_history",
    "team_history",
    "new_car_generation_years",
    "new_manufacturers_joined",
    "manufacturers_left_nascar",
    "current_car_generation",
    "current_car_generation_start_year",
    "chase_active",
    "chase_field",
    "regular_season_standings",
    "chase_eliminated_drivers",
    "drivers",
    "free_agents",
    "free_agent_unsigned_years",
    "prospects",
    "standings",
    "season_stats",
    "career_stats",
    "retired_drivers_history",
    "driver_injuries",
    "injury_history",
    "driver_suspensions",
    "suspension_history",
    "suspension_news",
    "recovery_news",
    "injury_substitute_drivers",
    "injury_substitute_assignments",
    "active_injury_substitutes",
    "teams",
    "current_race",
    "team",
]

# Variables whose engine.py representation is a `set`, which JSON can't
# serialize directly. We convert set <-> list at the save/load boundary only.
SET_VARS = {
    "offseason_locked_seats",
    "offseason_locked_drivers",
    "chase_eliminated_drivers",
    "injury_substitute_drivers",
}

# Variables that are dicts keyed by integer year. JSON object keys are
# always strings, so we convert int keys <-> str keys at the save/load
# boundary only.
#
# Note: driver_yearly_stats is NOT here even though it has year data inside
# it -- it's keyed by driver NAME at the top level (driver_yearly_stats[name][year]),
# with year as the *inner* key. It gets its own handling below.
INT_KEYED_DICT_VARS = {
    "standings_history",
    "race_winner_history",
    "season_recap_history",
    "schedule_change_history",
    "silly_season_history",
    "manufacturer_change_history",
    "charter_transfer_history",
}

# Key used to store the in-progress race weekend session (entry list /
# qualifying / race-in-progress) inside the state dict. Not in STATE_VARS
# and not an engine.py attribute -- see the module docstring above for why.
# A value of None means "no race weekend currently in progress" (i.e. the
# player hasn't started viewing/qualifying/running the next race yet).
PENDING_RACE_SESSION_KEY = "pending_race_session"


def _snapshot_pristine_engine_state() -> dict:
    """Capture the original clean 2026 starting data from engine.py.

    This is intentionally taken once, at import time, before any browser
    session is loaded into engine.py. New games must be built from this
    immutable template, not from engine.py's current module globals, because
    those globals are temporarily overwritten with whichever user's league is
    being processed. Building from live globals caused new sessions to inherit
    another user's already-played stats/history.
    """
    snapshot = {}
    for name in STATE_VARS:
        if name == "current_race":
            snapshot[name] = 0
        elif name == "team":
            snapshot[name] = None
        elif name in SET_VARS:
            snapshot[name] = set()
        else:
            snapshot[name] = copy.deepcopy(getattr(engine, name))
    snapshot[PENDING_RACE_SESSION_KEY] = None
    return snapshot


# Never mutate this directly. Every new league deep-copies this clean baseline.
PRISTINE_ENGINE_STATE = _snapshot_pristine_engine_state()


def new_state_dict():
    """Build a brand-new game's state as a plain dict, before it's ever
    been loaded into engine.py. Mirrors what engine.py's module-level code
    already sets up, plus the two variables main() would otherwise set."""
    # Start from the original clean launch template, not from engine.py's
    # current globals. The current globals may be another browser session's
    # already-played league because the backend swaps sessions into engine.py
    # one request at a time.
    state = copy.deepcopy(PRISTINE_ENGINE_STATE)
    state[PENDING_RACE_SESSION_KEY] = None

    # The static seed `prospects` list includes some real Cup-experienced
    # veterans (up to age 40, some with 100+ real career starts) who were
    # never meant to be "prospects" -- engine.py already has
    # graduate_prospects_to_free_agents_age_25() / retire_unsigned_prospects_age_30()
    # to clean exactly this kind of entry out of the prospect pool, but
    # both only run once per OFFSEASON. A brand-new league would otherwise
    # let any team "promote" a 40-year-old veteran as an untested rookie
    # for the entire first season, since nothing enforces the age cutoff
    # before the first offseason ever runs. Run the same (already-tested)
    # cleanup here, once, at the moment of creation, by loading this draft
    # state into engine.py just long enough to call those functions, then
    # reading the corrected result back out.
    load_state(state)
    engine.graduate_prospects_to_free_agents_age_25()
    engine.retire_unsigned_prospects_age_30()
    state = dump_state()
    state[PENDING_RACE_SESSION_KEY] = None

    return state


def load_state(state: dict):
    """Push a state dict into engine.py's module globals, making it the
    'live' game that all of engine.py's functions will read/write.
    pending_race_session isn't an engine.py global, so it isn't touched
    here -- the API layer (main.py) reads it directly from the state dict
    it's holding, the same way it already holds CURRENT_STATE itself."""
    for name in STATE_VARS:
        value = state.get(name)
        setattr(engine, name, value)


def dump_state() -> dict:
    """Pull the current values of engine.py's module globals back out into
    a plain dict, deep-copied so later mutation of the live game doesn't
    silently change a dump someone is holding onto (e.g. mid-save).

    Callers that need to preserve an in-progress race session across this
    call must carry PENDING_RACE_SESSION_KEY over themselves (dump_state
    has no engine.py global to read it from) -- see main.py's race weekend
    endpoints, which read it from CURRENT_STATE before calling load_state()
    and write it back into the freshly dumped dict afterward."""
    state = {}
    for name in STATE_VARS:
        state[name] = copy.deepcopy(getattr(engine, name))
    return state


def _convert_sets_recursive(value):
    """Recursively convert any set found anywhere in a nested structure into
    a sorted list. Some state (e.g. team_history[...]['numbers']/['years'])
    contains sets nested inside dicts/lists that aren't top-level state
    variables, so a shallow, top-level-only conversion isn't enough."""
    if isinstance(value, set):
        try:
            return sorted(value)
        except TypeError:
            return list(value)
    if isinstance(value, dict):
        return {k: _convert_sets_recursive(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_convert_sets_recursive(v) for v in value]
    return value


def serialize_for_json(state: dict) -> dict:
    """Convert a state dict (as produced by dump_state) into something
    json.dumps can handle directly: sets -> sorted lists (recursively, since
    sets can appear nested inside dicts/lists too), int dict keys -> str
    dict keys. Used right before writing to SQLite."""
    out = copy.deepcopy(state)
    out = _convert_sets_recursive(out)
    for name in INT_KEYED_DICT_VARS:
        if name in out and isinstance(out[name], dict):
            out[name] = {str(k): v for k, v in out[name].items()}

    # driver_yearly_stats[driver_name][year] -> year is the *inner* key here,
    # not the top-level key, so it needs its own conversion pass.
    if "driver_yearly_stats" in out and isinstance(out["driver_yearly_stats"], dict):
        out["driver_yearly_stats"] = {
            driver: {str(year): year_stats for year, year_stats in yearly.items()}
            for driver, yearly in out["driver_yearly_stats"].items()
        }

    return out


def _restore_set_element(element):
    """JSON flattens tuples to lists. If a set's elements were tuples
    (e.g. offseason_locked_seats holds (team_name, seat_number) pairs),
    rebuild them as tuples so they're hashable again."""
    if isinstance(element, list):
        return tuple(_restore_set_element(e) for e in element)
    return element


def deserialize_from_json(state: dict) -> dict:
    """Reverse of serialize_for_json: turn the JSON-safe dict back into the
    shapes engine.py expects (sets, int-keyed dicts)."""
    out = copy.deepcopy(state)
    for name in SET_VARS:
        if name in out and isinstance(out[name], list):
            out[name] = {_restore_set_element(item) for item in out[name]}
    for name in INT_KEYED_DICT_VARS:
        if name in out and isinstance(out[name], dict):
            converted = {}
            for k, v in out[name].items():
                try:
                    converted[int(k)] = v
                except (TypeError, ValueError):
                    converted[k] = v
            out[name] = converted

    # team_history[team]["drivers"][driver]["numbers"/"years"] are sets in
    # engine.py (mutated with .add() in record_team_history_from_completed_season),
    # but get flattened to lists by serialize_for_json. Restore them here so
    # a loaded save doesn't crash the next time that function runs.
    if "team_history" in out and isinstance(out["team_history"], dict):
        for team_record in out["team_history"].values():
            drivers = team_record.get("drivers") if isinstance(team_record, dict) else None
            if not isinstance(drivers, dict):
                continue
            for driver_record in drivers.values():
                if not isinstance(driver_record, dict):
                    continue
                if isinstance(driver_record.get("numbers"), list):
                    driver_record["numbers"] = set(driver_record["numbers"])
                if isinstance(driver_record.get("years"), list):
                    driver_record["years"] = set(driver_record["years"])

    # driver_yearly_stats[driver_name][year] -- year is the inner key here.
    # engine.py code (e.g. get_previous_cup_season_starts) compares this key
    # against an int year, so it must come back as an int, not a JSON string.
    if "driver_yearly_stats" in out and isinstance(out["driver_yearly_stats"], dict):
        for driver, yearly in out["driver_yearly_stats"].items():
            if not isinstance(yearly, dict):
                continue
            converted = {}
            for year_key, year_stats in yearly.items():
                try:
                    converted[int(year_key)] = year_stats
                except (TypeError, ValueError):
                    converted[year_key] = year_stats
            out["driver_yearly_stats"][driver] = converted

    return out
