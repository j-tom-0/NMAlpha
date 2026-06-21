"""Basic browser-session isolation smoke test.

Run from nmanager/backend with:
    python tests/test_browser_sessions.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient

from app.main import app, SESSION_STATES


def assert_status(resp, expected):
    if resp.status_code != expected:
        raise AssertionError(f"Expected {expected}, got {resp.status_code}: {resp.text}")


def main():
    SESSION_STATES.clear()

    browser_a = TestClient(app)
    browser_b = TestClient(app)

    assert_status(browser_a.get("/api/menu-state"), 409)
    assert_status(browser_b.get("/api/menu-state"), 409)

    a_new = browser_a.post("/api/new-league")
    assert_status(a_new, 200)
    assert a_new.json()["current_year"] == 2026
    assert a_new.json()["current_race_index"] == 0

    # Browser B should still have no active league because Browser A's new
    # league was stored only under Browser A's cookie/session.
    assert_status(browser_b.get("/api/menu-state"), 409)

    b_new = browser_b.post("/api/new-league")
    assert_status(b_new, 200)
    assert b_new.json()["current_race_index"] == 0

    assert len(SESSION_STATES) == 2, f"Expected 2 browser sessions, got {len(SESSION_STATES)}"

    # Advance Browser A by one race.
    a_skip = browser_a.post("/api/skip-ahead/races", json={"races": 1})
    assert_status(a_skip, 200)

    a_menu = browser_a.get("/api/menu-state")
    b_menu = browser_b.get("/api/menu-state")
    assert_status(a_menu, 200)
    assert_status(b_menu, 200)

    assert a_menu.json()["current_race_index"] == 1
    assert b_menu.json()["current_race_index"] == 0

    print("PASS: Browser sessions are isolated.")
    print(f"Browser A race index: {a_menu.json()['current_race_index']}")
    print(f"Browser B race index: {b_menu.json()['current_race_index']}")


if __name__ == "__main__":
    main()
