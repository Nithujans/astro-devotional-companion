"""M05 internal calculator for a supplied sidereal longitude, in whole arcminutes."""

from typing import Annotated

from fastapi import APIRouter, Query
from pydantic import BaseModel

from app.modules.dasha.domain.vimshottari import birth_balance

router = APIRouter(prefix="/api/v1/dasha", tags=["dasha"])

TAMIL_LORDS = {
    "Ketu": "கேது",
    "Venus": "சுக்கிரன்",
    "Sun": "சூரியன்",
    "Moon": "சந்திரன்",
    "Mars": "செவ்வாய்",
    "Rahu": "ராகு",
    "Jupiter": "குரு",
    "Saturn": "சனி",
    "Mercury": "புதன்",
}


class Balance(BaseModel):
    lord: str
    years: int
    months: int
    days: float
    en: str
    ta: str


@router.get("/balance")
def balance(longitude_minutes: Annotated[int, Query(ge=0, lt=21600)]) -> Balance:
    lord, duration = birth_balance(longitude_minutes * 60_000)
    # With whole-arcminute inputs all day remainders terminate within two decimals.
    years, remainder = divmod(duration * 360, 360)
    months, remainder = divmod(remainder, 30)
    days = float(remainder)
    english = []
    tamil = []
    for value, unit, one, many in (
        (years, "year", "ஆண்டு", "ஆண்டுகள்"),
        (months, "month", "மாதம்", "மாதங்கள்"),
        (days, "day", "நாள்", "நாட்கள்"),
    ):
        if value:
            english.append(f"{value:g} {unit}{'' if value == 1 else 's'}")
            tamil.append(f"{value:g} {one if value == 1 else many}")
    return Balance(
        lord=lord,
        years=years,
        months=months,
        days=days,
        en=f"{lord} — {', '.join(english)}",
        ta=f"{TAMIL_LORDS[lord]} — {', '.join(tamil)}",
    )
