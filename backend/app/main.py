"""
NManager FastAPI backend.

Architecture recap (see simulation/state.py for full rationale):
  - engine.py's simulation logic is reused almost entirely as-is.
  - The "live" game lives in engine.py's module-level globals.
  - Every request that touches game state goes through `with game_lock:` and
    calls state.load_state(CURRENT_STATE) first, runs engine logic, then
    captures the result back out with state.dump_state() into CURRENT_STATE.
  - The backend now keeps one active in-memory game per browser session
    cookie, so multiple website visitors do not share one league.

Phase 1 scope: league spectator mode. No team creation, no player team, no
upgrade shop -- see PLAN.md. The user starts a league, watches race weekends
play out, runs full offseason/silly season, and can dig through league
history. Save/load lets them keep multiple league "saves" going.
"""

import threading
import uuid
from pathlib import Path
from typing import Generator, Optional

from fastapi import Depends, FastAPI, HTTPException, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from app import db
from app.simulation import state
from app.simulation import engine
from app.simulation import api_adapters as api

# Guards against two requests racing to load/run/dump state at the same
# time, which would corrupt engine.py's shared module globals. RLock is
# used because the per-session dependency holds the lock for the whole API
# request, and the existing endpoint code also uses the same lock around
# each engine operation.
game_lock = threading.RLock()

# Browser sessions. Each browser gets a cookie and its own saved in-memory
# game dict, so two people using the hosted website do not share one league.
SESSION_COOKIE_NAME = "nmanager_session"
SESSION_STATES: dict[str, dict] = {}

# The currently active game for the request that owns game_lock. engine.py
# still uses module-level globals, so endpoints continue to load/dump through
# this variable, but it is now only a temporary per-request pointer.
CURRENT_STATE: Optional[dict] = None


def _get_or_create_session_id(request: Request, response: Response) -> str:
    session_id = request.cookies.get(SESSION_COOKIE_NAME)
    if not session_id:
        session_id = uuid.uuid4().hex
        response.set_cookie(
            key=SESSION_COOKIE_NAME,
            value=session_id,
            httponly=True,
            samesite="lax",
            max_age=60 * 60 * 24 * 365,
        )
    return session_id


def activate_browser_session(request: Request, response: Response) -> Generator[str, None, None]:
    """Bind this request to the correct browser's active league.

    The simulation engine is still the original single-active-game module,
    so we serialize API calls through game_lock, load this browser's state
    before the endpoint runs, then store it back after the endpoint finishes.
    """
    global CURRENT_STATE
    session_id = _get_or_create_session_id(request, response)
    with game_lock:
        CURRENT_STATE = SESSION_STATES.get(session_id)
        try:
            yield session_id
        finally:
            if CURRENT_STATE is not None:
                SESSION_STATES[session_id] = CURRENT_STATE
            CURRENT_STATE = None


app = FastAPI(title="NManager API", dependencies=[Depends(activate_browser_session)])

# CORS is left open for the case where someone runs the frontend's own dev
# server (npm run dev) against this backend while editing the UI. When the
# backend serves the built frontend directly (the normal "just play the
# game" path), everything is same-origin and this middleware does nothing.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def require_active_game():
    if CURRENT_STATE is None:
        raise HTTPException(
            status_code=409,
            detail="No active league. Call POST /api/new-league or POST /api/load first.",
        )


@app.on_event("startup")
def on_startup():
    db.init_db()


# ---------------------------------------------------------------------------
# League lifecycle
# ---------------------------------------------------------------------------

@app.post("/api/new-league")
def new_league():
    """Start a brand new league: fresh drivers/teams/schedule, year 2026."""
    global CURRENT_STATE
    with game_lock:
        CURRENT_STATE = state.new_state_dict()
        state.load_state(CURRENT_STATE)
        result = api.api_menu_state()
    return result


@app.get("/api/menu-state")
def menu_state():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_menu_state()


@app.get("/api/nascar-news")
def nascar_news():
    """Returns 2-3 generated headlines for the current race week (or
    offseason), cached until the year/race index changes -- this mutates
    engine.nascar_news_cache, so it goes through the normal load/dump
    cycle like any other state-touching request."""
    global CURRENT_STATE
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_nascar_news()
        CURRENT_STATE = state.dump_state()
    return result


