"""M05 internal calculator for a supplied sidereal longitude, in whole arcminutes."""

from fractions import Fraction
from typing import Annotated

from fastapi import APIRouter, Query
from pydantic import BaseModel

from app.modules.dasha.domain.vimshottari import birth_balance, mahadasha_sequence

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


class MahadashaSequence(BaseModel):
    current_remaining: Balance
    following_full: list[Balance]


LongitudeMinutes = Annotated[int, Query(ge=0, lt=21600)]


def _format_duration(lord: str, duration: Fraction) -> Balance:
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


@router.get("/balance")
def balance(longitude_minutes: LongitudeMinutes) -> Balance:
    return _format_duration(*birth_balance(longitude_minutes * 60_000))


@router.get("/sequence")
def sequence(longitude_minutes: LongitudeMinutes) -> MahadashaSequence:
    """Return the current remaining duration and eight subsequent full durations."""
    current, *following = mahadasha_sequence(longitude_minutes * 60_000)
    return MahadashaSequence(
        current_remaining=_format_duration(*current),
        following_full=[_format_duration(*period) for period in following],
    )
