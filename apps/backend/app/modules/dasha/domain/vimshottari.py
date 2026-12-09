from datetime import date
from fractions import Fraction

from app.modules.astronomy.domain.angles import NAKSHATRA_MAS, normalize

PERIODS = (
    ("Ketu", 7),
    ("Venus", 20),
    ("Sun", 6),
    ("Moon", 10),
    ("Mars", 7),
    ("Rahu", 18),
    ("Jupiter", 16),
    ("Saturn", 19),
    ("Mercury", 17),
)


def birth_balance(birth_moon_mas: int) -> tuple[str, Fraction]:
    star, elapsed = divmod(normalize(birth_moon_mas), NAKSHATRA_MAS)
    lord, years = PERIODS[star % len(PERIODS)]
    return lord, Fraction((NAKSHATRA_MAS - elapsed) * years, NAKSHATRA_MAS)


def _ordered_periods(first_lord: str) -> tuple[tuple[str, int], ...]:
    names = [lord for lord, _ in PERIODS]
    index = names.index(first_lord)
    return PERIODS[index:] + PERIODS[:index]


def mahadasha_sequence(birth_moon_mas: int) -> list[tuple[str, Fraction]]:
    """Remaining birth period followed by the next eight full periods, in years."""
    lord, remaining = birth_balance(birth_moon_mas)
    following = _ordered_periods(lord)[1:]
    return [(lord, remaining)] + [(name, Fraction(years)) for name, years in following]


def antardasha_years(maha_lord: str) -> list[tuple[str, Fraction]]:
    """Exact durations for a complete Mahadasha, independent of date conversion."""
    order = _ordered_periods(maha_lord)
    years = order[0][1]
    return [(lord, Fraction(years * subperiod, 120)) for lord, subperiod in order]


def subsequent_ends(first_lord: str, first_end: date) -> list[tuple[str, date]]:
    """D-07. Requires a known first end. Undefined leap anniversaries raise ValueError."""
    ends = []
    end = first_end
    for lord, years in _ordered_periods(first_lord)[1:]:
        end = end.replace(year=end.year + years)
        ends.append((lord, end))
    return ends