# ---------------------------------------------------------------------------
# Teams / Drivers / Ratings
# ---------------------------------------------------------------------------

@app.get("/api/teams")
def teams():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_view_teams()


@app.get("/api/drivers")
def drivers():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_view_drivers()


@app.get("/api/prospects")
def prospects():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_view_prospects()


@app.get("/api/free-agents")
def free_agents():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_view_free_agents()


RATING_KEY_TITLES = {
    "skill": "Overall",
    "intermediate": "Intermediate",
    "short_track": "Short Track",
    "superspeedway": "Superspeedway",
    "road_course": "Road Course",
}


@app.get("/api/ratings/by-type/{rating_key}")
def ratings_by_type(rating_key: str):
    require_active_game()
    if rating_key not in RATING_KEY_TITLES:
        raise HTTPException(status_code=400, detail=f"Unknown rating type: {rating_key}")
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_view_ratings_by_type(rating_key, RATING_KEY_TITLES[rating_key])


@app.get("/api/ratings/driver/{driver_name}")
def ratings_for_driver(driver_name: str):
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_driver_full_ratings(driver_name)
    if result is None:
        raise HTTPException(status_code=404, detail="Driver not found")
    return result


@app.get("/api/ratings/search")
def ratings_search(q: str):
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_search_drivers_by_name(q)


# ---------------------------------------------------------------------------
# Race weekend
# ---------------------------------------------------------------------------

@app.get("/api/race-weekend")
def race_weekend_info():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_race_weekend_info()
        if result is None:
            raise HTTPException(status_code=409, detail="Season is complete. Run the offseason to continue.")

        pending = CURRENT_STATE.get(state.PENDING_RACE_SESSION_KEY)
        # A pending session only counts if it's for the race we're actually
        # on -- if Skip Ahead or anything else moved current_race past it,
        # it's stale and the page should show "not started yet" instead.
        if pending and pending.get("race_index") == engine.current_race:
            result["entry_list_viewed"] = bool(pending.get("entry_list"))
            result["qualifying_done"] = bool(pending.get("qualifying_done"))
        else:
            result["entry_list_viewed"] = False
            result["qualifying_done"] = False
    return result


@app.post("/api/race-weekend/entry-list")
def race_weekend_entry_list():
    """Step 1: View Entry List."""
    global CURRENT_STATE
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        pending = CURRENT_STATE.get(state.PENDING_RACE_SESSION_KEY)
        result, session = api.api_race_weekend_entry_list(pending)
        if result is None:
            raise HTTPException(status_code=409, detail="Season is already complete.")
        CURRENT_STATE = state.dump_state()
        CURRENT_STATE[state.PENDING_RACE_SESSION_KEY] = session
    return result


@app.post("/api/race-weekend/qualifying")
def race_weekend_run_qualifying():
    """Step 2: Run Qualifying -> Starting Lineup + DNQs."""
    global CURRENT_STATE
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        pending = CURRENT_STATE.get(state.PENDING_RACE_SESSION_KEY)
        result, session = api.api_race_weekend_run_qualifying(pending)
        if result is None:
            raise HTTPException(status_code=409, detail="Season is already complete.")
        CURRENT_STATE = state.dump_state()
        CURRENT_STATE[state.PENDING_RACE_SESSION_KEY] = session
    return result


@app.post("/api/race-weekend/race")
def race_weekend_run_race():
    """Step 3: Run Race. Completes the race weekend and advances current_race."""
    global CURRENT_STATE
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        pending = CURRENT_STATE.get(state.PENDING_RACE_SESSION_KEY)
        result, session = api.api_race_weekend_run_race(pending)
        if result is None:
            raise HTTPException(status_code=409, detail="Season is already complete.")
        CURRENT_STATE = state.dump_state()
        CURRENT_STATE[state.PENDING_RACE_SESSION_KEY] = session
    return result


# ---------------------------------------------------------------------------
# Standings / Schedule
# ---------------------------------------------------------------------------

@app.get("/api/standings")
def standings():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_standings()


