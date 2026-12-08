from fastapi.testclient import TestClient

from app.config import Settings
from app.main import create_app


def test_supplied_longitude_balance(monkeypatch):
    for name in ("POSTGRES_DB", "POSTGRES_USER", "POSTGRES_PASSWORD"):
        monkeypatch.setenv(name, "test")
    with TestClient(create_app(Settings())) as client:
        route = "/api/v1/dasha/balance"
        response = client.get(route, params={"longitude_minutes": 15220})
        assert response.status_code == 200
        assert response.json() == {
            "lord": "Venus",
            "years": 19,
            "months": 6,
            "days": 0,
            "en": "Venus — 19 years, 6 months",
            "ta": "சுக்கிரன் — 19 ஆண்டுகள், 6 மாதங்கள்",
        }
        for invalid in ("-1", "21600", "1.5", "bad"):
            assert (
                client.get(route, params={"longitude_minutes": invalid}).status_code
                == 422
            )
        assert (
            client.get(route, params={"longitude_minutes": 21599}).json()["days"]
            == 7.65
        )
