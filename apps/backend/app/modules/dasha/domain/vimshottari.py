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


def antardasha_years(maha_lord: str) -> list[tuple[str, Fraction]]:
    """Exact durations for a complete Mahadasha, independent of date conversion."""
    names = [lord for lord, _ in PERIODS]
    index = names.index(maha_lord)
    years = PERIODS[index][1]
    order = PERIODS[index:] + PERIODS[:index]
    return [(lord, Fraction(years * subperiod, 120)) for lord, subperiod in order]


def subsequent_ends(first_lord: str, first_end: date) -> list[tuple[str, date]]:
    """D-07. Requires a known first end. Undefined leap anniversaries raise ValueError."""
    names = [lord for lord, _ in PERIODS]
    index = names.index(first_lord)
    ends = []
    end = first_end
    for offset in range(1, len(PERIODS)):
        lord, years = PERIODS[(index + offset) % len(PERIODS)]
        end = end.replace(year=end.year + years)
        ends.append((lord, end))
    return ends