@app.get("/api/schedule")
def schedule():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_schedule()


@app.get("/api/schedule/{race_index}")
def race_result_detail(race_index: int):
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_race_result_detail(race_index)
    if result is None:
        raise HTTPException(status_code=404, detail="That race has not been completed yet.")
    return result


@app.get("/api/history/race-result/{year}/{race_index}")
def race_result_detail_by_year(year: int, race_index: int):
    """Year-aware version of /api/schedule/{race_index}, for historical
    races from any completed season -- used by Race Winner Lookup's
    by-track results, which can span many different years."""
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_race_result_detail_by_year(year, race_index)
    if result is None:
        raise HTTPException(status_code=404, detail="No race result found for that year and race.")
    return result


# ---------------------------------------------------------------------------
# Offseason / Silly Season
# ---------------------------------------------------------------------------

@app.get("/api/offseason-status")
def offseason_status():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_offseason_status()


@app.post("/api/silly-season/run")
def run_silly_season():
    global CURRENT_STATE
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        status = api.api_offseason_status()
        if not status["season_complete"]:
            raise HTTPException(
                status_code=409,
                detail="The season isn't finished yet. Complete all race weekends first.",
            )
        result = api.api_run_silly_season()
        CURRENT_STATE = state.dump_state()
    return result


# ---------------------------------------------------------------------------
# Skip Ahead
# ---------------------------------------------------------------------------

class SkipAheadRacesRequest(BaseModel):
    races: int


class SkipAheadYearsRequest(BaseModel):
    years: int


@app.post("/api/skip-ahead/races")
def skip_ahead_races(req: SkipAheadRacesRequest):
    """Simulate forward by a fixed number of races. If the count runs past
    the end of the current season, the offseason runs automatically and
    simulation continues into the next season -- same as if you'd clicked
    'Run Silly Season' and kept going. Used for 'Sim 6 Races', 'Sim
    Half-Season', 'Sim to End of Season', and 'Sim to Chase', which the
    frontend computes as specific race counts before calling this."""
    global CURRENT_STATE
    require_active_game()
    if req.races <= 0:
        raise HTTPException(status_code=400, detail="Number of races must be positive.")
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_skip_ahead_races(req.races)
        CURRENT_STATE = state.dump_state()
    return result


@app.post("/api/skip-ahead/years")
def skip_ahead_years(req: SkipAheadYearsRequest):
    """Simulate forward by N full seasons (races + offseason each),
    capped at api.MAX_SKIP_YEARS. Used for 'Skip Way Ahead'."""
    global CURRENT_STATE
    require_active_game()
    if req.years <= 0:
        raise HTTPException(status_code=400, detail="Number of years must be positive.")
    if req.years > api.MAX_SKIP_YEARS:
        raise HTTPException(
            status_code=400,
            detail=f"Can't simulate more than {api.MAX_SKIP_YEARS} years at once.",
        )
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_skip_ahead_years(req.years)
        CURRENT_STATE = state.dump_state()
    return result


# ---------------------------------------------------------------------------
# History menu
# ---------------------------------------------------------------------------

@app.get("/api/history/driver/search")
def history_driver_search(q: str):
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_search_drivers_for_lookup(q)


@app.get("/api/history/driver/{driver_name}")
def history_driver(driver_name: str):
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_driver_lookup(driver_name)
    if result is None:
        raise HTTPException(status_code=404, detail="No driver found.")
    return result


@app.get("/api/history/standings/{year}")
def history_standings(year: int):
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_standings_lookup(year)
    if result is None:
        raise HTTPException(status_code=404, detail=f"No standings history found for {year}.")
    return result


@app.get("/api/history/series")
def history_series():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_series_history()


@app.get("/api/history/race-winner/by-year/{year}")
def history_race_winner_by_year(year: int):
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_race_winner_lookup_by_year(year)
    if result is None:
        raise HTTPException(status_code=404, detail=f"No race winner history found for {year}.")
    return result


@app.get("/api/history/race-winner/by-track")
def history_race_winner_by_track(q: str):
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_race_winner_lookup_by_track(q)


