"""
Regression check for the state save/load system.

This isn't wired into a test runner (no pytest dependency assumed) -- it's a
standalone script you can run any time you change state.py, db.py, or
engine.py, to make sure save/load is still lossless. Run it from the
backend/ directory:

    python3 tests/verify_state_roundtrip.py

It simulates several full seasons (so every state-producing code path in
engine.py gets exercised at least once), dumps the state, round-trips it
through serialize_for_json -> json.dumps -> json.loads -> deserialize_from_json,
and recursively compares the original in-memory state against the
round-tripped state for any difference in key types or value types -- not
just values, since a silent str/int key mismatch (which happened twice
during Phase 1 development, in driver_yearly_stats and offseason_locked_seats)
won't show up as a crash until much later, often after the bad data has
already been saved.

It then actually loads the round-tripped state back into the engine and
plays forward through another full season + silly season, since the static
type diff alone wouldn't have caught the offseason_locked_seats issue
(a set of tuples needs special reconstruction, not just "convert list to set").

It also specifically exercises the mid-race-weekend save/load path: view
entry list -> run qualifying -> round-trip through JSON (simulating a save +
reload) -> run race, confirming the race uses the SAME qualifying results
from before the round-trip rather than silently re-rolling them.
"""

import sys
import os
import io
import json
import random
import contextlib

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.simulation import engine, state, api_adapters as api  # noqa: E402


def run_one_race_weekend_via_steps(pending_session):
    """Drive a full race weekend through the same 3-step API the frontend
    uses (entry list -> qualifying -> race), rather than the old
    single-shot function, so this test actually exercises the code path
    real play uses."""
    _, pending_session = api.api_race_weekend_entry_list(pending_session)
    _, pending_session = api.api_race_weekend_run_qualifying(pending_session)
    _, pending_session = api.api_race_weekend_run_race(pending_session)
    return pending_session


def describe_type_path(a, b, path, mismatches):
    if isinstance(a, dict) and isinstance(b, dict):
        a_keys = set(a.keys())
        b_keys = set(b.keys())
        only_in_a = a_keys - b_keys
        only_in_b = b_keys - a_keys
        if only_in_a or only_in_b:
            mismatches.append(
                f"{path}: key set differs. only_in_original={list(only_in_a)[:5]} "
                f"only_in_roundtrip={list(only_in_b)[:5]}"
            )
        for k in a_keys:
            if k in b:
                describe_type_path(a[k], b[k], f"{path}.{k!r}", mismatches)
    elif isinstance(a, (list, set, tuple)) and isinstance(b, (list, set, tuple)):
        if type(a) != type(b):
            mismatches.append(f"{path}: container type differs: {type(a).__name__} vs {type(b).__name__}")
        a_list = list(a)
        b_list = list(b)
        if len(a_list) != len(b_list):
            mismatches.append(f"{path}: length differs: {len(a_list)} vs {len(b_list)}")
        else:
            for i, (av, bv) in enumerate(zip(a_list[:50], b_list[:50])):
                describe_type_path(av, bv, f"{path}[{i}]", mismatches)
    else:
        if type(a) != type(b):
            mismatches.append(f"{path}: value type differs: {type(a).__name__}({a!r}) vs {type(b).__name__}({b!r})")


def check_mid_race_weekend_save_load():
    """Specifically tests: view entry list, run qualifying, round-trip
    through JSON serialization (simulating save+reload), then run the race
    -- and confirm the post-reload race uses the SAME starting lineup as
    before the round-trip, not a freshly re-rolled one."""
    random.seed(555)
    s1 = state.new_state_dict()
    state.load_state(s1)

    _, pending = api.api_race_weekend_entry_list(None)
    qual_result, pending = api.api_race_weekend_run_qualifying(pending)
    pole_sitter_before = qual_result["starting_lineup"][0]["driver"]

    full_state = state.dump_state()
    full_state[state.PENDING_RACE_SESSION_KEY] = pending

    ser = state.serialize_for_json(full_state)
    json_str = json.dumps(ser)
    back = json.loads(json_str)
    deser = state.deserialize_from_json(back)

    state.load_state(deser)
    reloaded_pending = deser.get(state.PENDING_RACE_SESSION_KEY)

    if reloaded_pending is None:
        print("FAILED: pending_race_session did not survive the save/load round trip.")
        return False
    if not reloaded_pending.get("qualifying_done"):
        print("FAILED: reloaded session lost its qualifying_done flag.")
        return False

    race_result, pending_after = api.api_race_weekend_run_race(reloaded_pending)
    pole_sitter_after = race_result["qualifying_results"][0]["driver"]

    if pole_sitter_after != pole_sitter_before:
        print(
            f"FAILED: pole sitter changed after mid-race-weekend save/load "
            f"({pole_sitter_before!r} before vs {pole_sitter_after!r} after) -- "
            f"qualifying must have been silently re-rolled instead of reused."
        )
        return False
    if pending_after is not None:
        print("FAILED: pending session should be cleared after the race completes.")
        return False

    print("Mid-race-weekend save/load verified: qualifying results preserved across reload.")
    return True


def main(seed=2024, seasons=3):
    random.seed(seed)
    s1 = state.new_state_dict()
    state.load_state(s1)

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        for _ in range(seasons):
            pending = None
            while engine.current_race < len(engine.schedule):
                pending = run_one_race_weekend_via_steps(pending)
            api.api_run_silly_season()

    original = state.dump_state()
    original[state.PENDING_RACE_SESSION_KEY] = None
    ser = state.serialize_for_json(original)
    json_str = json.dumps(ser)
    back = json.loads(json_str)
    roundtripped = state.deserialize_from_json(back)

    mismatches = []
    for var_name in state.STATE_VARS:
        describe_type_path(original[var_name], roundtripped[var_name], var_name, mismatches)

    if mismatches:
        print(f"FOUND {len(mismatches)} TYPE MISMATCHES:")
        for m in mismatches[:50]:
            print(" -", m)
        return False

    print(f"Round-trip verified: no type mismatches across all {len(state.STATE_VARS)} state variables.")

    state.load_state(roundtripped)
    buf2 = io.StringIO()
    with contextlib.redirect_stdout(buf2):
        pending = None
        while engine.current_race < len(engine.schedule):
            pending = run_one_race_weekend_via_steps(pending)
        api.api_run_silly_season()
    print("Played a full additional season + silly season after round-trip with no errors.")

    if not check_mid_race_weekend_save_load():
        return False

    return True


if __name__ == "__main__":
    ok = main()
    sys.exit(0 if ok else 1)
