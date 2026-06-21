"""Regression test for per-browser stats/history isolation.

This catches the bug where Browser B's brand-new league was created from
Browser A's already-mutated engine globals, causing 2026 starts/stats to be
combined across users.

Run from nmanager/backend with:
    python tests/test_session_stats_are_fresh.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient

from app.main import app, SESSION_STATES


def assert_status(resp, expected):
    if resp.status_code != expected:
        raise AssertionError(f"Expected {expected}, got {resp.status_code}: {resp.text}")


def max_2026_yearly_starts(saved_state):
    max_starts = 0
    max_driver = None
    for driver, yearly in saved_state.get("driver_yearly_stats", {}).items():
        stats_2026 = yearly.get(2026) or yearly.get("2026")
        if isinstance(stats_2026, dict) and stats_2026.get("starts", 0) > max_starts:
            max_starts = stats_2026.get("starts", 0)
            max_driver = driver
    return max_driver, max_starts


def main():
    SESSION_STATES.clear()

    browser_a = TestClient(app)
    browser_b = TestClient(app)

    assert_status(browser_a.post("/api/new-league"), 200)

    # Play a full season in Browser A so engine.py globals now contain a
    # completed 2026 season with 36-ish starts for full-time drivers.
    assert_status(browser_a.post("/api/skip-ahead/years", json={"years": 1}), 200)
    a_session_id = browser_a.cookies.get("nmanager_session")
    a_state = SESSION_STATES[a_session_id]
    a_driver, a_starts = max_2026_yearly_starts(a_state)
    if a_starts < 30:
        raise AssertionError(f"Expected Browser A to have completed 2026 stats, got {a_driver}={a_starts}")

    # Now start a brand-new league in Browser B. This must come from the
    # pristine launch template, not Browser A's completed engine globals.
    assert_status(browser_b.post("/api/new-league"), 200)

    session_states = list(SESSION_STATES.values())
    if len(session_states) != 2:
        raise AssertionError(f"Expected 2 sessions, got {len(session_states)}")

    b_session_id = browser_b.cookies.get("nmanager_session")
    b_state = SESSION_STATES[b_session_id]
    b_driver, b_starts = max_2026_yearly_starts(b_state)
    if b_starts != 0:
        raise AssertionError(
            "Browser B's brand-new league inherited existing 2026 stats: "
            f"{b_driver} has {b_starts} starts."
        )

    print("PASS: Brand-new browser sessions start with fresh stats/history.")
    print(f"Browser A completed 2026 max starts: {a_driver}={a_starts}")
    print("Browser B new league max 2026 starts: 0")


if __name__ == "__main__":
    main()