@app.get("/api/history/season-recap/{year}")
def history_season_recap(year: int):
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_season_recap_lookup(year)
    if result is None:
        raise HTTPException(status_code=404, detail=f"No season recap found for {year}.")
    return result


@app.get("/api/history/team/{team_name}")
def history_team(team_name: str):
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        result = api.api_team_lookup(team_name)
    if result is None:
        raise HTTPException(status_code=404, detail="No team found.")
    return result


@app.get("/api/history/misc/flips")
def history_misc_flips():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_misc_flips()


@app.get("/api/history/misc/photo-finishes")
def history_misc_photo_finishes():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_misc_photo_finishes()


@app.get("/api/history/misc/injuries")
def history_misc_injuries():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_misc_injury_history()


@app.get("/api/history/misc/suspensions")
def history_misc_suspensions():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_misc_suspension_history()


@app.get("/api/history/misc/win-streaks")
def history_misc_win_streaks():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_misc_win_streaks()


@app.get("/api/history/misc/winless-streaks")
def history_misc_winless_streaks():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_misc_winless_streaks()


@app.get("/api/history/misc/most-wins")
def history_misc_most_wins():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_misc_most_wins()


@app.get("/api/history/misc/transfers")
def history_misc_transfers():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_misc_transfer_history()


@app.get("/api/known-driver-names")
def known_driver_names():
    """Every active/prospect/retired/historical driver name, for frontend
    views that highlight driver names inside free text (HighlightedText)
    but don't already get the list bundled into their main response."""
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_known_driver_names()


@app.get("/api/history/misc/first-time-winners")
def history_misc_first_time_winners():
    require_active_game()
    with game_lock:
        state.load_state(CURRENT_STATE)
        return api.api_misc_first_time_winners()


# ---------------------------------------------------------------------------
# Save / Load
# ---------------------------------------------------------------------------

class SaveRequest(BaseModel):
    slot_name: str


@app.post("/api/save")
def save_game(req: SaveRequest):
    require_active_game()
    slot_name = req.slot_name.strip()
    if not slot_name:
        raise HTTPException(status_code=400, detail="Save name cannot be empty.")
    with game_lock:
        state.load_state(CURRENT_STATE)
        ser = state.serialize_for_json(CURRENT_STATE)
        db.save_game(slot_name, ser, CURRENT_STATE["current_year"], CURRENT_STATE["current_race"])
    return {"saved": True, "slot_name": slot_name}


@app.get("/api/saves")
def list_saves():
    return db.list_saves()


@app.post("/api/load")
def load_game(req: SaveRequest):
    global CURRENT_STATE
    slot_name = req.slot_name.strip()
    loaded = db.load_game(slot_name)
    if loaded is None:
        raise HTTPException(status_code=404, detail=f"No save found named '{slot_name}'.")
    with game_lock:
        deserialized = state.deserialize_from_json(loaded)
        state.load_state(deserialized)
        CURRENT_STATE = state.dump_state()
        result = api.api_menu_state()
    return result


@app.delete("/api/saves/{slot_name}")
def delete_save(slot_name: str):
    deleted = db.delete_save(slot_name)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"No save found named '{slot_name}'.")
    return {"deleted": True}


# ---------------------------------------------------------------------------
# Serve the built frontend
# ---------------------------------------------------------------------------
# The frontend is built once (npm run build, or automatically by play.py)
# into frontend/dist/. This backend serves those files directly, so the
# whole app -- API and UI -- is a single process on a single port. Every
# /api/* route above takes precedence since it's registered first; anything
# else (including a hard refresh on any page) falls back to index.html,
# which is correct because the frontend uses HashRouter for client-side
# routing (e.g. /#/standings), not server-side routes.

_FRONTEND_DIST = Path(__file__).resolve().parent.parent.parent / "frontend" / "dist"

if _FRONTEND_DIST.is_dir():
    app.mount("/assets", StaticFiles(directory=_FRONTEND_DIST / "assets"), name="assets")

    @app.get("/{full_path:path}")
    def serve_frontend(full_path: str):
        candidate = _FRONTEND_DIST / full_path
        if full_path and candidate.is_file():
            return FileResponse(candidate)
        return FileResponse(_FRONTEND_DIST / "index.html")
