from __future__ import annotations

from cronometer_mcp.client import CronometerClient


def test_recent_foods_report_the_last_logged_day(tmp_path):
    client = CronometerClient(session_path=tmp_path / "session.json")
    client._request = lambda endpoint, payload: {  # type: ignore[method-assign]
        "servings": [
            {
                "count": 3,
                "food": {"id": 7, "name": "Skyr", "defaultMeasureId": 1, "meal": False},
                "serving": {"day": "2026-12-07", "time": "21:00:00"},
            }
        ]
    }

    [food] = client.get_recent_foods()

    assert food["last_logged"] == "2026-12-07"
