import json
import os
import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


def test_signup_persists_to_disk(tmp_path):
    data_file = tmp_path / "activities.json"
    data_file.write_text(
        json.dumps(
            {
                "Chess Club": {
                    "description": "Play chess",
                    "schedule": "Fridays",
                    "max_participants": 12,
                    "participants": [],
                }
            }
        )
    )

    os.environ["ACTIVITIES_DATA_FILE"] = str(data_file)
    sys.modules.pop("app", None)

    import app as app_module

    client = TestClient(app_module.app)
    response = client.post("/activities/Chess Club/signup?email=test@example.com")

    assert response.status_code == 200
    saved = json.loads(data_file.read_text())
    assert "test@example.com" in saved["Chess Club"]["participants"]
