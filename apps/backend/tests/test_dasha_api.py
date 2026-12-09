import pytest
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


@pytest.mark.parametrize(
    ("minutes", "lord", "years", "months", "following"),
    [
        # Sagittarius 13°40′: Venus has already elapsed by six months.
        (
            15220,
            "Venus",
            19,
            6,
            ["Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury", "Ketu"],
        ),
        # Aries 13°20′: the exact Nakshatra start receives the full Venus period.
        (
            800,
            "Venus",
            20,
            0,
            ["Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury", "Ketu"],
        ),
        # Halfway through the ninth Nakshatra: Mercury is followed by Ketu.
        (
            6800,
            "Mercury",
            8,
            6,
            ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn"],
        ),
    ],
)
def test_mahadasha_sequence(monkeypatch, minutes, lord, years, months, following):
    for name in ("POSTGRES_DB", "POSTGRES_USER", "POSTGRES_PASSWORD"):
        monkeypatch.setenv(name, "test")
    full_years = {
        "Ketu": 7,
        "Venus": 20,
        "Sun": 6,
        "Moon": 10,
        "Mars": 7,
        "Rahu": 18,
        "Jupiter": 16,
        "Saturn": 19,
        "Mercury": 17,
    }
    params = {"longitude_minutes": minutes}
    with TestClient(create_app(Settings())) as client:
        response = client.get("/api/v1/dasha/sequence", params=params)
        assert response.status_code == 200
        result = response.json()
        assert set(result) == {"current_remaining", "following_full"}
        current = result["current_remaining"]
        assert current == client.get("/api/v1/dasha/balance", params=params).json()
        assert (
            current["lord"],
            current["years"],
            current["months"],
            current["days"],
        ) == (lord, years, months, 0)
        assert [
            (p["lord"], p["years"], p["months"], p["days"])
            for p in result["following_full"]
        ] == [(name, full_years[name], 0, 0) for name in following]


def test_sequence_validates_supplied_longitude(monkeypatch):
    for name in ("POSTGRES_DB", "POSTGRES_USER", "POSTGRES_PASSWORD"):
        monkeypatch.setenv(name, "test")
    with TestClient(create_app(Settings())) as client:
        for invalid in ("-1", "21600", "1.5", "bad"):
            assert (
                client.get(
                    "/api/v1/dasha/sequence", params={"longitude_minutes": invalid}
                ).status_code
                == 422
            )
